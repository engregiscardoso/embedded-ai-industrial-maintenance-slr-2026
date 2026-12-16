r"""Move os PDFs da rodada 3 do snowballing da pasta Downloads para snowballing_pdfs.

- Arquivos "Sxxxxx - titulo.pdf" sao movidos como estao.
- PDFs da MDPI (ex.: sensors-20-00823.pdf) sao renomeados para "Sxxxxx - titulo.pdf".
- Copias duplicadas do Chrome ("... (1).pdf") sao ignoradas.
- Ao final grava saida_rodada3/status_downloads_rodada3.csv com baixado/faltando
  para os 151 artigos com Y do Claude e do GPT e os 193 novos com 2+ votos apos o Grok.

Uso (dentro de Final/5_snowballing):
    ..\..\.venv\Scripts\python.exe saida_rodada3\mover_pdfs_rodada3.py
    ..\..\.venv\Scripts\python.exe saida_rodada3\mover_pdfs_rodada3.py --downloads "C:\caminho\Downloads"
"""
import argparse, csv, re, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent            # saida_rodada3
DEST = HERE.parent / "snowballing_pdfs"
LISTAS = [HERE / "baixar_rodada3_claude_gpt.csv", HERE / "baixar_rodada3_novos_grok.csv"]
OUTROS = {"1-s2.0-S0263224125032592-main.pdf": "S01701", "1-s2.0-S0263224126003878-main.pdf": "S01712", "1-s2.0-S259012302602133X-main.pdf": "S01745", "1-s2.0-S3117511226000941-main.pdf": "S01788", "1-s2.0-S1995822626006047-main.pdf": "S01790", "1-s2.0-S0952197626025546-main.pdf": "S01794", "TSP_CMES_85747.pdf": "S01775"}  # baixados com o nome do site
MDPI = [["S01387", "sensors", 23, 839], ["S01396", "sensors", 23, 3978], ["S01430", "sensors", 23, 9437], ["S01461", "electronics", 13, 2975], ["S01529", "symmetry", 16, 1461], ["S01535", "electronics", 15, 3753], ["S01555", "sensors", 22, 4427], ["S01556", "sensors", 22, 7330], ["S01560", "electronics", 12, 1170], ["S01562", "sensors", 23, 3894], ["S01645", "processes", 13, 815], ["S01650", "applsci", 15, 3577], ["S01731", "machines", 14, 375], ["S01736", "electronics", 15, 1631], ["S01770", "wevj", 17, 357], ["S01795", "electronics", 15, 4262], ["S01807", "sensors", 26, 6449], ["S01813", "machines", 14, 1276]]
MDPI += [["S01287", "sensors", 19, 4827], ["S01318", "sensors", 20, 5112], ["S01345", "applsci", 11, 7282], ["S01395", "sensors", 23, 4295], ["S01412", "sensors", 23, 7141], ["S01437", "sensors", 24, 824], ["S01457", "electronics", 13, 2419], ["S01482", "machines", 13, 73], ["S01493", "processes", 13, 1239], ["S01496", "applsci", 15, 5185], ["S01506", "sensors", 25, 5733], ["S01521", "sensors", 23, 3157], ["S01523", "metals", 13, 822], ["S01581", "sensors", 24, 353], ["S01615", "machines", 12, 792], ["S01624", "electronics", 13, 4912], ["S01629", "actuators", 14, 17], ["S01634", "applsci", 15, 1564], ["S01648", "energies", 18, 1516], ["S01685", "entropy", 27, 1011], ["S01690", "machines", 13, 1001], ["S01751", "ai", 7, 208], ["S01759", "lubricants", 14, 249], ["S01760", "sensors", 26, 4104], ["S01769", "sensors", 26, 4451], ["S01779", "sensors", 26, 5065], ["S01784", "make", 8, 249], ["S01816", "machines", 14, 1298]]

