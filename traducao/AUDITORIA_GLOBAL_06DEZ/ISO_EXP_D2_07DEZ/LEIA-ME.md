# ISO experimental do D2 pós-A6 + E5 (07/12/2026) — construída, validada e testada no PPSSPP

Autorização do Mike, 07/12 ("AUTORIZAÇÃO DE ISO EXPERIMENTAL DO DISCO 2", `AG/PROMPT_MIKE_07DEZ_EXECUCAO_INTEGRACAO.txt`, itens 2, 5, 7 e
9). **ISO descartável de teste: nenhuma ISO oficial, manifesto aprovado ou arquivo da A3 foi alterado. Nada foi promovido.**

## 1. A ISO
| | |
|---|---|
| **ISO experimental** | `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso` — 1.501.853.696 bytes, md5 **0f8c3adc4e7ff492e291af7c7ecb47aa** |
| base (`construir.py --disco 2 --base-jp`, arquivos oficiais) | `build/iso_teste/Oreimo_D2_posA6_base_07dez.iso` (md5 e43a9faf…; intermediária, reprodutível); saída `build/saida_d2_posA6_exp07dez/`; log `construir_base.log` |
| gráficos | A3 OFICIAL (arquivo sem alteração, sha256 0dbbeab7…, PADRAO = 22NOV_ap) executada por `AG/scripts/a3_exp_07dez.py`, que só registra em memória o manifesto experimental |
| manifesto experimental | `MANIFESTO_EXP_E5_D2_07DEZ.tsv` (sha256 88aea174…) = 22NOV_ap (293772fa…, intacto) + lote E5: **51 linhas com o PNG trocado + 2 linhas novas** (sg_new, CUT_PCUT03); `CONFERENCIA_LINHAS.tsv`; script `AG/scripts/exp_manifesto_e5_07dez.py` |
| relatório da A3 | `a3_aplicacao/`: 239 linhas, 234 entram, 5 fora por estado (ORN120 ×2, ORN126 ×3 — como na 22NOV_ap), 239 chaves prontas, 374 entradas RES.DAT + 4 first.dat, resultado OK; recuperação em `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez_recuperacao/` |
| hashes antes/depois | `ANTES_BUILD.txt`, `DEPOIS_BUILD.txt`: entrega D1 53eab298, 22NOV_ap 0bd94f1d, F14 363bddc7, manifesto 293772fa — **inalterados**. Livre: 15,86 → 11,66 GiB |

**Conteúdo:**
- Texto: os arquivos de cena oficiais (A6, as 2.567 unidades, sem retradução; as 18 falas do tipo 104; as 43 regularizadas, só ST/NT).
- `envpsp.tsv` e `album.tsv` oficiais. **As Dicas (E4) e o P08 NÃO foram aplicados**: são propostas sem autorização.
- Gráficos: tudo o que está aprovado no 22NOV_ap, mais as correções de transparência do E5 (só RGB dos texels com alfa 0).
- **Fora do lote**, como decidido:
  - ORN118 LOVE (pequeno e grande) e ORN149 A27m4 (protegido);
  - CUT_ORN120 e CUT_ORN126: linhas pendentes, mantida a versão vigente; a correção fica para junto da decisão estética.
- Total do lote no D2: **53 texturas** (98 folhas no RES.DAT, contando as cópias por cena).

