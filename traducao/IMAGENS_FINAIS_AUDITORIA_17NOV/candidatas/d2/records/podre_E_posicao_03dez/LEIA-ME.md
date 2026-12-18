# ORN149 PODRE — E reposicionado pelo retoque do Mike (anexo 20, 03/12) — CANDIDATA, só o ícone principal

Base: `../ORN149_definitivos_03dez/ORN149_ornament.png` (sha256 7bb141d7…), que fica intocada. Nada formalizado.
O pequeno e o cut-in **não** foram refeitos: só depois da aprovação desta matriz.

- Script: `scripts/podre_E_posicao_03dez.py`. Folhas: `scripts/folha_podre_E_posicao_03dez.py`.
- Anexo: `referencias_mike/ORN149_ref_E_posicao_anexo20_03dez.png`, cópia sem alteração.

## Registro e medida
- O anexo é a própria matriz a 3× (NEAREST, recorte de folha com xadrez de 6 px), origem px (38, 7): (u, v) ↔ ((u + 38)/3, (v + 7)/3).
  Fora do E, a mediana da diferença é 0.
- E medido no anexo, só o desenho branco (R mascarado, perda robusta; guias brancas do Paint tratadas como outliers):
  - dx −0,78 px e dy +1,55 px;
  - rotação −0,06° (nula);
  - escala livre 0,989, ou seja, o mesmo tamanho.
- Aplicado: a máscara 8× do E deslocada −6/8 e +12/8, ou seja, **dx −0,75 px e dy +1,50 px, rotação 0**. O desenho, a área (181,6 px²)
  e o eixo (112,8°) ficam idênticos.
- Espaço R–E:
  - menor distância de 1,57 para 1,86 px;
  - folga horizontal mínima de 1,75 para 2,50 px, mediana de 4,38 para 4,25 px.

## Resultado (`ORN149_ornament_E_posicao.png`)
- sha256 9d5f15b5245e30cfa5d6e37c75c9f75b620e21f3f8ae25e9ecd32c163531cd61, md5 0121ea4619eadf8403cb0044d829ec87, 22396 B.
- 128×128, 256 cores, transparente único (255,255,255,0), ciclo GIM formato 5 idêntico.
- 449 px alterados (y 27–65, x 99–127). Fora deles a matriz é copiada byte a byte.
- **Inalterados:** P, O, D, R, personagem e caveira; o brilho vermelho forte com r < 36 (1574 px); o fundo (só 12 px de frestas).
- **Efeitos:**
  - Contorno vermelho e cabinho de fumaça recalculados pelo compositor da matriz, com os mesmos parâmetros.
  - Massa da fumaça: 105,33 → 105,11. Massa do contorno: 732,65 → 728,87.
  - As mudanças a mais de 4 px do E (até 11 px) são o cabinho e a dissipação do contorno do próprio E.
- **Transparentes:** 3211 → 3231. São caudas fracas (alfa 2–57) de contorno e fumaça que acompanharam o E.
- **Regressão:** o compositor com as letras da matriz reproduz a matriz aprovada em pré-multiplicado (máx. 14,3, 0 px > 20). Nenhuma
  limpeza anterior se perde.
- **Arquivos de apoio:** `medidas.json`, `px_alterados_E_posicao.png`, `contorno_fumaca_{base,E_posicao}.png`, `lettering_E_posicao.png`,
  `E_8x_posicao.png`, `letras_8x.npz` e `anexo20_na_grade_128.png`.
- **Folhas:** `ORN149_PODRE_E_posicao_H_03dez.png` (EN × PT atual × retoque × PT novo, em 1/3/6/12/24×) e
  `ORN149_PODRE_E_posicao_I_mapas_03dez.png` (mapas e efeitos).
