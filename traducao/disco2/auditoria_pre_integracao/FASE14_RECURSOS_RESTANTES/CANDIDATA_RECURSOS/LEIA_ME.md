# CANDIDATA_RECURSOS (Fase 14): arquivos isolados para integração futura

**Nada aqui foi aplicado ao projeto.** Ficaram intactos:
* as cenas e o consolidado oficiais;
* o envpsp, o `album.tsv`, as imagens e o construtor;
* as ISOs;
* a candidata da Fase 13.

Esta candidata **soma-se** à candidata editorial da Fase 13 (`../FASE13_REVISAO_EDITORIAL_AUTONOMA/CANDIDATA_EDITORIAL/`). As
cenas não mudam nesta fase.

## Conteúdo

### `baloes/<IMAGEM>.gim.png` (82)

* **O que é:** balões de réplica em PT, 512×128 RGBA.
* **Nome:** a chave que `imagens_pt` usa para trocar a entrada global (`image_tukkomi/`) e a cópia da cena.
* **Base:** original JP do Disco 2 (`build/imagens/disco2/jp/image_tukkomi__*.png`), desenhado com o método aprovado do Disco 1 (`tukkomi.limpar` + `desenhar_linha`).

### `imagens/<NOME>.png` (13)

* **O que é:**
  * 9 cartões de troca de ponto de vista (CG302A–305A e CG307A–311A);
  * CG201C;
  * `et_bg2`;
  * as cópias `fl_info*.gim.gz`.
* **Base:** original JP do Disco 2 (`fl_info*`: a PT gerada pelo construtor). Todas estão na paleta JP.

### `album.tsv`

* **O que é:** 58 títulos com PT (57 novos e 1 que já existia) e 13 sem PT, que mantêm o JP.
* **Base:** `traducao/disco2/sistema/album.tsv` (com o mesmo JP).

### `envpsp.tsv`

* **O que é:** o envpsp da Fase 13 com mais 231 títulos de cena sincronizados (só linhas que estavam vazias).
* **Base:** `CANDIDATA_EDITORIAL/envpsp.tsv` da Fase 13.

### `MANIFESTO.tsv`

SHA-256 de cada arquivo e da sua base.

## ISO experimental (só teste, fora do projeto)

`build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso`, construída na raiz isolada `build/fase14/raiz` e conferida por
`scripts/verificar_iso_f14.py`. Essa raiz é a da Fase 13, acrescida destes arquivos.

## Para integrar (só com autorização, depois dos passos da Fase 13)

1. Copiar `album.tsv` e `envpsp.tsv` para `traducao/disco2/sistema/`. Antes, conferir que o oficial ainda é igual à base do manifesto. O envpsp pode ser refeito rodando `sincronizar_envpsp.py --disco 2` depois da importação das 2.567, sem `--atualizar`.
2. Colocar os PNGs dos balões e das imagens onde o construtor do Disco 2 os aplica. Hoje é a pasta gerada `build/imagens/disco2/pt_ui/`. Para ser reprodutível, é melhor um gerador versionado (as decisões de texto estão em `scripts/baloes_decisoes.py` e o desenho em `scripts/gerar_baloes.py` / `scripts/imagens_f14.py`); isso é uma mudança de ferramenta e pede autorização à parte.
3. Fazer o build e conferir o resultado com `scripts/verificar_iso_f14.py`. A ISO oficial deve coincidir com a ISO candidata se as entradas forem as mesmas.
