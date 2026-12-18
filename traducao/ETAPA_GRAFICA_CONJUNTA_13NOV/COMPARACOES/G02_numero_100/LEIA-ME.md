# G02 — "AKAGI SOFREU 100 DE DANO!" (Disco 2, _GSEN_0024A)

**Decisão do Mike (13/11): manter a versão anterior, sem alteração visual** (`｛120：100｝`, como na candidata F14).
Nada foi aplicado à candidata. Os arquivos abaixo são só referência (capturas reais do PPSSPP, ISOs de teste descartáveis):

* `ref_captura_original_00286.9_b0259.png` — captura que motivou a investigação (V4/F10).
* `ref_JP_original_PPSSPP.png` — ISO JP original com a mesma frase: o "１００" a 120 % também desce 2 px (linhas 236–246 × 236–244 dos kana).
* `v0_atual_120_PPSSPP.png` — PT atual (mantido).
* `v1_A_sem_escala_PPSSPP.png` (somente leitura), `v1_B_110_PPSSPP.png`, `v1_C_largura_total_PPSSPP.png`, `v1_D_frase_120_PPSSPP.png` — alternativas NÃO aplicadas.

Causa documentada: texto de diálogo desenhado pelo motor; os algarismos vêm da mesma FONTE.PGF das letras (o "1" com pé
o identifica); o comando de escala amplia a partir do topo, então o trecho ampliado desce abaixo da linha de base — igual no JP.
