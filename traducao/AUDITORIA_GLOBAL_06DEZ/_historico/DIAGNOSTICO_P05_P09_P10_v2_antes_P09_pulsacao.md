# P05 (halo do NOVO), P09 (par USOU grande/pequeno), P10 (linha escura à direita do USOU) + causa comum de pipeline — DIAGNÓSTICO
06/12/2026, etapa D. Estado: **EM INVESTIGAÇÃO** — causa de pipeline comprovada nos arquivos; efeito no jogo comprovado só por
SIMULAÇÃO (identificada como tal); conferência em OpenGL 2× (config do Mike) **ainda não feita**. Nada formalizado; nada aplicado.

## 1. Causa comum encontrada: RGB dos texels transparentes ("cor de sangramento")
- Num GIM P8 cada texel transparente ainda tem um RGB (o da entrada de paleta com alfa 0). Com filtragem bilinear (sprite escalado,
  posição fracionária, resolução interna > 1×) a GPU interpola RGBA **não pré-multiplicado**: a borda da arte mistura-se com o RGB do
  texel transparente vizinho. O JP usa, em geral, **branco (255,255,255,0)** ou a própria cor da arte (vermelho no NEW).
- Várias texturas PT foram gravadas com **preto (0,0,0,0)** nesses texels → contorno escuro sob filtragem, inexistente (ou mais fraco)
  no JP. Os pixels visíveis (alfa > 0) não mudam; por isso a comparação 1:1 e o software 1× não mostram o problema.
- Auditoria global (só leitura) de todas as texturas PT que diferem do JP, RES.DAT + first.dat dos dois discos:
  `auditoria_bordas_GLOBAL_RES_first.tsv` (script `scripts/auditar_bordas_res.py`): **1.234 texturas diferentes; 90 ESCURECEU**
  (D2: 18 — `bd_pmenu`, `CUT_ORN100`/`CUT_ORN101` (global e cópia do prólogo), `CUT_PCUT04`, `ORN100`, `ORN101`, `ORN118`, `ORN146`
  (ícones), `ORN101`, `ORN118`, `ORN124` (pequenos), `os_icon`, `sg_new` (×2), `et_icon`, `et_icon2`; D1: 72, sendo 60 cópias de
  `CUT_PCUT04`, mais `TKD0026B/E`, `sg_page`, `sg_new`, `bd_tmenu`, `bd_smenu`, `bd_pmenu`). **ORN149 (A27m4) não aparece.**
- Critério ESCURECEU: fração de borda transparente escura (lum < 64) PT − JP > 0,3 **e** mais texels transparentes escuros vizinhos
  de arte com alfa ≥ 128 que no JP. Recursos já aprovados/formalizados aparecem na lista só como registro — **nenhum método é
  aplicado retroativamente**; cada um exige decisão.

## 2. P05 — NOVO × NEW (`image_main/sg_new.gim` e `image_title/image_title/sg_new.gim.gz`, 32×16; PT D2 = PT D1)
- NEW JP: texto vermelho puro (255,0,0) com **antisserrilhado só no alfa** (8 níveis: 17…255), 32 texels com alfa ≥ 200, caixa x 0–17,
  y 5–10 (6 linhas). Texels transparentes vizinhos: 33 vermelhos (255,0,0,0) + 29 pretos.
- NOVO PT: vermelho puro com só 2 níveis de alfa (255 ×48, 110 ×15), x 0–18, y 5–10 (mesma altura, 1 px mais largo, traço mais cheio);
  **81/81 texels transparentes vizinhos pretos**.
- Captura do Mike (`referencias_mike_06dez/03_NOVO.png`): bordas das letras em vermelho-escuro (ex.: a5504b, 9d4e4b) e miolo
  vermelho vivo (d50e14) — padrão de borda escurecida por sangramento preto, que se lê como letra "contornada".
- SIMULAÇÃO bilinear 2× sobre fundo (255,243,243): JP R mín. 192 (escurece parte da borda); PT atual R mín. 192 em **128** px escuros
  (JP: 75); **candidata** (só RGB da paleta alfa 0 → vermelho) R mín. **255** (nenhum escurecimento). Pixels visíveis e alfa idênticos
  ao PT atual (verificado).
- Candidata: `candidata_sg_new_paleta/sg_new_CANDIDATA_paleta_transp_vermelha.gim` (+ .png) — 254 entradas de paleta com alfa 0:
  RGB 0,0,0 → 255,0,0. md5 entrada eb38e98b…, saída 4e5875c8…. A mesma troca serviria às duas cópias (main e title) e ao D1.
- Pendente: captura JP × PT na mesma tela em OpenGL 2× (tela Extras/Records com "NEW"); halo "claro" relatado pelo Mike não foi
  reproduzido na simulação — a hipótese é a leitura do contraste escuro/vivo; confirmar no jogo.

## 3. P09/P10 — USOU!! (`image_main/os_icon.gim`, células 4 = pequeno, 5 = grande)
- No jogo (software 1×, D2 22NOV_ap): ao aplicar o Record, o ícone **alterna entre o quadro pequeno e o grande** (pulso) sobre a
  explosão vermelha; capturas `testes/visuais/etapaD_06dez/s12_…/capturas/r215_usou0*`, `r945_usou*` (fundos noturno e parede bege).
  Sem linha escura em software 1×.
