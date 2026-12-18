# P06 — traço fino abaixo do botão "Ir" — DIAGNÓSTICO (06/12/2026, etapa D)

Estado: **CONFIRMADO NO JOGO, mesmo mecanismo do P01; EXISTE NO JP ORIGINAL.** Nenhuma candidata gráfica é necessária para a arte.

## No jogo (PPSSPP isolado, OpenGL, resolução 2×, filtragem Auto, anisotropia 4× = config do Mike; gravação de vídeo)
* PT: `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` (md5 0bd94f1d…), sessão `testes/visuais/etapaD_06dez/s13_d2_22NOV_ap_hw2x_P05_P06_P10`,
  menu START › Sistema (carregado do checkpoint próprio slot 03 → `_GSEN_0011A`).
* JP: `Ore no Imouto (Japan) Disc 2.iso` (original, só leitura), sessão `s14_d2JP_original_hw2x_P05_P06`, mesmo save (slot 04), mesmo menu.
* Resultado (`evidencias_P06_opengl2x_s13/ZOOM_Ir_JP_x_PT_opengl2x_x8.png`): **o JP também tem uma linha horizontal abaixo do "Go"**
  (contínua, cinza-clara); no PT ela aparece **tracejada e um pouco mais escura**. Em software 1× nenhum dos dois tem a linha.
* Igual ao P01: textura `sg_go` de 64×40 (altura não potência de 2); a GPU lê a linha 40 (dados do heap) na filtragem bilinear; JP e
  PT diferem no aspecto do traço porque os mesmos bytes viram cores diferentes em cada paleta.

## Conclusão / opção
Efeito do motor + filtragem do PPSSPP em resolução > 1×, presente no original. A opção técnica do P01 §6 (GIM com altura 64 e linhas
transparentes) valeria também aqui — **não preparada; decisão do Mike** (foge da regra "mesmas dimensões do JP").
Observação: não foi feito o experimento na RAM específico do sg_go (feito só para o sg_start no P01); a conclusão é por analogia + JP×PT.
