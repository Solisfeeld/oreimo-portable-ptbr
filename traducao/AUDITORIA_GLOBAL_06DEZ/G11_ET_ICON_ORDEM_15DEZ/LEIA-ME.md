# G-11: ordem do nome do minijogo no menu Extras do D2 (15/12/2026)

Pedido do Mike, feito na conferência do G-1: `AG/PROMPT_MIKE_15DEZ_G1_APROVACAO_ET_ICON.md`.

**APROVADAS pelo Mike em 15/12 (et_icon e et_icon2; `AG/PROMPT_MIKE_15DEZ_G11_APROVACAO_ET_ICON.md`).** Reservadas para o manifesto
22NOV_aq, linhas 368 e 369 (`AG/DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`); os PNGs ficaram só para leitura. Conferência no PPSSPP: na ISO
de teste consolidada. Abaixo, o registro original da candidata.
- Não está no manifesto 22NOV_ap nem no 22NOV_aq.
- Nenhuma ISO foi gerada.
- Nenhum recurso aprovado foi alterado.

## 1. Nomenclatura: glossário e ocorrências nos dois discos

- **Padrão do glossário:** 着せ替えブロック崩し = **quebra-blocos troca-roupa** (`GLOSSARIO.md`, linhas 247 e 290; também em
  `traducao/disco2/humana/glossario_consolidado.tsv`).
- **Fala que cite o minijogo:** não há nenhuma no texto das cenas nem no envpsp dos dois discos (busca por 着せ替え/ブロック崩し no JP).

| Disco | Recurso | O que aparece hoje | Situação |
|---|---|---|---|
| D1 | `bd_tbg` (logotipo do minijogo) | ■quebra-blocos troca-roupa (feito pelo construtor, `imagens_texto.py`) | igual ao glossário |
| D1 | `et_icon` (Extras) | não tem o ícone do minijogo (5 ícones: ÁLBUM … LISTA O.R.E.) | não se aplica |
| D2 | `bd_tbg` (logotipo do minijogo) | ■quebra-blocos troca-roupa (`bd_tbg_subtitulo_v3_01dez.png`, manifesto linha 352) | igual ao glossário |
| D2 | demais texturas do minijogo com texto (`bd_mclear/mcomp/mlost/mstart`, `bd_pmenu`, `bd_smenu`, `bd_tmenu`, `bd_thelp01`, `bd_gbg`, `bd_sbg`; conferidas no JP) | não trazem o nome do minijogo | não se aplica |
| D2 | **`et_icon`** (Extras, 6 ícones) | **TROCA-ROUPA / QUEBRA-BLOCOS** | **invertido: corrigido nesta candidata** |
| D2 | **`et_icon2`** (Extras, 7 ícones, com CENÁRIOS EXTRAS) | **TROCA-ROUPA / QUEBRA-BLOCOS** | **invertido: candidata gerada para sua decisão (ver §4)** |

- **Origem do erro:** o rótulo de 2 linhas da v3/v4/v5 (`RETOMADA_CORRECOES_15NOV/scripts/extras_d2.py`, `ROT2`) pôs TROCA-ROUPA em cima.
- **Alternativa de 3 linhas:** a alternativa da época (`--tres-linhas`) já usava a ordem do glossário: QUEBRA- / BLOCOS / TROCA-ROUPA.

## 2. Método

Nenhum trabalho anterior foi refeito. O script é `AG/scripts/g11_et_icon_ordem_15dez.py`; o log está em `geracao.log`.

1. **Reprodução da v5:** refiz a chamada que gerou a v5 aprovada (`extras_d2_v5.compor`, sobre a base v4). Ela reproduz a v5 byte a
   byte nas duas texturas (md5 2fb9b0b1… e b3b776c7…).
2. **Ordem nova:** a mesma chamada, mudando só a ordem das linhas: QUEBRA-BLOCOS na linha de cima (base 43), TROCA-ROUPA na de baixo
   (base 51). Ficaram iguais à v5:
   - fonte (M PLUS Rounded 1c Medium), corpo 7,25 e cor;
   - espaçamento entre letras −0,30 px;
   - condensação das letras a 0,806 com a espessura da haste mantida (0,88 px);
   - largura da linha mais larga, 44,0 px;
   - distância mínima entre letras, 0,48 px;
   - centro do bloco e paleta.
