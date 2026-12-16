"""
Sorteio complementar da validação humana.

Lista inicial: os registros marcados como "Sim" em "Validação humana" (sorteados com a função RAND do
Excel, sem semente, e registrados na planilha). Eles são mantidos como estão.

Complemento: em cada caminho de exclusão automática do pipeline, sorteiam-se registros ainda não
avaliados até atingir a mesma cobertura que a lista inicial tem no grupo que avançou na triagem de
título e resumo (registros "Sim" com 2 ou 3 aprovações / total com 2 ou 3 aprovações = 72/615 = 11,7%).

Estratos sorteados (sempre nesta ordem):
  1. "TA-rejeitados": 0 ou 1 aprovação na triagem de título e resumo (excluídos pela regra de maioria)
  2. "FT-rejeitados-Claude": 2 ou 3 aprovações em título e resumo, texto completo avaliado, e rejeitados
     pelo Claude no texto completo (regra de decisão adotada)
Os aprovados pelo Claude no texto completo não são sorteados, pois todos são lidos pelos autores.

Reprodutibilidade: semente fixa; os candidatos de cada estrato são ordenados pelo Nº, embaralhados uma
vez e os primeiros da fila são escolhidos. Aumentar a cobertura depois apenas acrescenta registros ao
fim da fila, sem trocar os já sorteados. Os sorteados recebem "Pendente" e um autor responsável
(rodízio, começando pelo autor com menos registros na lista inicial).

Registros sem texto completo acessível: os registros sorteados cujo PDF não pôde ser obtido são
marcados como "Sem PDF" em "Validação humana" (mantendo o autor); registros com "No access" na coluna
"Access" também são tratados como sem texto completo e, quando caem na fila, são marcados "Sem PDF". Ao rodar de novo, eles são pulados e
substituídos pelos próximos registros da mesma fila do sorteio. Registros já pendentes mantêm o autor;
cada substituto novo vai para o autor com menor carga total (lista inicial + pendentes).

Atenção: o script recalcula o sorteio a partir dos registros "Sim". Rode-o antes de os autores
começarem a trocar "Pendente" por "Sim"; depois disso, ele não deve ser executado de novo.

Uso:
    python sortear_validacao_complementar.py "Final Analysis.xlsx" --simular
    python sortear_validacao_complementar.py "Final Analysis.xlsx"
    python sortear_validacao_complementar.py "Final Analysis.xlsx" --saida "outra.xlsx"
"""
import argparse
import math
import random
import shutil
from collections import Counter
from pathlib import Path

import openpyxl

SEED = 2026
AUTORES = ["Autor 1", "Autor 2", "Autor 3"]
ESTRATOS = ["TA-rejeitados", "FT-rejeitados-Claude"]

COL_ID = "Nº"
COL_ACCESS = "Access"
COLS_TA = ["API Claude (abstract and title)", "API GPT (abstract and title)", "API Grok (abstract and title)"]
COLS_FT = ["API Claude (full text)", "API GPT (full text)", "API Grok (full text)"]
COL_VAL = "Validação humana"
SEM_PDF = "Sem PDF"
COL_AUTOR = "Validação humana - autor responsável"


def eh_sim(v):
    return str(v).strip().upper() == "Y"


