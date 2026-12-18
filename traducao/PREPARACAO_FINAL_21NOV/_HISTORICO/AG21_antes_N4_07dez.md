# AG21 — janela de Record do BKIR_0107A na ISO ENTREGUE do D1 (achado novo, 07/12/2026)

- **Onde:** `BKIR_0107A` (rota Kirino), bloco 217 = janela de Record (tipo 1301) com 2 opções, depois da fala
  「お、おい……ちょっと今のはシャレになってねえぞ」.
- **JP:** as 2 opções vão para o bloco 465 (tipo 601), e a cena continua: 466 = 「それが今の……新しい自分とやらの本音なのか？」.
- **Entrega (`entrega/Oreimo_Disco1_PTBR.iso`, 53eab298…):**
  - a opção 1 vai para 466 (601, correto, porque o PT tem 1 bloco a mais antes);
  - **a opção 2 vai para 465 = tipo 703** (salto para outra cena, índice 94 da scriptname = BKIR_0109E). Usar esse Record na entrega
    pularia o resto da cena.
- **ISO EXP do D1 (1ea0b2ba…):** as 2 opções vão para 466 (601). Está correto.
- **Causa:** mecanismo M7 do construtor antigo, que remapeava só a 1ª opção da janela 1301
  (`traducao/CORRECOES_MECANISMOS_17NOV/RELATORIO.md`). A correção oficial de 17/11 já está na EXP.
- **Alcance:** pelo E11, é a única divergência de salto ou opção nas 300 cenas da entrega. A EXP tem 0.
- **Não confirmado no jogo:** é preciso chegar a essa janela com o Record correspondente. Isso não foi feito, e não se fabricou save.
- **Estado:** ABERTA na entrega. O D1 entregue fica intocado (regra 4). **A decisão é sua:** se e quando o D1 será reconstruído.
- Detalhes: `18_verificador_E11_proxima_construcao/VERIFICADOR_14_17_LEIA-ME.md` (seção C1).
