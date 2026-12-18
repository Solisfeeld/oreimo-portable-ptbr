# G-11 — `bd_tbg` V3 do D1 — APROVADO (17/12/2026) — SOMENTE LEITURA

Aprovação: `AG/PROMPT_MIKE_17DEZ_G11_APROVACAO_BD_TBG_D1.md` (texto integral). Candidata apresentada em `AG/G11_BD_TBG_V3_D1_17DEZ/`
(LEIA-ME, folhas 1×/4×/8×/16×). **G-11 ENCERRADO.** Nenhuma ISO foi construída para este recurso, e nenhuma deve ser.

## Recurso aprovado (preservar exatamente)

| Item | Valor |
|---|---|
| Arquivo | `D1_bd_tbg_V3_APROVADO_G11.png` (cópia byte a byte de `G11_BD_TBG_V3_D1_17DEZ/candidata/D1_bd_tbg_subtitulo_v3_17dez.png`) |
| md5 | `cb770a9c069169036824d79b209e9901` |
| sha256 | `bae086794ae64a5929d7967d91305e123982e48d2cd915706f9aca190a9c406e` |
| Destino | D1, `RES.DAT` › `image_block/title/bd_tbg.gim` (512×272, GIM formato 5 = P8 com paleta RGBA8888) |
| GIM codificado pela A3 (simulação em memória, 17/12) | sha256 `144a08604a755f28c7c26c7264f35e2d1c2b3e437895531d1f0c736f4cd9a1d9`; quantização: nenhuma; ciclo PNG→GIM→PNG: 0 px diferentes |
| Base | D1 JP `RES.DAT` (sha256 7577e395…), GIM md5 89fd766045b575d6f67a73b6e17e64e6 |

O que foi aprovado e tem de ser preservado:
- o logotipo verde original do D1 e o ■ original, pixel a pixel (0 px alterados fora da faixa linhas 94–106 / colunas 216–353);
- a tipografia, o antisserrilhado e o espaçamento da V3 (Jost 10,75 px, peso 525, entreletra −0,1, base 103,75, início 229,5; 75 % V1 + 25 % V2);
- a paleta de 197 cores, todas da paleta do JP do D1;
- o texto "quebra-blocos troca-roupa".

**A V3 rosa do D2 continua aprovada e intocada:** `IF/candidatas/d2/bd_tbg_subtitulo_v3_01dez.png`, md5 `2c4c4d1445b8b09c1e5bfadb200de9b0`,
sha256 `c776e3902ea35a675fe4d2cc65be0ee02785aa53c21cc54874935559f5db2825`, manifesto 22NOV_ap l.352 (D2).

## Procedimento de integração ao build definitivo (22NOV_aq)

1. No 22NOV_aq, acrescentar **uma linha nova do D1** (o 22NOV_ap não tem `bd_tbg` do D1; hoje a entrega usa a saída do construtor
   `ferramentas/imagens_texto.py` › `bd_tbg.gim`):
   - disco `1`; recurso `bd_tbg.gim`; caminho `image_block/title/bd_tbg.gim`;
   - candidata: o caminho completo deste arquivo, com o md5 e o sha256 acima;
   - aprovação visual: texto de aprovação, sem as palavras que a A3 lê como pendentes (CANDIDATA|aguarda|conferir|pendente|derivado).
2. Manter a linha 352 do D2 sem alteração.
3. A A3 tem de registrar "PRONTO" para a chave do D1, com 0 px no ciclo e sem aviso de quantização, e o sha256 do GIM tem de ser igual ao da tabela acima.
4. Depois do build do D1:
   - extrair `image_block/title/bd_tbg.gim` do `RES.DAT` da ISO, decodificar e comparar pixel a pixel com este PNG (0 px);
   - conferir que o D2 continua com o GIM da V3 rosa.
   O extrator de referência é `reproducao/g11_bd_tbg_extrair_17dez.py`.
5. Sem PPSSPP no D1: o minijogo não existe no D1 (nem no JP), e o desbloqueio artificial é proibido. A conferência é a do item 4.
6. Isto só vale num build novo do D1, autorizado pelo Mike. A entrega atual (1ea0b2ba) não muda.

## Reprodução

`reproducao/`: `g11_bd_tbg_extrair_17dez.py` (texturas), `g11_bd_tbg_v3_d1_17dez.py` (gera e prova contra a V3 do D2),
`g11_bd_tbg_folhas_17dez.py` (folhas), `bd_tbg_subtitulo_01dez.py` (módulo base da V3, cópia). `medidas_D1_v3_17dez.json`. `SHA256SUMS.txt`.