def vazio(v):
    return v is None or str(v).strip() == ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("planilha")
    ap.add_argument("--saida", help="arquivo de saída (padrão: sobrescreve a planilha, após criar backup)")
    ap.add_argument("--simular", action="store_true", help="não grava, só mostra o resultado")
    args = ap.parse_args()

    wb = openpyxl.load_workbook(args.planilha)  # mantém as fórmulas
    ws = wb.active
    cab = {c.value: c.column for c in ws[1] if c.value}
    for nome in [COL_ID, COL_ACCESS, *COLS_TA, *COLS_FT, COL_VAL, COL_AUTOR]:
        if nome not in cab:
            raise SystemExit(f"Coluna não encontrada: {nome}")

    registros = []
    for linha in range(2, ws.max_row + 1):
        rid = ws.cell(linha, cab[COL_ID]).value
        if vazio(rid):
            continue
        aprov_ta = sum(eh_sim(ws.cell(linha, cab[c]).value) for c in COLS_TA)
        ft_avaliado = any(not vazio(ws.cell(linha, cab[c]).value) for c in COLS_FT)
        claude_ft = eh_sim(ws.cell(linha, cab[COLS_FT[0]]).value)
        if aprov_ta <= 1:
            estrato = "TA-rejeitados"
        elif ft_avaliado and not claude_ft:
            estrato = "FT-rejeitados-Claude"
        else:
            estrato = None  # aprovados pelo Claude ou sem texto completo: não sorteados
        val = ws.cell(linha, cab[COL_VAL]).value
        registros.append({"linha": linha, "id": rid, "aprov_ta": aprov_ta, "estrato": estrato,
                          "inicial": str(val).strip() == "Sim", "pendente": str(val).strip() == "Pendente",
                          "marcado_sem_pdf": str(val).strip() == SEM_PDF,
                          "sem_pdf": str(val).strip() == SEM_PDF
                          or str(ws.cell(linha, cab[COL_ACCESS]).value).strip().lower() == "no access",
                          "autor_atual": ws.cell(linha, cab[COL_AUTOR]).value})

    # Cobertura de referência: lista inicial no grupo que avançou em título e resumo
    avancou = [r for r in registros if r["aprov_ta"] >= 2]
    cobertura = sum(r["inicial"] for r in avancou) / len(avancou)

    carga = Counter(ws.cell(r["linha"], cab[COL_AUTOR]).value for r in registros if r["inicial"])
    ordem_autores = sorted(AUTORES, key=lambda a: (carga.get(a, 0), a))

    marcar_sem_pdf = []
    # carga atual por autor: lista inicial + pendentes já atribuídos (para equilibrar substitutos novos)
    carga_total = Counter(r["autor_atual"] for r in registros if r["inicial"] or (r["pendente"] and r["autor_atual"]))
    rng = random.Random(SEED)
    sorteados = []
    print(f"Semente: {SEED} | cobertura alvo: {cobertura:.1%} "
          f"({sum(r['inicial'] for r in avancou)}/{len(avancou)} do grupo que avançou em título e resumo)\n")
    for estrato in ESTRATOS:
        grupo = [r for r in registros if r["estrato"] == estrato]
        ja = [r for r in grupo if r["inicial"]]
        meta = math.ceil(round(cobertura * len(grupo), 9))
        faltam = max(0, meta - len(ja))
        candidatos = sorted((r for r in grupo if not r["inicial"]), key=lambda r: int(r["id"]))
        rng.shuffle(candidatos)  # ordem fixa do sorteio para este estrato
        novos, pos = [], 0
        while len(novos) < faltam and pos < len(candidatos):
            r = candidatos[pos]
            autor_fila = ordem_autores[pos % len(AUTORES)]
            pos += 1
            if r["sem_pdf"]:  # sorteado, mas sem texto completo: pula e repõe com o próximo da fila
                if not r["marcado_sem_pdf"]:  # "No access" na coluna Access: registra como "Sem PDF"
                    r["autor_atual"] = r["autor_atual"] or autor_fila
                    marcar_sem_pdf.append(r)
                continue
            if r["pendente"] and r["autor_atual"]:  # já atribuído antes: mantém o autor
                r["autor"] = r["autor_atual"]
            elif pos - 1 < faltam:  # posição original do sorteio
                r["autor"] = autor_fila
                carga_total[autor_fila] += 1
            else:  # substituto novo: vai para o autor com menor carga total
                alvo = min(ordem_autores, key=lambda a: (carga_total[a], ordem_autores.index(a)))
                carga_total[alvo] += 1
                r["autor"] = alvo
            r["estrato_sorteio"] = estrato
            novos.append(r)
        sem_pdf = sum(r["sem_pdf"] for r in candidatos[:pos])
        sorteados += novos
        print(f"{estrato}: total {len(grupo)}, lista inicial {len(ja)}, meta {meta} "
              f"({meta / len(grupo):.1%}), sorteados {faltam}" + (f" (pulados sem PDF: {sem_pdf})" if sem_pdf else ""))

    print(f"\nTotal sorteado: {len(sorteados)}")
    print("Por autor:", dict(sorted(Counter(r["autor"] for r in sorteados).items())))

    if args.simular:
        return

    # Limpa marcações "Pendente" anteriores e grava o sorteio atual
    for r in registros:
        if r["pendente"]:
            ws.cell(r["linha"], cab[COL_VAL]).value = None
            ws.cell(r["linha"], cab[COL_AUTOR]).value = None
    for r in marcar_sem_pdf:
        ws.cell(r["linha"], cab[COL_VAL]).value = SEM_PDF
        ws.cell(r["linha"], cab[COL_AUTOR]).value = r["autor_atual"]
    for r in sorteados:
        ws.cell(r["linha"], cab[COL_VAL]).value = "Pendente"
        ws.cell(r["linha"], cab[COL_AUTOR]).value = r["autor"]

    saida = Path(args.saida) if args.saida else Path(args.planilha)
    if not args.saida:
        backup = saida.with_name(saida.stem + "_backup_antes_sorteio" + saida.suffix)
        shutil.copy2(args.planilha, backup)
        print(f"Backup: {backup}")
    wb.save(saida)

    lista = saida.with_name("validacao_complementar_sorteados.csv")
    with open(lista, "w", encoding="utf-8-sig") as f:
        f.write("Nº;estrato;autor\n")
        for r in sorted(sorteados, key=lambda r: int(r["id"])):
            f.write(f"{r['id']};{r['estrato_sorteio']};{r['autor']}\n")
    print(f"Planilha gravada: {saida}\nLista dos sorteados: {lista}")


if __name__ == "__main__":
    main()
