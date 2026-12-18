# ORN149 PODRE — A27m3: A27m2 com os 5 px de canal vermelho corrigidos (04/12) — CORREÇÃO TÉCNICA, NADA FORMALIZADO

**Estado.**
- Candidata **A27m3**, sem aprovação registrada; aguarda a aprovação final do Mike.
- **Origem:** a A27m2, aprovada artisticamente pelo Mike em 04/12 (`../podre_lettering_J_A27m2_04dez/`, sha256 cbe8a72b…). Não houve
  alteração artística.
- **Autorização:** opção B do Mike (04/12): corrigir exclusivamente os 5 px de canal apontados na auditoria da consolidação A27m2
  (`../ORN149_definitivos_A27m2_04dez/RELATORIO_TECNICO.md` §2.1).
- Manifesto vigente: 22NOV_ao com a J. A3, ISOs, builds, outros Records e o D1 estão intocados.
- Pequeno e cut-in aqui são SIMULAÇÕES; os derivados estão em `../podre_derivados_A27m3_04dez/`. PPSSPP: não testado.

| Arquivo | sha256 | md5 |
|---|---|---|
| `A27m3/ORN149_ornament_J_A27m3.png` | 84d36b9ca4f5590c2b1ca51006a4f4401eb1bc419bc54bb02f19eeafee91cf90 | 871a5a95e091a44653685500787c518a |

## Correção (`scripts/podre_lettering_J_A27m3_04dez.py`)

Critério: o da K3.2 (`canais_podre_03dez.corrige`, código sem alteração), com a régua do ROTTEN original.

**Régua.** Mínimo de alfa por largura do canal: abaixo de 3 px, 191; de 3 a 4 px, 104.

**Para cada px:**
- **Novo valor:** média ponderada por alfa dos vizinhos 8-conexos de **contorno vermelho puro**. Vizinho conta se R ≥ 200, G e B ≤ 16 e
  α ≥ 128, e se estiver fora das letras e dos outros px defeituosos.
- **Cor final:** a cor já existente na imagem mais próxima desse valor.

**Travas.**
- A lista de entrada é verificada: os 5 px, e só eles, são descontinuidade ou furo.
- O script recusa se a diferença final não for exatamente esses 5 px ou se aparecer cor nova.
- Não há regra global. As outras 60 ocorrências de canal (boca 36, fio largo 20, transição 4) ficam byte a byte.

| px | canal (largura) | classe | mín. ROTTEN | A27m2 (RGBA) | A27m3 (RGBA) | média dos vizinhos | vizinhos usados | J transladada |
|---|---|---|---|---|---|---|---|---|
| (38, 98) | D–R (3,03) | furo | 104 | 239,0,0,11 | 242,4,5,252 | 242,1; 2,0; 2,0; 250,8 | (37,99) (38,97) (38,99) (39,97) | 235,0,0,190 |
| (37, 98) | D–R (2,66) | descontinuidade | 191 | 239,0,0,111 | 244,0,1,255 | 243,0; 2,0; 2,0; 255 | (36,98) (37,99) (38,97) (38,99) | 239,0,0,202 |
| (25, 72) | P–O (2,13) | descontinuidade | 191 | 242,0,0,109 | 239,0,0,228 | 240,3; 0; 0; 227,5 | (24,72) (24,73) (25,73) (26,71) | 239,0,0,202 |
| (28, 69) | P–O (2,36) | descontinuidade | 191 | 239,0,0,111 | 239,1,0,243 | 241,5; 2,5; 2,5; 244,4 | (27,70) (28,68) (28,70) (29,68) (29,69) | 240,0,0,193 |
| (32, 84) | O–D (2,53) | descontinuidade | 191 | 241,1,1,162 | 243,4,4,255 | 242,3; 4,7; 4,7; 255 | (31,85) (33,83) (33,84) | 241,1,1,149 |

- Erro de paleta máximo: 3 níveis.
- Depois da correção, nenhum dos 5 px é mais ocorrência de canal: o alfa ficou acima do limiar.

**Origem dos defeitos.**
- (38,98), (37,98), (25,72) e (28,69) surgiram no render do reposicionamento (A27, anexo 27). Na J transladada eram 190, 202, 202 e 193.
- (32,84) vem da J (149).

## Conferência

- **A27m3 × A27m2:** exatamente 5 px diferentes, os autorizados. 0 fora deles (`A27m3/px_alterados_vs_A27m2.png`).
- **Canais depois:** boca do canal 36, fio largo 20, transição de contorno 4; **0 descontinuidade, 0 furo, 0 quantização**.
- **Defeitos:** 0 brancos soltos, 0 furos de 1 px. O pico (61,69) já existia.
- **Paleta:** 255 cores (nenhuma nova); transparente (255,255,255,0). Caveira = J transladada.
- **Ciclo GIM:** ok no ícone, no pequeno e no cut-in. "Pegou!" opaco = CUT da J.
- **Vãos:** iguais aos da A27m2.
- **Pequeno, brancura nos vãos:** P–O 133,8, O–D 101,1, D–R 136,6, R–E 139,8 (na A27m2: 132,3 / 101,1 / 134,4 / 139,8).
- **Reprodutível:** um ensaio em pasta temporária saiu byte a byte igual (`cmp` nos 5 arquivos).

**Observação apresentada ao Mike, não corrigida porque está fora dos 5 px autorizados.**
- (39,98), α 112, logo abaixo do furo, é "transição de contorno" pela régua: canal de 3,13 px, mínimo 104.
- Na A27m2 ele era a ponta de baixo do risco de 3 px (111/11/112). Com os dois px de cima fechados, ele fica isolado: o único px de
  alfa < 200 cercado de alfa ≥ 200 naquela região.
- Na J transladada ele era 228.
- Os outros dois isolados, (52,108) α 187 e (59,105) α 139, já existiam na A27m2 e vêm da J (196 e 162).

## Reproduzir

```
cd IF/scripts
build/venv/bin/python podre_lettering_J_A27m3_04dez.py       # exige esta pasta ausente; OREIMO_SAIDA=<pasta> para ensaio
```
