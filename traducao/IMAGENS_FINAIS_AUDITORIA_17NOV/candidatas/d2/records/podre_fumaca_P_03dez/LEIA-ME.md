# ORN149 PODRE — fumaça acima do P (03/12): candidatas A, B, C

Só o ícone principal. **Nenhuma aprovada, nada formalizado.** Derivados só depois da escolha do Mike.

* Base: `podre_lado_esquerdo_03dez/ORN149_ornament_lado_esquerdo.png` (sha256 60848853…).
* Script: `scripts/podre_fumaca_P_03dez.py`. Folhas: `scripts/folha_podre_fumaca_P_03dez.py`.

## Diagnóstico
Acima do P o compositor da matriz somava duas fumaças:
1. **Fumaça genérica "acima".** Ruído inclinado com os quantis do ROTTEN, ao longo de todo o topo do P (x ≈ 47–75).
   * É ela que forma a faixa horizontal.
   * À esquerda (x 47–55) ela se sobrepõe aos fios originais do EN copiados junto da costura.
2. **Pluma do R do ROTTEN**, por cima dessa fumaça.

No D e no R a fumaça genérica já tinha sido trocada por contorno + pluma limpa (`podre_fumaca_DR_02dez`); no P ela tinha ficado.
A fumaça da personagem (cópia do EN, x < 48) não foi tocada.

## Candidatas
| | O que é | px alterados | sha256 |
|---|---|---|---|
| A | atual, byte a byte | 0 | 60848853… |
| B | contorno + **pluma original do R do ROTTEN** | 133 | 09128248ffdb793c27b7a4d7949c2ba4cc1a938ca5f0c8ac9d4b7c1edd86680a |
| C | contorno + pluma do T, a mesma do D e do R (mais discreta) | 177 | 789a41a3b772eaefe039bcdf7e976cf96e3f6f404906657a66f5f9db9b8a43bb |

* Na B, a pluma vem da camada vermelha do EN separada pela decomposição do ROTTEN, sem o branco das letras e sem o vórtice.
  É colada coluna a coluna no topo do P e limpa como as do D e do R.
* O contorno usa o perfil "resto", o mesmo das laterais.
* **Região autorizada:** só os px em que a composição muda, com y ≤ 9.
  * Excluídos: a cópia do EN, a junção e qualquer px do branco das letras.
  * Fora dela, as candidatas são idênticas à base (conferido px a px).
  * Ficam intactos: branco das letras, personagem, caveira, contorno, vórtice e as demais fumaças.
* 17 px fracos da lateral do bojo (y 10–19) mudariam na composição, mas não foram aplicados: estão fora da região autorizada.

## Medidas (acima do P, y 0–11, x 44–79)
| | A | B | C |
|---|---|---|---|
| massa da fumaça | 51,9 | 33,6 | 28,8 |
| largura (alfa > 0,15) | 27 px | 22 px | 22 px |
| vermelho forte (alfa > 0,6) | 23 px | 20 px | 11 px |
| fumaça × pluma do R isolada no EN: erro médio / correlação | 0,140 / 0,57 | **0,093 / 0,67** | 0,097 / 0,52 |

Referência: a massa da pluma do R isolada no EN é 35,9.

**Avaliação:** a B é a mais fiel ao EN, com o mesmo tufo central nascendo do topo da letra e a mesma massa. A C é mais discreta, mas o
tufo dela tem o formato do T, deslocado para a direita.

## Validação
B e C:
* 128×128, 256 cores, transparente único (255,255,255,0), alfa intacto fora da região.
* Ciclo GIM formato 5 idêntico.
* Sem cor nova na paleta (0 vagas). Erro de quantização: B máx. 2,3; C máx. 4,1.