3. **Correção E5, candidata A:** igual à da etapa E5. O RGB dos texels de alfa 0 passa a 255,255,255, a cor do JP. A textura vigente
   (E5 A) é exatamente a v5 com essa troca; isso foi conferido.

## 3. Verificações (medidas)

| | et_icon | et_icon2 |
|---|---|---|
| Textura de comparação (vigente) | `E5_TRANSPARENCIAS_07DEZ/candidatas/D2__…et_icon.gim.gz__CANDIDATA_A.png` (md5 08bbcfba…) | `…et_icon2.gim.gz__CANDIDATA_A.png` (md5 8b59e2f9…) |
| Pixels diferentes da vigente | 470 (x 1–45, y 37–52) | 464 (x 1–45, y 37–52) |
| Pixels diferentes fora do rótulo do 1º ícone | **0** | **0** |
| RGB dos texels de alfa 0 | só 255,255,255 (E5 preservada) | só 255,255,255 |
| Cores / dentro da paleta vigente | 256 / sim | 255 / sim |
| Codificador da A3 (encode_to_gim P8 → decodifica) | idêntico, sem aviso | idêntico, sem aviso |
| md5 da candidata | 58af300d78799a166e1c6dc9ea9dd416 | a3dd5fe7057a34ff1cb78165105b7d10 |
| sha256 da candidata | 10c5efff4d34efead3952be59f871c70c77436c78b21e192cd0cf9d471fb4354 | 79ab2ed0a91fc995a843ae50d490ed24e7437c3f03af523799b6c1dbdf9b6f98 |

- **Fora do rótulo do minijogo:** os demais ícones, os rótulos e, no `et_icon2`, o CENÁRIOS EXTRAS não mudaram (0 pixel).
- **Não verificado no jogo:** a regra da etapa (sem ISO) não permite. A conferência no PPSSPP fica para a ISO de teste do 22NOV_aq, se
  você aprovar.

## 4. Arquivos para conferência

- `candidatas/D2_et_icon_v6_ordem_QUEBRA-BLOCOS_TROCA-ROUPA_E5A.png`: **a candidata pedida**. Textura RGBA 512×56 nativa.
- `candidatas/D2_et_icon2_v6_ordem_QUEBRA-BLOCOS_TROCA-ROUPA_E5A.png`: a mesma correção na variante de 7 ícones.
  - O pedido nomeia só o `et_icon`, mas o `et_icon2` tem o mesmo rótulo invertido.
  - Sem ela, os dois menus ficariam diferentes.
  - Gerada só para a sua decisão; não é aplicada sem a sua aprovação.
- `comparacao/<textura>_rotulo_minijogo_8x.png`: o 1º ícone, JP × EN × PT atual × PT corrigido, ampliado ×8 pelo vizinho mais
  próximo (sem suavização), sobre fundo branco e escuro.
- `comparacao/<textura>_textura_1x.png`: a textura inteira na resolução nativa, nos mesmos 4 estados e 2 fundos.
- `comparacao/<textura>_textura_3x.png`: a textura inteira ×3, sem suavização.
- `comparacao/<textura>_{JP,EN,PT_atual,PT_corrigido}_{1x,8x}.png`: cada estado isolado, com alfa, nativo e ×8.

Pacote: `AG/G11_ET_ICON_ORDEM_15DEZ.zip`, com a pasta inteira (29 arquivos, sem recompressão). Enviado ao Mike em 15/12, às 13h08.

## 5. Se aprovada (só com a sua autorização)

- A linha 368 do manifesto (et_icon do D2) passa a apontar para a candidata nova, no 22NOV_aq, no lugar da E5 A.
- Se você aprovar também a do `et_icon2`, ela entra na linha 369.
- Depois: ISO de teste do D2 e conferência no jogo (Extras), junto com os outros itens do 22NOV_aq.
- O D1 não é afetado.
