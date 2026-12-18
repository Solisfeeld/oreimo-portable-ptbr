# Selos sg_title_disc — NÃO USAR estes arquivos na integração

Decisão definitiva do Mike (22/11/2026): os selos da tela de título ficam **exatamente em inglês**, "Disc 1" e "Disc 2",
com a textura original do jogo (EN = JP, byte a byte). É uma decisão consciente de localização, não uma pendência.

Tudo nesta pasta (V1, V2, V3, V4 — inclusive `*_PT_APROVADA_22nov.png`, aprovada e depois substituída no mesmo dia) é
**histórico**. A integração NÃO deve substituir `image_title/image_title/sg_title_disc.gim.gz` em nenhum dos discos.
Registro: `../REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv` e `PREPARACAO_FINAL_21NOV/DECISOES_MIKE_22NOV.tsv`.

---
## ATUALIZAÇÃO (22/11/2026, decisão posterior do Mike) — a V4 VOLTA A VALER

O Mike decidiu traduzir "Disc" → "Disco" em todos os elementos (selos da tela de título e círculos dos ícones).
A decisão acima (manter o inglês) está **substituída**. Para `sg_title_disc`, a integração deve usar a **V4**:
`D1_sg_title_disc_PT_APROVADA_22nov.png` (md5 1c8a01ba…) e `D2_sg_title_disc_PT_APROVADA_22nov.png` (md5 a328ff4a…).
Continuam histórico (não usar): V1, V2, V3 e o rascunho `D2_*_V4_reduzido_s87_22nov.png`.
