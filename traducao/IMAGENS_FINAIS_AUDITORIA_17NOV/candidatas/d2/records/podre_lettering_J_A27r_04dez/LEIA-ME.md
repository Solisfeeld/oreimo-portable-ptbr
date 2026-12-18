# ORN149 PODRE — A27r: refino localizado sobre a A27_peP (04/12) — EXPERIMENTAL, NADA FORMALIZADO

**Estado.**
- Candidata **A27r**, sem aprovação registrada.
- **Base:** a A27_peP (`../podre_lettering_J_A27_peP_04dez/`, 03e90f80…). A posição continua a mesma:
  - lettering 3 px abaixo e 1 px à direita da J;
  - caveira 1 px abaixo e 1 px à esquerda, como no Paint.
- Manifesto vigente: 22NOV_ao com a J. A3, ISOs, builds, outros Records e o D1 estão intocados.
- Pequeno e cut-in são SIMULAÇÕES. PPSSPP: não testado.

| Arquivo | sha256 | md5 |
|---|---|---|
| `A27r/ORN149_ornament_J_A27r.png` | f00effbb419e12d1dc5e3d350be520ca48e106bb878faa5edcf9c85efc427c90 | 88c00c094c3b1d50477372cf9ce37516 |

## Pedido (intervenção mínima)

1. **O** mais limpo e natural, sem mudar ângulo, tamanho, peso, posição nem espaçamento, e limpo no trecho junto da caveira.
2. **Pé do P** arredondado como o terminal do R do ROTTEN: sem bico nem cunha, com transição suave; o resto do P fica igual.
3. **Fundo acima do P** sem falhas e consistente com a J.

Todo o resto fica como está.

## O que foi feito (`scripts/podre_lettering_J_A27r_04dez.py`)

**1. O.**
- O contorno externo foi aproximado da elipse ajustada ao próprio O: 60% elipse, 40% original, por distância com sinal.
- A contraforma foi aproximada da mesma forma, a 40%.
- O nível foi ajustado para manter a área:
  - traço: 169,7 → 169,4 px²;
  - externo: 221,5 → 221,4 px².
- Centro, eixos e ângulo continuam os mesmos:
  - centro (74,80; 30,81) → (74,81; 30,81);
  - eixos 13,42 × 20,80 → 13,41 × 20,75;
  - ângulo 23,5° → 24,0°.
- Saíram:
  - a ponta que escorria sobre a caveira;
  - o calombo no alto, à esquerda;
  - o afundamento à direita.
- Folga O–caveira: **1,62 → 2,12 px**.

**2. Pé do P** (só abaixo da cintura, a 4 px do fundo; acima dela continua a J):
- haste reta;
- alargamento suave e simétrico, como no R: 0,2 px à esquerda e 0,35 px à direita, máximo a 1,4 px do fundo, rampa em cosseno;
- fundo em "U" (superelipse);
- sem degrau, sem canto vivo e sem esporão.

O alargamento é menor que o da A27_peP, porque a 1× aquele criava uma ponta à esquerda. Folga do P à cabeça: 0,80 → **1,33 px**; o P não cobre mais nada da cópia EN (antes cobria 0,02 px²).

**3. Render.**
- Usa o mesmo render da A27, mas só é aceito na área local, num total de 517 px:
  - até 3 px dos pixels cujo desenho mudou no O;
  - até 3 px do pé do P e do retoque antigo dele.
- Fora dela, os pixels são os da A27_peP, byte a byte. Sem isso, o render refaria a paleta e mexeria em 65 px distantes.
- Ajuste de paleta para caber em 256 cores: 5 px.

**4. Fundo acima do P.**
- O fundo que ficou à mostra quando o lettering desceu tinha buracos de alfa e faixas escuras soltas. Ele foi reconstruído sob as letras antigas.
- Essa faixa recebe agora a própria **J transladada (3, 1)**, que tem ali o brilho vermelho colado ao topo do P e as chamas do vórtice.
- A mistura é pré-multiplicada, com peso 1 até 2 px do P, caindo a 0 em 5 px.
- Só vale acima do topo do P, fora da personagem, da cópia EN, da junção protegida e das outras letras.
- 58 px mudados, todos com cores que já existiam na paleta.

Uma 1ª tentativa foi descartada: uma touca de vermelho uniforme com o perfil de alfa da J virava mancha e apagava o vórtice. A imagem intermediária, sem a faixa, está em `A27r/etapa_sem_faixa.png`.

## Conferência

- **Só a área local mudou.** São 199 px diferentes da A27_peP, **0 fora** do O, do pé do P e da faixa acima do P (`Ar_5`, `A27r/px_alterados_vs_A27_peP.png`).
- Caveira idêntica à J transladada. Personagem, cópia EN e junção idênticas à J.
- 0 brancos soltos, 0 furos de 1 px. O pico de luminância em (61, 69) já existia na A27_peP.
- 256 cores; cor transparente (255, 255, 255, 0).
- Ciclo GIM ok no ícone, no pequeno e no cut-in. A área opaca do "Pegou!" no cut-in é idêntica à do CUT da J.
- Reprodutível: um ensaio numa pasta temporária gerou o ícone, a etapa e as simulações byte a byte iguais (`cmp`).

## Folhas (`folhas/`)

| Folha | Conteúdo |
|---|---|
| `Ar_1` | **O antes/depois**: px a 14× (preto e xadrez) e o desenho (máscara 8×; azul = acrescentado, cinza = removido); J transladada como referência |
| `Ar_2` | **pé do P antes/depois**: px a 24× ao lado do pé do R original (EN) e o desenho (máscara 8×) |
| `Ar_3` | **fundo acima do P antes/depois**: 14× preto, xadrez e alfa; EN e J transladada como referência; etapa sem a faixa |
| `Ar_4` | ícone 3×/6×/1× (4 fundos), J, referência do Paint, antes e depois; SIMULAÇÕES de pequeno e cut-in |
| `Ar_5` | mapa do que mudou em relação à A27_peP |

## Reproduzir

```
cd IF/scripts
build/venv/bin/python podre_lettering_J_A27r_04dez.py       # exige esta pasta ausente; OREIMO_SAIDA=<pasta> para ensaio
build/venv/bin/python folha_podre_J_A27r_04dez.py
```

`scripts/` contém cópias dos scripts usados (dependências: anexo27, A27_peP, refino, desce).

## Pendente (cada passo com autorização própria do Mike)

- Aprovação visual desta candidata (ou novos ajustes).
- A escolha final entre ela e a K3.2 aprovada.
- Derivados definitivos, formalização no manifesto e teste no PPSSPP.
