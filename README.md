# Embedded AI for Industrial Maintenance — Systematic Literature Review 2026

Este repositório reúne o código, as exportações das bases bibliográficas e a planilha de análise usados na revisão sistemática sobre inteligência artificial embarcada aplicada à manutenção industrial.

## Arquivos principais

- `proc_refs_epdm_AGO_2026.ipynb`: notebook que importa, padroniza, combina, filtra e exporta as referências bibliográficas.
- `scopus_*.bib`: exportações da Scopus em formato BibTeX.
- `ieee_*.csv`: exportações da IEEE Xplore em formato CSV.
- `acm_*.bib`: exportações da ACM Digital Library em formato BibTeX.
- `refs_excel_ago_2026_final_avaliado_com_resumos_spqs_revisao.xlsx`: planilha consolidada com as decisões de inclusão e exclusão, justificativas, resumos e respostas às questões de pesquisa.

## Ambiente de execução

O notebook foi preparado para execução no Google Colab e utiliza:

- Python;
- `pandas` para manipulação das tabelas;
- `bibtexparser` para leitura dos arquivos BibTeX;
- Google Drive para armazenar arquivos de entrada e resultados.

Antes de executar, ajuste no notebook os caminhos que começam com `/content/drive/MyDrive/` para o diretório em que os arquivos foram salvos no seu Google Drive. Em seguida, execute as células na ordem apresentada.

## Funcionamento do código

### 1. Preparação do ambiente

O notebook importa as bibliotecas, instala a versão utilizada do `bibtexparser`, monta o Google Drive e configura a exibição dos DataFrames.

### 2. Carregamento das bases

As exportações da Scopus e da ACM são lidas como BibTeX. As exportações da IEEE Xplore são lidas como CSV. Quando uma base foi exportada em mais de um arquivo, o código carrega cada parte separadamente e depois usa `pd.concat()` para reuni-las em um único DataFrame da respectiva base.

### 3. Padronização dos campos

Como cada base usa nomes diferentes para os mesmos metadados, o código converte os campos para uma estrutura comum:

- autores;
- título;
- ano;
- periódico ou evento;
- número de citações;
- DOI;
- link;
- resumo;
- palavras-chave;
- ISSN e ISBN;
- idioma;
- tipo de documento;
- base de origem.

Campos ausentes em uma determinada base são mantidos vazios. Na ACM, `booktitle` e `journal` são combinados para formar o campo comum de periódico ou evento.

### 4. União e normalização

Os DataFrames padronizados são combinados em uma única tabela. O código trata valores ausentes, converte anos para formato numérico e normaliza títulos, resumos e palavras-chave. Os títulos são convertidos para letras minúsculas e têm espaços externos removidos para facilitar a identificação de duplicatas.

### 5. Remoção de duplicados

As referências duplicadas são identificadas pelo título normalizado. O notebook também gera uma relação separada das duplicatas para inspeção manual. Depois da ordenação por título e fonte, apenas uma ocorrência de cada título é mantida na base principal.

Essa etapa deve ser revisada quando dois trabalhos diferentes tiverem títulos idênticos ou quando versões do mesmo estudo tiverem pequenas diferenças no título. DOI, autores, ano e fonte devem ser consultados nesses casos.

### 6. Seleção por tipo de documento

O notebook mantém os tipos documentais definidos no código e padroniza suas denominações. Artigos, trabalhos de conferência, capítulos, revisões e registros sem tipo informado podem seguir para as etapas posteriores, conforme a configuração atual.

### 7. Aplicação da string de busca

A função `apply_query()` procura grupos de termos relacionados a:

- contexto industrial;
- manutenção, monitoramento, diagnóstico e falhas;
- sistemas embarcados, edge e recursos limitados;
- inteligência artificial e aprendizado de máquina.

A busca é aplicada separadamente ao título, resumo, palavras-chave dos autores e palavras-chave indexadas. Uma referência segue para a lista filtrada quando atende aos grupos exigidos em pelo menos um desses campos.

O filtro automático serve para triagem bibliográfica. A decisão final de inclusão depende da aplicação dos critérios da revisão ao título, resumo e, quando disponível, ao texto completo.

### 8. Identificação de revisões e surveys

O código identifica revisões e surveys pelo tipo documental e pela ocorrência desses termos nos campos textuais. Esses registros são exportados separadamente e removidos da lista destinada à seleção de estudos primários.

### 9. Exportação dos resultados

Ao final, o notebook pode gerar:

- uma lista de duplicatas para conferência;
- uma lista de revisões e surveys;
- a base filtrada de estudos primários em CSV;
- a base filtrada de estudos primários em Excel.

Os caminhos e nomes dos arquivos de saída podem ser alterados nas últimas células do notebook.

## Por que exportar as bases em partes

As plataformas bibliográficas podem limitar a quantidade de registros por exportação, interromper downloads extensos ou omitir campos quando uma consulta retorna muitos resultados. Por isso, uma busca ampla deve ser exportada em partes controladas, por exemplo, por intervalo de anos ou por lotes numerados.

Dividir a exportação reduz o risco de uma base aparentemente completa conter apenas parte dos resultados. Cada arquivo deve ter um nome que identifique a base, o período e, quando necessário, o número da parte. Todas as partes devem ser importadas e concatenadas antes da remoção de duplicados e da aplicação dos filtros.

Para garantir que nenhum artigo ficou de fora:

1. registre o total informado pela plataforma no momento da busca;
2. registre quantos itens foram exportados em cada parte;
3. confirme que a soma das partes corresponde ao total exibido pela base;
4. confira com `DataFrame.info()` ou `len()` quantos registros cada arquivo importou;
5. confira o total novamente logo após o `pd.concat()`;
6. aplique a remoção de duplicados somente depois dessa reconciliação;
7. preserve os arquivos brutos de cada exportação para permitir auditoria e reprodução.

Se a plataforma limitar o tamanho de cada lote, os intervalos não devem se sobrepor nem deixar lacunas. Quando houver sobreposição deliberada, ela deve ser documentada e resolvida na etapa de duplicatas. Essa conferência é essencial porque um arquivo ausente ou uma exportação incompleta altera o universo de artigos antes mesmo da triagem.

## Reprodução do processamento

1. Faça as buscas nas bases com a string definida no protocolo da revisão.
2. Exporte todos os resultados, dividindo-os em partes quando necessário.
3. Salve os arquivos brutos no Google Drive.
4. Atualize no notebook os caminhos e a lista de partes de cada base.
5. Execute as células de carregamento e confira os totais importados.
6. Execute as etapas de padronização, combinação e normalização.
7. Inspecione as duplicatas e os tipos documentais.
8. Execute a seleção pela string e a separação das revisões.
9. Exporte os resultados e preserve os arquivos intermediários usados na auditoria.

## Observações de manutenção

Ao adicionar uma nova exportação, inclua uma nova célula de leitura ou adapte as células existentes e adicione o DataFrame ao `pd.concat()` correspondente. Verifique também se os nomes das colunas da plataforma continuam iguais aos mapeamentos do notebook, pois as bases podem alterar seus formatos de exportação.

As decisões registradas na planilha de análise representam uma etapa posterior ao processamento bibliográfico. O notebook prepara o conjunto de referências; a planilha conserva a triagem, a leitura completa, as justificativas e a extração das informações usadas na revisão.
