# Auditoria sistemática das imagens JP × EN × PT-BR — Discos 1 e 2 (17/11/2026)

Escrito para: Mike. Só leitura dos arquivos dos jogos e dos builds; nada oficial mudou. Inventários: `INVENTARIO_D1.tsv`,
`INVENTARIO_D2.tsv` (colunas pedidas: identificador, arquivo, texto JP, texto EN, estado PT-BR, tradução EN não aproveitada,
candidata aprovada, preservação intencional, necessidade real, classe, evidência). Evidência visual: `folhas/`, `dados/png/`.

## Método (sem depender do inventário anterior nem do manifesto)

1. **Levantamento direto dos arquivos do jogo** (`scripts/levantar_texturas.py`): todo GPDA do `RES.DAT` JP e EN, inclusive os que
   estão dentro de entradas comprimidas (o leitor do projeto não aceitava nomes em Shift-JIS: leitor tolerante só para a auditoria);
   cada textura GIM decodificada e identificada pelo hash dos pixels. Mais: `first.dat` (14 texturas por disco), `ICON0.PNG`,
   `PIC1.PNG` e os vídeos `.pmf`.
2. **Pareamento JP × EN por caminho** e diferença visual (`comparar_jp_en.py`): px com Δ > 48 concentrados = mudança real;
   Δ pequeno espalhado = recompressão do EN (classificado como ruído: 2 no D2, `bd_gbg`/`bd_sbg`); textura idêntica = sem
   mudança (1.028 no D1, 1.035 no D2).
3. **Estado PT real** (`classificar.py`, `estado_build_pt.py`): manifesto atualizado + imagens que o construtor já gera + **o
   conteúdo do último build PT de cada disco** (D1: candidata de 13/11; D2: F14), comparado pixel a pixel com o JP. Os dois discos
   são construídos sobre a base JAPONESA: textura sem substituta aparece em japonês.
4. **Revisão visual** de todo caso sem PT ou sem decisão registrada (folhas `D2_A…E`, `first.dat`, ICON0/PIC1).

## Números

| | Disco 1 | Disco 2 |
|---|---|---|
| texturas GIM comparadas (entradas / conteúdos distintos JP) | 2.072 / 996 | 1.810 / 1.168 |
| + `first.dat`, ICON0, PIC1, vídeos | 14 + 2 + 3 | 14 + 2 + 3 |
| **imagens em que o EN mudou o conteúdo** | **247** texturas (+1 só no EN) + ICON0 + PIC1 + 2 vídeos | **162** texturas + `tt_cesa` + PIC1 |
| já resolvidas em PT-BR | 247 (manifesto 242: balões, Extras e aviso de ficção; construtor oficial 5: `et_bg`, `fl_info`×4) + 2 vídeos | 125 (manifesto 105; construtor oficial 20, incl. CGs "Visão de…", KIFK_0028TD, `et_bg2`, `fl_info2`) |
| preservadas intencionalmente (decisão registrada) | — | 10 (9 balões de conteúdo reservado + CG306A, não usado) |
| **realmente esquecidas (NOVA PENDÊNCIA)** | **2**: `ICON0.PNG`, `first.dat tt_cesa` | **28**: 9 ícones de Record × (128 + 64×48 + arte do cut-in) + `tt_cesa` |
| sem conteúdo textual relevante | PIC1 (EN só pôs créditos), TKD0080E (só existe no EN) | PIC1, vídeos (idênticos JP/EN) |

## Por que o "LOVE" (e os outros 8 ícones) só apareceram agora

* No **Disco 1**, o EN **não** traduziu nenhum ícone de Record (as 64 texturas ORN são iguais no JP e no EN) e você decidiu, em
  25/10, mantê-los em JP. No **Disco 2** o EN traduziu **12** ícones. O inventário do D2 os marcou "mantidos em JP **por analogia**
  ao D1 — **CONFIRMAR com o Mike**", mas essa confirmação nunca foi apresentada: a analogia era falha (no D1 o EN também estava em JP).
  3 deles já foram resolvidos (153/154 LUTAR/DEFENDER; 118 LOVE); **faltam 9**.
* `tt_cesa` e `ICON0` nunca entraram em inventário nenhum: o levantamento anterior só leu o `RES.DAT`.

## Novas pendências (decisão sua — nada foi produzido)

**1. Disco 2 — 9 ícones de Record que o EN traduziu** (folhas `D2_A_icones_record_128.png`, `D2_B_icones_record_64.png`,
`D2_C_cutins_record.png`). Cada um aparece em 3 texturas: ícone da Lista O.R.E. (128×128), ícone pequeno (64×48) e o cut-in
"Pegou!" (a arte do cut-in é a do ícone; o "Pegou!" final já está aplicado).

| Record | JP | EN | nome PT do Record no texto do jogo |
|---|---|---|---|
| ORN102 | 中学生 | MIDDLE SCHOOLER | Aluna do fundamental |
| ORN103 | 高校生 | HIGH SCHOOLER | Aluna do ensino médio |
| ORN120 | 理性 × 本能 | reason × INSTINCT | Seguir o instinto |
| ORN123 | うふ〜ん | Ufuu~n | — (interjeição) |
| ORN124 | あは〜ん | Ahaa~n | — (interjeição) |
| ORN126 | オタクっ娘あつまれ〜 | Otaku Girls Unite | Garotas Otaku, Juntem-se! |
| ORN146 | ロリコン | LOLICON | Lolicon |
| ORN149 | 腐 | ROTTEN | Porque ela é podre. |
| ORN155 | ひっさつわざ | Special Move | GOLPE ESPECIAL |

Alternativas: (a) traduzir para PT (como LUTAR/DEFENDER), usando o EN como referência gráfica; (b) usar o EN original (como o
LOVE); (c) manter em JP (como os ícones do D1). Pode ser uma escolha por ícone.

**2. Discos 1 e 2 — `first.dat` › `logo/tt_cesa.gim` ("ご注意")**: aviso legal de direitos autorais (lei japonesa) na abertura.
No D1 o EN manteve o JP; no D2 o EN o trocou pela própria tela de créditos. Alternativas: traduzir o aviso para PT; manter em JP.

**3. Disco 1 — `ICON0.PNG`** (ícone do jogo no menu do PSP): 「インストールデータ」 → EN "INSTALL DATA". Alternativas: PT
("DADOS DE INSTALAÇÃO"), EN, ou manter JP.

## Confirmação de cobertura

Todas as texturas em que o EN difere do JP nos dois discos estão no inventário com classe final; as diferenças não textuais
(recompressão) foram separadas pela métrica e conferidas por amostragem visual. **A etapa gráfica NÃO está 100 % concluída**: faltam
as decisões acima (30 recursos: 28 no D2 e 2 no D1).