- Pontuação: o original tem **duas exclamações (!!)** em SET!!; o PT tem USOU!! (duas). Sem interrogação.
- Texels: **D2 JP** não tem pixel escuro algum nas células 4/5 (bordas claras: coluna 39 = (216,216,216) alfa ~39). **D2 PT** idem
  (coluna 39 clara, alfa 37); transparentes pretos (10.508 texels) — na borda direita do "!!" o efeito simulado é pequeno porque a
  coluna 39 ainda é clara. **D1 JP e D1 PT** têm uma sombra escura semitransparente (RGB ≈ 17–33, alfa ≈ 40) incluindo **18 px na
  coluna 39** (vertical, à direita do "!!") — no D1 é arte original reproduzida pelo PT (aprovado).
- SIMULAÇÃO bilinear 1,5–1,75× sobre a parede bege (196,158,112), cor logo à direita do "!!": D1 PT 9f573f/a34f3a, D1 JP 9d6044/9f5b40,
  **D2 PT d59079/d88974**, D2 JP ce9d81. Captura do Mike: **9e3622** — compatível com o **os_icon do D1** (sombra escura original), não
  com o do D2. **Hipótese: a captura 07 veio do D1** (ou de outra camada); confirmar de que ISO/tela é a captura e reproduzir em OpenGL
  2× no D2 (mesma janela do Record 10, parede bege, `r945_*`).
- Candidata de pipeline (não é refinamento artístico): `candidata_os_icon_paleta/os_icon_CANDIDATA_paleta_transp_branca.gim` (+ .png) —
  130 entradas alfa 0: 0,0,0 → 255,255,255 (como o JP D2). Visíveis e alfa idênticos (verificado). md5 e76aa3eb… → bc8bbc9a….
- P09 (par grande/pequeno): comparação de família tipográfica ainda por fazer (o par PT veio do D1, onde foi desenhado e aprovado pelo
  Mike pixel a pixel em 25–26/10; `traducao/disco1/sistema/imagens_qa.tsv` linha 28 — "não reabrir sem defeito técnico comprovado").
  No D2 o registro é "PENDENTE DE REVISÃO VISUAL" (`traducao/disco2/sistema/imagens_qa.tsv` linha 11).

## 4. Arquivos
- `auditoria_bordas_GLOBAL_RES_first.tsv`, `auditoria_bordas_RES.tsv`, `auditoria_bordas_first.tsv` (subconjunto UI, critério simples).
- Scripts: `../scripts/auditar_bordas_res.py`, `../scripts/auditar_bordas_transparentes.py`, `../scripts/simular_filtragem.py`
  (SIMULAÇÃO), `../scripts/candidata_paleta_transparente.py`.
- Candidatas: `candidata_sg_new_paleta/`, `candidata_os_icon_paleta/` — **CANDIDATAS, não formalizadas, não aplicadas**.

## Atualização 06/12 — conferência no jogo em OpenGL 2× (gravação de vídeo; JP × PT)
Sessões `testes/visuais/etapaD_06dez/s13_d2_22NOV_ap_hw2x_P05_P06_P10` (PT, ISO 22NOV_ap) e `s14_d2JP_original_hw2x_P05_P06` (JP original,
mesmo save próprio). Config isolada temporariamente em OpenGL 2× (= a do Mike) e **restaurada para software 1×** ao final
(backup `build/ppsspp/ppsspp_ini_sw1x_antes_sessao_s13_opengl_06dez.ini`). Quadros extraídos dos AVIs (compressão do vídeo pode
suavizar 1–2 px). Evidências em `evidencias_jogo_opengl2x_s13/`.
* **P05 (NOVO):** `ZOOM_NEW_JP_x_NOVO_PT_opengl2x_x10.png` — mesma tela (Lista O.R.E., fundo claro). O NEW do JP tem bordas em
  rosa-claro suave; o NOVO do PT tem letras **mais escuras e bordas acinzentadas/escuras**, coerente com a causa provável (texels
  transparentes com RGB preto + só 2 níveis de alfa). Evidência no jogo **compatível com a causa**; a candidata
  `candidata_sg_new_paleta` (transparentes vermelhos) ainda não foi vista no jogo (exige ISO).
* **P10 (USOU!!):** `FOLHA_USAR_USOU_opengl2x_quadros182-197_x6_fundo_preto.png` — USOU!! visto em OpenGL 2×, mas a cena
  (`_GSEN_0011A`, janela 172) tem **fundo preto**: uma linha escura à direita do "!!" não seria visível. Vê-se uma franja cinza em volta do
  contorno vermelho da explosão. **INCONCLUSIVO** para a linha do P10 — precisa de uma janela de Record sobre fundo claro.
* **P09:** os quadros mostram o USOU!! grande na maior parte do tempo (amostragem de 0,5 s; a pulsação pequeno/grande exige quadros
  mais densos). Sem conclusão nova.
