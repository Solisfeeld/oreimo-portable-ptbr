# Revisão humana — Disco 2

Um arquivo por cena (`<CENA>.tsv`, UTF-8, tabulação), com as mesmas colunas de `traducao/disco2/humana/pendentes.tsv`:
cena, idx, tipo, locutor_jp, locutor_pt, jp, contexto_antes, contexto_depois, codigos, pt, estado, observacoes.

Estados:
* **AGUARDANDO REVISÃO** — tradução provisória; não está nos arquivos de cena nem na ISO.
* **APROVADA** — marcada pelo Mike; só estas são importadas.
* **PENDENTE DE TRADUÇÃO** — `pt` vazio; depende de tradução humana (motivo em `observacoes`).

Nada desta pasta entra no jogo sozinho. Para integrar o que foi aprovado:

    python3 ferramentas/humana_disco2.py importar traducao/disco2/revisao_humana/<CENA>.tsv --simular   # conferir
    python3 ferramentas/humana_disco2.py importar traducao/disco2/revisao_humana/<CENA>.tsv              # gravar

O importador confere que o JP é o mesmo do arquivo de cena e que os códigos do JP (｛N：…｝, ①, ♪) estão no PT,
e não sobrescreve unidade que já tenha PT. Depois: `verificar.py --disco 2`, `auditar_caixas.py --disco 2`, construir.
Gerar/atualizar o arquivo de uma cena: `humana_disco2.py revisao <CENA> [--lote traducao/disco2/lotes_revisao/<CENA>.py]`
(linhas já APROVADAS não são tocadas).
