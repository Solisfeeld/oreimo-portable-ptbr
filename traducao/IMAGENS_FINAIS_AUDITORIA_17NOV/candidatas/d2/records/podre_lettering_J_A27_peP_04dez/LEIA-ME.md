# ORN149 PODRE — A27 com o pé do P refeito pelo pé do R do EN (04/12) — EXPERIMENTAL, NADA FORMALIZADO

**Estado.**
- Candidata **A27_peP**, sem aprovação registrada.
- **Base:** a A27 (`../podre_lettering_J_anexo27_04dez/`), com o lettering 3 px abaixo e 1 px à direita e a caveira 1 px abaixo e
  1 px à esquerda, como na referência do Paint.
- Manifesto vigente: 22NOV_ao com a J. A3, ISOs e builds intocados.
- Pequeno e cut-in: SIMULAÇÕES. PPSSPP: não testado.

| Arquivo | sha256 | md5 |
|---|---|---|
| `A27_peP/ORN149_ornament_J_A27_peP.png` | 03e90f80208d0370273e5cf471eb25f9a2ed3517a3250fe7c0156f3157f4bf4c | 330ca8ced339184c04159a5da629878f |

## O problema

O terminal da haste do P (J e A27) tinha:
- o lado esquerdo reto;
- o fundo cortado reto;
- à direita, um degrau terminando em canto vivo. Era o retoque protegido do anexo 21, o "pé do P": **a cunha**.

## O pé do R original (EN), medido na máscara 8×

| d (px do fundo) | 0 | 0,5 | 1,0 | 1,5 | 2,0 | 3,0 | 3,5–4 (cintura) |
|---|---|---|---|---|---|---|---|
| largura | 1,00 | 3,00 | 3,62 | 3,88 | 3,50 | 2,88 | 2,62 |

- O alargamento é de 0,5 px para a esquerda e 0,74 px para a direita.
- O fundo é um "U", sem canto vivo.
- O P tem a cintura na mesma altura (3,5–4 px do fundo, 3,75 px de largura), e as duas letras têm praticamente a mesma altura (32,6 e
  34,4 px).

## Método (`scripts/podre_lettering_J_A27_peP_04dez.py`)

**Desenho do pé.**
- Abaixo da cintura (4 px do fundo), as bordas do P passam a ser as do R, linha a linha.
- A transferência usa a razão das cinturas: **×1,43 na horizontal** e 1:1 na vertical, porque a cintura e a altura batem.
  - esq_P(d) = esq_P(4) + 1,43·(esq_R(d) − esq_R(4))
  - dir_P(d) = dir_P(4) + 1,43·(dir_R(d) − dir_R(4))
- O contorno é preenchido em subpixel e suavizado (σ = 1 na grade 8×), como no pé do anexo 21.
- O fundo do P fica na mesma linha.
- Acima da cintura, a máscara é a da J, intocada.

**Render.**
- É o da A27. O retoque protegido do pé antigo deixa de ser protegido.
- Ali, a base recebe o composto da cena, e o pé novo sai do compositor com o mesmo brilho e contorno vermelho das letras.

## Conferência

- **Só o pé mudou:** 26 px diferentes da A27, **0 fora da zona do pé** (`PeP_4`).
- **Folga do P à cabeça:** 0,80 px, praticamente a da J (0,88). Na A27 era 1,19; o alargamento esquerdo do R aproxima um pouco.
  - A borda vermelha continua: há 1 coluna de vermelho livre entre o contorno e o pé.
  - A ponta inferior toca em 0,016 px² da cópia EN (1,6% de um pixel). É desprezível.
- **Caveira, personagem, cópia EN e junção** idênticas à A27 e à J.
- 0 brancos soltos, 0 furos; 256 cores; ciclo GIM ok no ícone, no pequeno e no cut-in.

## Folhas (`folhas/`)

| Folha | Conteúdo |
|---|---|
| `PeP_1` | **pé do R original × pé do P atual × pé do P corrigido**: px a 24× (preto e xadrez) e o desenho (máscara 8×; azul = acrescentado, cinza = a cunha removida) |
| `PeP_2` | contexto 12×: EN × J × A27 × A27_peP |
| `PeP_3` | ícone 3×, 6× e 1×, com a referência; simulações do pequeno e do cut-in |
| `PeP_4` | mapa do que mudou em relação à A27 |

## Reprodução

Com `build/venv/bin/python`, a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/`:
1. `podre_lettering_J_A27_peP_04dez.py` (exige esta pasta ausente);
2. `folha_podre_J_A27_peP_04dez.py`.

O resultado é reproduzível: um ensaio em pasta temporária deu os mesmos bytes.