## 2. Validação técnica (só leitura) — `VALIDACAO_ISO_EXP.json/.tsv`, scripts `AG/scripts/validar_iso_exp_d2_07dez.py`
- **Arquivos idênticos à 22NOV_ap:** envpsp.dat, EBOOT.BIN, PARAM.SFO, FONTE.PGF, ICON0, PIC1, UMD_DATA.
- **RES.DAT e first.dat, folha a folha** (gz descomprimido): só 101 folhas diferem.
  - **98 GIM do lote E5, todas OK.** Alfa idêntico, RGB visível idêntico e o GIM final é igual ao PNG da candidata, **inclusive no RGB
    dos texels com alfa 0**. O RGB corrigido sobrevive ao percurso real (PNG → codificador da A3, sem quantização → GIM → ISO).
  - `_AKYO_0000A` OBJ: **exatamente os 18 blocos do tipo 104**, todos em PT, sem japonês (`OBJ_AKYO_0000A_diferencas.txt`).
  - `seekmap/res.map.gz`: o mapa de deslocamentos acompanha o RES.DAT, que cresceu 4 KB.
  - `flowmap/map.dat`: **um nó do Fluxograma que estava em japonês na 22NOV_ap ("彼方のマンション。") agora está em PT ("O apartamento da
    Kanata.")**. Vem de `traducao/disco2/sistema/fluxograma_extra.tsv`, posterior à F14. É um japonês remanescente corrigido.
- **Japonês nos 269 OBJ** (`JP_REMANESCENTE_OBJ.txt`): 4 de 19.053 blocos de texto.
  - 2 são as linhas de depuração do `_AASTARTPOINT` (D-DEP, já conhecidas).
  - 2 são kaomoji dentro de falas PT (`_FAYA_0002A`@105 "|ω・`)", `_KIFK_0026A`@135 "ヽ(`Д´)ﾉ"), que fazem parte do texto.
  - **Nada voltou ao japonês.**
- Log do build: fallback JP só nas 2 de depuração; 0 caixas extras quebradas. Três cenas têm linha acima de 490 px:
  - `_KIFK_0015A` 627 px, `_BKIR_0018A` 519, `_FAYA_0006G` 496;
  - os OBJ são iguais aos da 22NOV_ap, então já existiam;
  - vão para conferência no jogo (E11).
- **Regressões (`testes/`):**
  - A3 32/32;
  - anel_continuo, faixa_branca, fundo_bordas, residuo_verde e acabamento_contorno OK;
  - **roundtrip do D1 35/35** (ISO temporária criada e removida; entrega intacta);
  - teste_quebra 73.916/73.916.
- **Verificação de recursos do D2** (`IF/scripts/verificar_recursos_finais_D2_04dez.py`):
  - resultado idêntico ao da 22NOV_ap: G1, G2, G4 e áudio A1 OK;
  - G3 = exceção documentada do bd_zano/HUD;
  - A2 e A3/A4 = checagens específicas do D1, que falham igual nas duas ISOs.
- `testes/teste_auditoria_d2.py`: depende de `AS 232 FALAS/` (existe só nas raízes de fase). Na raiz da F14 dá 5 falhas contra
  expectativas congeladas da ferramenta de auditoria antiga. Não foi possível determinar se é anterior. Os dados das raízes são idênticos
  aos de antes da limpeza (conferidos arquivo a arquivo). Não afeta a ISO.

## 3. Testes no PPSSPP isolado (sessões `testes/visuais/etapaE_07dez/`)
Config isolada trocada para OpenGL 2× só durante as sessões (backup `build/ppsspp/ppsspp_ini_sw1x_antes_sessoes_E5_07dez.ini`) e
**devolvida a software 1×**. O cartão isolado foi conferido antes e depois: **inalterado** (`testes/visuais/cartao_antes_E5_07dez.sha256`).
Nenhum save foi gravado. A config pessoal foi conferida pelo lançador em cada execução.

| sessão | ISO | modo | o quê |
|---|---|---|---|
| s20 | EXP | OpenGL 2×, vídeo | USOU!! na janela 946 (parede clara) — mesmo roteiro da s16 (22NOV_ap) |
| s24, s29 | EXP | software 1× | título → Extras → Lista O.R.E. (NOVO) → Dicas SIM/NÃO |
| s25 / s26 / s27 | EXP / 22NOV_ap / JP | OpenGL 2×, vídeo | o mesmo caminho dos Extras |
| s28 | 22NOV_ap | software 1× | o mesmo caminho, para comparação pixel a pixel |
| s32 | EXP | software 1× | save No. 05 → janela 215 → SIM → **ramo B do tipo 104** → Histórico → cut-ins "Pegou!" |
| s33 / s34 / s35 | EXP / 22NOV_ap / JP | OpenGL 2×, vídeo | o mesmo caminho até os cut-ins |
| s21, s22, s23, s31 | — | — | DESCARTADAS (roteiro quebrado, save diferente, navegação cega em OpenGL, janela 215 perdida); nada salvo; vídeos `…14-11-13.avi` e `…14-19-38.avi` sem uso |

**Resultados (evidência real, quadros de vídeo do jogo):**
- **USOU!! (P10)** — `jogo_USOU/COMPARACAO_VIDEO_USOU.tsv` e `COMPARACAO_VIDEO_USOU_x6.png`. Mediana dos quadros de cada estado,
  experimental − anterior:
  - **pequeno:** 53 px de tela mais claros, **0 mais escuros**;
  - **grande:** 28 mais claros, **0 mais escuros**;
  - a linha escura das bordas laterais da placa (a do P10) **some**;
  - a franja clara em volta não aumenta (254 contra 263 px).
- **NOVO (P05)** — `jogo_extras/ZOOM_NOVO_JP_ANT_EXP_video_opengl2x_x10.png`:
  - no anterior, letras com bordas escuras e acinzentadas;
  - no experimental, vermelho vivo com bordas rosadas, como o NEW do JP;
  - medida das letras: R médio JP 232 · anterior 219 · experimental 239; luminância 114 · 99 · 117.
- **Extras (et_icon), Lista O.R.E., Dicas (ícones SIM/NÃO)** — `jogo_extras/COMPARACAO_TELAS.tsv`, `FOLHA_TELAS_JP_ANT_EXP.png`,
  `ZOOM_ET_ICON_extras_video_x3.png`, `ZOOM_ICONE_SIM_dica01_video_x3.png`:
  - experimental − anterior: Extras 4.397 px mais claros, Lista 202, Dica SIM 248, Dica NÃO 231;
  - **0 px mais escuros em todas as telas**;
  - os contornos escuros dos ícones de Extras somem;
  - **observação para o Mike:** os rótulos dos ícones de Extras ("TROCA-ROUPA", "ÁLBUM"…) ficam visualmente mais leves, porque a
    borda deixa de escurecer. É o mesmo comportamento do JP.
- **Cut-ins "Pegou!"** (prólogo; ícone da Kirino e do clube de games) — `jogo_cutins/COMPARACAO_TELAS.tsv` e
  `ZOOM_CUTINS_JP_ANT_EXP_video_x3.png`:
  - experimental − anterior: 618 px mais claros e 0 mais escuros (Kirino); 1.777 mais claros e 3 mais escuros (clube);
  - o contorno escuro da borda arredondada do cut-in some, e a borda fica clara como no JP;
  - a animação de entrada roda normalmente nos três vídeos.
- **Software 1×: nada muda.** Extras, Lista O.R.E., Dica 01 e Dica 02 são **idênticos pixel a pixel** entre a 22NOV_ap e a
  experimental (s28 × s24/s29). As diferenças de menu e de uma captura de lista vêm de animação/temporização da captura, não de textura.
- **Tipo 104 (item 9)** — `s32…/capturas/ramo_01…07`, `hist_9…13`:
  - o ramo B aparece **em PT** no jogo: 261 "......Opa, é verdade. Os dados salvos do anterior tão aqui, ó～.", 263 "Então você
    também jogou o anterior direitinho. Obrigada." e 266 "Então tá, é isso aí.", com placas "Kiririn"/"Kuronyan" (na s18, com a
    22NOV_ap, estavam em japonês);
  - o **Histórico** mostra as mesmas falas e nomes em PT;
  - "Leitura dos dados salvos concluída." em PT;
  - na RAM: "セーブデータ" 0 cópias, "きりりん"/"くろにゃん" 0;
  - a ramificação segue normalmente (parque, perguntas, "Pegou!", quarto do Kyousuke).
- **Não testado nesta rodada:**
  - ramos A e C do tipo 104 (exigem outros estados de save, que não serão fabricados);
  - ESCOLHER/USAR? em OpenGL 2× com captura dedicada (a s20 passou pelo menu de Records, mas o recorte não foi medido);
  - ícones grandes ORN100/101 fora das Dicas;
  - CUT_PCUT03 (fim da Conversa a Dois);
  - minijogo (bd_pmenu).
  - O áudio, a sincronia e o julgamento estético são do Mike.

## 4. Como o Mike confere
Abrir `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso` (md5 0f8c3adc…) com a config normal dele (OpenGL 2×):
- Título → Extras: ícones; → Lista O.R.E.: NOVO; ○ em No. 01/02: ícones SIM/NÃO.
- Continuar → No. 05 → ○ até "Me diz uma coisa: você já jogou o anterior…?" → ← □ (SIM): ramo do tipo 104 em PT; △ = Histórico; ○
  segue até os dois "Pegou!".
- Continuar → No. 01 → ○ até "Ou dou uma passada no clube de games?" → ← □: USOU!! sobre a parede clara.

Para comparar, a mesma rota na `Oreimo_D2_teste_ORN149_22NOV_ap.iso`.
