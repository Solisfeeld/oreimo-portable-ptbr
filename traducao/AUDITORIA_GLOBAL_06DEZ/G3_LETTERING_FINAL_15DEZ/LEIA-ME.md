# G-3: lettering ESCOLHER / USAR? do os_icon — VERSÃO FINAL APROVADA (15/12/2026)

- **Pedido:** `AG/PROMPT_MIKE_15DEZ_G3_PIXEL_FINAL_APROVACAO.md`.
- **Aprovação do Mike:** "Após essa correção pontual, considero o lettering do USAR? aprovado."
- **Reserva:** as duas texturas estão reservadas para o 22NOV_aq (`AG/DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`: linha 347 do D1 e
  linha 350 do D2).
- **O que não foi feito:** nenhuma ISO foi gerada e o manifesto 22NOV_aq ainda não existe.
- **Conferência no PPSSPP:** na ISO de teste consolidada. No D1, a textura só entra na entrega num novo build do D1.

## Histórico

| Versão | O que é |
|---|---|
| CAND4 | Refinada da N2 (`../G3_LETTERING_CAND4_15DEZ/`) |
| CAND4b | "?" do USAR? 1 px à esquerda (`../G3_LETTERING_CAND4b_15DEZ/`) |
| **FINAL** | CAND4b menos o pixel da placa no canto superior direito do USAR? |

**O pixel removido:** x 31, linha 29 da célula, logo acima do fim do gancho do "?". Era um pixel de placa pura, opaco, na cor da
placa. Foi removido:
- nas células 2 e 3 (as duas variantes de cor);
- nos dois discos: laranja no D1, verde no D2.

## Verificações (medidas; `geracao.log`)

- **Pixels alterados:** exatamente 4 em relação à CAND4b, 2 por disco (1 por célula). Cada um passou a alfa 0, com o RGB do
  sangramento E5 B pela mesma fórmula:
  - D1: (235,156,25);
  - D2: (110,216,30).
- **O que ficou igual à CAND4b, byte a byte:** todo o resto, inclusive o USOU!!, o ESCOLHER, a posição do "?", os meios-tons e os
  vazados naturais.
- **Sombra:** foi preservada, como pedido. O pixel de sombra em x 32, linha 30 continua como estava.
- **Cores e codificação:** 256 (D1) e 255 (D2). O codificador da A3 (P8) decodifica idêntico.

| | md5 | sha256 |
|---|---|---|
| `texturas_finais/d1_os_icon_G3_FINAL_ESCOLHER_USAR_E5B.png` | 52180c77228bbe424b765b9269adbb54 | 3729856f4c4e2807585277df0f853549bd84b5bec93767c733f9cc1a21485d8a |
| `texturas_finais/d2_os_icon_G3_FINAL_ESCOLHER_USAR_circuloJP_E5B.png` | 119f98a740016de27aa91aef90fc0376 | 8ab23429338f55c7d5686d3281cef415ad42610fe36ef76572e3c75e5765954e |

As duas texturas finais estão marcadas como só leitura.

## O que a textura reservada leva além do USAR?

- O **ESCOLHER** da CAND4, que o Mike conferiu e não pediu para ajustar. É a preferência D-L2 de 06/12.
- No D2, os **círculos do JP** que já estavam na N2 e na CAND4 (D-L3).
- O comportamento do C no fundo branco, igual ao JP (D-L4).

## Arquivos

- `texturas_finais/`: as texturas 64×240 nativas e as versões ×10 sem suavização.
- `folhas/D{1,2}_FINAL_*`: JP × EN × v6 vigente × CAND4b × FINAL, em três formatos (1:1, ×10 sem suavização, simulação 2× bilinear
  com alfa não pré-multiplicado), nos fundos branco, preto, cinza e transparente.

## Reprodução

```
build/venv/bin/python traducao/AUDITORIA_GLOBAL_06DEZ/scripts/g3_final_pixel_15dez.py traducao/AUDITORIA_GLOBAL_06DEZ/G3_LETTERING_FINAL_15DEZ
```
