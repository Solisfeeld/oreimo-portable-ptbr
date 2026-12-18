# Plano de Testes PPSSPP — 43 Entradas V4 Disco 2

Data: 2026-11-08
ISO: `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso`

---

## 1. Resumo

| Item | Quantidade |
|---|---|
| Entradas a testar | **43** |
| Cenas distintas | **26** |
| Entradas sem validação visual prévia | **43** (todas) |
| RETRADUZIR (prioridade máxima) | 1 |
| AJUSTAR_V4 (prioridade alta) | 13 |
| APROVAR_V4 (prioridade normal) | 29 |

---

## 2. Prioridade 1 — RETRADUZIR (1 entrada)

Erro de parsing corrigido — exige conferência cuidadosa.

| # | Cena | @idx | Falante | O que verificar |
|---|---|---|---|---|
| 24 | _GSEN_0003A | 67 | Sena | "...o que você costuma fazer com meu irmão? As paredes lá de casa são bem finas, sabia?" — parsing correto de お兄ちゃんと+してる |

---

## 3. Prioridade 2 — AJUSTAR_V4 (13 entradas)

Texto modificado em relação à V4 original — maior risco de regressão.

| # | Cena | @idx | Falante | O que verificar |
|---|---|---|---|---|
| 4 | _CKUR_0018A | 65 | narração | "Assim... não está bom?" (sem "já") |
| 6 | _CKUR_0018A | 73 | narração | Ordem: pano → olhos (objeto antes de destino) |
| 7 | _CKUR_0018A | 78 | Kuroneko | "olhos da mente" presente; sujeito de "merece" claro |
| 9 | _CKUR_0018B | 73 | narração | Paralela a #4: "Assim... não está bom?" |
| 13 | _DSAO_0031A | 70 | narração | Travessão simples "—"; "três medidas" |
| 18 | _FAYA_0027A | 81 | narração | "não são costas, é uma pedra..." concordância |
| 20 | _FAYA_0032A | 57 | Ayase | "não voltam mais pra casa hoje" (hoje no final) |
| 22 | _GSEN_0002A | 51 | Sena | "aprendendo" (não "ensinando") |
| 27 | _GSEN_0006A | 93 | narração | "tropecei e rolou aquele evento meio ecchi" — **nota: offset +1 no OBJ, verificar exibição** |
| 28 | _GSEN_0009T | 163 | Sena | "tudo encharcado, kkk" (sujeito é o conteúdo) |
| 38 | _KIFK_0003A | 86 | Kanako | "Nem sentiu o coração disparar..." |
| 39 | _KIFK_0007A | 120 | Kanata | `｛150：Viva os lolicons!!!｝` — texto ampliado, minúscula |
| 43 | _LTAM_0003A | 1 | título | `Viva os lolicons!` — título de cena, minúscula |

---

## 4. Prioridade 3 — APROVAR_V4 (29 entradas)

V4 aceita sem modificação — verificar renderização correta.

| # | Cena | @idx | Falante | Nota especial |
|---|---|---|---|---|
| 1 | _CKUR_0017B | 75 | Kuroneko | Guillemets «» |
| 2 | _CKUR_0017B | 88 | narração | Travessão final "ele—" |
| 3 | _CKUR_0018A | 64 | narração | — |
| 5 | _CKUR_0018A | 70 | narração | — |
| 8 | _CKUR_0018A | 92 | narração | — |
| 10 | _CKUR_0018B | 80 | Kuroneko | — |
| 11 | _CKUR_0018B | 85 | narração | Marcador `＿` (quebra forçada) |
| 12 | _CKUR_0020T | 67 | narração | — |
| 14 | _FAYA_0002A | 121 | Saori | "deveras" (でござる) |
| 15 | _FAYA_0027A | 65 | Ayase | — |
| 16 | _FAYA_0027A | 75 | narração | Reticências |
| 17 | _FAYA_0027A | 77 | narração | — |
| 19 | _FAYA_0027A | 83 | narração | Repetição "eu sou uma pedra" |
| 21 | _GSEN_0001T | 54 | Sena | Negativa retórica |
| 23 | _GSEN_0003A | 55 | Sena | "Presidente" (部長) |
| 25 | _GSEN_0003A | 69 | narração | — |
| 26 | _GSEN_0005T | 65 | narração | "eles" (não "elas") |
| 29 | _GSEN_0013T | 124 | Sena | Passiva |
| 30 | _GSEN_0014G | 1 | título | — |
| 31 | _GSEN_0022A | 28 | narração | "maninho" |
| 32 | _GSEN_0023A | 77 | Sena | "alvoroçadas" |
| 33 | _GSEN_0025A | 156 | Akagi | — |
| 34 | _GSEN_0027E | 13 | narração | Contagem |
| 35 | _GSEN_0027E | 15 | narração | Contagem |
| 36 | _GSEN_0028A | 279 | narração | — |
| 37 | _GSEN_0028A | 280 | narração | "ainda" (まだ) |
| 40 | _LTAM_0000A | 138 | narração | Artigo |
| 41 | _LTAM_0000A | 164 | narração | "irmãzinhas" |
| 42 | _LTAM_0001A | 354 | narração | "ela lança" (não "você") |

---

## 5. Agrupamento por Cena (para execução eficiente)

| Cena | Entradas | Prioridade máxima |
|---|---|---|
| _CKUR_0018A | #3, #4, #5, #6, #7, #8 (6) | AJUSTAR |
| _FAYA_0027A | #15, #16, #17, #18, #19 (5) | AJUSTAR |
| _CKUR_0018B | #9, #10, #11 (3) | AJUSTAR |
| _GSEN_0003A | #23, #24, #25 (3) | RETRADUZIR |
| _CKUR_0017B | #1, #2 (2) | APROVAR |
| _GSEN_0027E | #34, #35 (2) | APROVAR |
| _GSEN_0028A | #36, #37 (2) | APROVAR |
| _LTAM_0000A | #40, #41 (2) | APROVAR |
| (18 cenas com 1 entrada cada) | 18 | variada |

---

## 6. Procedimento de teste

### 6.1 Teste automático (oráculo + capturas)

```bash
ISO=$(realpath build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso)
ferramentas/ppsspp/rodar_ppsspp.sh $ISO ferramentas/ppsspp/cenarios/teste_cena.py \
    testes/visuais/v4_integ --iso "$ISO" --cenas <CENA> --novo-jogo
python3 ferramentas/ppsspp/folha_contato.py testes/visuais/v4_integ/caixas 4
```

### 6.2 ISO de inspeção (cenas sem acesso direto)

```bash
python3 ferramentas/construir.py --disco 2 --base-jp --inspecao <CENA> \
    --dir-saida build/saida_inspecao --saida build/iso_teste/Oreimo_D2_inspecao_<CENA>.iso
ferramentas/ppsspp/rodar_ppsspp.sh <iso> ferramentas/ppsspp/cenarios/teste_cena.py \
    testes/visuais/v4_inspecao --iso <iso> --cenas AKYO_0000A --novo-jogo
```

### 6.3 Verificação visual manual (Mike)

- Áudio e sincronia de voz
- Animações
- Renderização de caracteres especiais (guillemets, travessões, reticências)
- Tag `｛150：...｝` em #39

---

## 7. Pendências Externas (fora das 43)

- **店員 em `_FAYA_0028A`**: gênero do atendente — aguardando áudio JP (Mike)
- **"maninha"→"mana" em `_DSAO_0019A @124`**: aguardando decisão do Mike