ap = argparse.ArgumentParser()
ap.add_argument("--downloads", default=str(Path.home() / "Downloads"))
ap.add_argument("--simular", action="store_true", help="so mostra o que faria")
a = ap.parse_args()
down = Path(a.downloads)
DEST.mkdir(exist_ok=True)

alvo = {}
for lista in LISTAS:
    if not lista.exists():
        continue
    with open(lista, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            alvo[r["id"]] = r

def nome_final(sid):
    t = re.sub(r'[:"/\\|?*<>]', "", str(alvo[sid]["title"]).lower())
    t = re.sub(r"\s+", " ", t).strip()[:150]
    return f"{sid} - {t}.pdf"

movidos = 0
def mover(src, nome):
    global movidos
    dst = DEST / nome
    if dst.exists():
        return
    print(("[simular] " if a.simular else "") + f"{src.name}  ->  {nome}")
    if not a.simular:
        shutil.move(str(src), str(dst))
    movidos += 1

# 1) arquivos ja nomeados Sxxxxx - ...pdf
for p in sorted(down.glob("S0*.pdf")):
    if re.search(r"\(\d+\)\.pdf$", p.name):
        continue
    sid = p.name[:6]
    if sid in alvo:
        # "S00553.pdf" (so o id) vira "S00553 - titulo.pdf"
        mover(p, nome_final(sid) if p.stem == sid else p.name)

# 1b) PDFs salvos com o nome do site
for arq, sid in OUTROS.items():
    if (down / arq).exists() and sid in alvo:
        mover(down / arq, nome_final(sid))

# 1c) baixados com o nome do site que contem o DOI (Sage, Nature, Frontiers...)
for sid, r in alvo.items():
    if any(DEST.glob(f"{sid}*.pdf")):
        continue
    suf = str(r["doi"]).lower().split("/", 1)[-1]
    chaves = {suf, suf.replace(".", "-"), suf.replace("/", "_")}
    if str(r["doi"]).startswith("10.3389"):
        chaves.add(suf.rsplit(".", 1)[-1])   # Frontiers: fphy-17-1773784.pdf
    achados = [p for p in down.glob("*.pdf") if not re.search(r"\(\d+\)\.pdf$", p.name)
               and any(k and k in p.name.lower() for k in chaves)]
    if achados:
        mover(sorted(achados)[-1], nome_final(sid))

# 1d) baixados com o nome do site que contem o titulo (Sage: autor-et-al-ano-titulo.pdf)
def palavras(t):
    return re.findall(r"[a-z0-9]+", str(t).lower())
for sid, r in alvo.items():
    if any(DEST.glob(f"{sid}*.pdf")):
        continue
    tw = [w for w in palavras(r["title"]) if len(w) > 3][:6]
    if len(tw) < 4:
        continue
    achados = [p for p in down.glob("*.pdf") if not re.search(r"\(\d+\)\.pdf$", p.name)
               and set(tw) <= set(palavras(p.stem))]
    if achados:
        mover(sorted(achados)[-1], nome_final(sid))

# 2) MDPI: <revista>-<vol>-<artigo>.pdf  (pode ter -v2 no fim)
for sid, rev, vol, art in MDPI:
    pad = re.compile(rf"^{re.escape(rev)}-{vol:02d}-0*{art}(-v\d+)?\.pdf$", re.I)
    achados = [p for p in down.glob("*.pdf") if pad.match(p.name)]
    if achados:
        mover(sorted(achados)[-1], nome_final(sid))

# 3) status
tem = {p.name[:6] for p in DEST.glob("S0*.pdf")}
with open(HERE / "status_downloads_rodada3.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["id", "doi", "titulo", "status"])
    for sid, r in alvo.items():
        w.writerow([sid, r["doi"], r["title"], "baixado" if sid in tem else "faltando"])
falt = [s for s in alvo if s not in tem]
print(f"\nMovidos agora: {movidos}. Com PDF: {len(alvo) - len(falt)} de {len(alvo)}. Faltando: {len(falt)}")
print(" ".join(falt))
