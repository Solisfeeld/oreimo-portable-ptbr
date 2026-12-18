# ORN149 PODRE — A27m: A27_peP + O da A27r + retoque pintado pelo Mike + limpeza local (04/12) — EXPERIMENTAL, NADA FORMALIZADO

**Estado.**
- Candidata **A27m**, sem aprovação registrada.
- Manifesto vigente: 22NOV_ao com a J. A3, ISOs, builds, outros Records e o D1 estão intocados.
- Pequeno e cut-in são SIMULAÇÕES. PPSSPP: não testado.

| Arquivo | sha256 | md5 |
|---|---|---|
| `A27m/ORN149_ornament_J_A27m.png` | cc82f7d1d6d31eb97279015acfb794bae43ae87949ae3afa687cd2a96282abe3 | a3512dbb1899cb7a1ce4c9c93ffc73bd |

## Pedido

- **Base:** A27_peP (`../podre_lettering_J_A27_peP_04dez/`, 03e90f80…). Lettering, tamanho, ângulo, peso, espaçamento, caveira, personagem, mão, vórtice e o pé do P ficam como estão.
- **O:** o da A27r (`../podre_lettering_J_A27r_04dez/`, f00effbb…).
- **Haste do P junto da cabeça:** o efeito branco-claro pintado pelo Mike.
- **Limpeza:** fundo acima e em volta do P, e a cabeça nessa região, limpos e integrados como no EN.

## Referência

`referencias_mike/ORN149_ref_A27peP_branco_P_04dez.png` (sha256 369899468a19…).

**Registro.**
- É uma captura da A27_peP a **6× exatos**, sobre preto. A origem do ícone fica em (−22, −8) px da captura.
- Encontrada por busca de escala (5,3–6,4) e de posição, com erro mínimo no vizinho mais próximo.
- Cada px do ícone = média do miolo 4×4 do bloco 6×6.

**Comparada à A27_peP:** exatamente **19 px** diferem (> 8 níveis); o resto é idêntico.
- **Haste:** coluna x = 54, linhas 29–41, em rosa-claro/branco contínuo. É o "branco claro": a haste fica reta e luminosa, sem a mordida.
- **Topo do P:** (10, 60–61) escurecidos e (11, 63–67) preenchidos, deixando a borda superior reta.

## O que foi feito (`scripts/podre_lettering_J_A27m_04dez.py`), sempre a partir da A27_peP

1. **O da A27r**, byte a byte, na área do O dela (até 3 px dos px cujo desenho mudou; disjunta da área do pé do P): 412 px, dos quais 118 mudaram.
2. **Acima do P** (119 px na área, 81 mudaram):
   - O problema: o retoque de fumaça do anexo 22 (regF22) desceu junto com as letras e ficou desencontrado do vórtice da nova posição. Era a mancha / textura remendada.
   - A correção: ele (peso total) e 1 px em volta (meio peso) passam a ser o composto do compositor sobre o **fundo limpo** (vórtice sem letras), com as letras desta versão. O halo do P e o vórtice ficam contínuos.
3. **Os 19 px pintados pelo Mike**, literais. Cada um foi para a cor mais próxima da paleta; erro máximo de 3 níveis.
4. **Contorno entre a cabeça e o P** (21 px mudaram):
   - O problema: os riscos escuros do vórtice encostavam no P e quebravam o contorno vermelho.
   - A correção: um piso de vermelho por distância ao P (240 / 226 / 178 / 136 a 0,5 / 1 / 2 / 3 px, o contorno das letras na J).
   - Vale só até 2,5 px do P, fora da personagem, e é composto por cima apenas onde estava mais escuro. Resultado: faixa vermelha contínua junto da haste, como no EN.
5. **Borda da cabeça junto da haste:** 3 px da borda da personagem — (30–32, 51) — recebem o brilho vermelho do EN, que ali é mais vermelho.

Não há cor nova: a paleta tem 255 cores, e a transparente é (255, 255, 255, 0).

## Conferência

- **Só as áreas de correção mudaram:** 242 px diferentes da A27_peP, **0 fora** delas (`Am_6` e `A27m/areas_de_correcao.png`).
- **Personagem:** 3 px mudados, só os do item 5. Por isso `personagem_identica_a_J` = falso, de propósito.
- **Caveira:** 0 px mudados; idêntica à J transladada.
- **Cópia EN e junção protegida:** idênticas à J.
- **Pé do P:** o da A27_peP. Folga do P à cabeça: 0,80 px. **O–caveira:** 2,12 px (era 1,62).
- **Defeitos:** 0 brancos soltos, 0 furos de 1 px. O pico de luminância em (61, 69) já existia.
- **Ciclo GIM:** ok no ícone, no pequeno e no cut-in.
- **"Pegou!" no cut-in:** área opaca idêntica à do CUT da J.
- **Reprodutível:** um ensaio em pasta temporária saiu byte a byte igual (`cmp`).

## Folhas (`folhas/`)

| Folha | Conteúdo |
|---|---|
| `Am_1` | **O antes/depois** (14× preto e xadrez; desenho 8×) |
| `Am_2` | **P perto da cabeça antes/depois** (16×), com o EN e a referência pintada |
| `Am_3` | **fundo acima do P antes/depois** (14× preto, xadrez e alfa), com a J transladada |
| `Am_4` | **cabeça da personagem antes/depois** (12×), com o EN |
| `Am_5` | ícone 3×/6×/1× (4 fundos) e SIMULAÇÕES de pequeno e cut-in |
| `Am_6` | mapa do que mudou × A27_peP e as áreas de correção |

## Reproduzir

```
cd IF/scripts
build/venv/bin/python podre_lettering_J_A27m_04dez.py       # exige esta pasta ausente; OREIMO_SAIDA=<pasta> para ensaio
build/venv/bin/python folha_podre_J_A27m_04dez.py
```

`scripts/` contém cópias dos scripts usados.

## Pendente (cada passo com autorização própria do Mike)

- Aprovação visual (ou ajustes).
- Escolha entre esta e a K3.2 aprovada.
- Derivados definitivos, formalização no manifesto e teste no PPSSPP.
