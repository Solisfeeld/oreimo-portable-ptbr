# E5 — transparências: classificação das texturas com franja escura e candidatas experimentais (07/12/2026)

Pedido do Mike: item 6 de `AG/PROMPT_MIKE_06DEZ_CONTINUIDADE_POS_AUDITORIA.txt` e item 3 de `AG/PROMPT_MIKE_07DEZ_OTIMIZACAO_E5_E13.txt`.
Base: auditoria da etapa D (`P05_P09_P10_bordas_transparentes/`, 90 linhas ESCURECEU pela heurística de vizinhança).
**Nada aplicado. Nenhuma ISO, manifesto ou A3 alterado. As medidas são SIMULAÇÃO, não captura.** Só P05 e P10 têm evidência no jogo
(etapa D, OpenGL 2×).

## 1. Método (a classificação usa o EXCESSO de franja escura do PT sobre o JP: ≤ 2 px ou ≤ 10 % → original/sem impacto; ≤ 30 px → risco potencial; acima disso → artefato)
- Fontes (só leitura): JP `build/extraido/disco{1,2}_jp/`, EN `build/extraido/disco{1,2}_en/`, PT D2 = RES.DAT/first.dat da ISO
  22NOV_ap (md5 0bd94f1d…), PT D1 = entrega (md5 53eab298…).
- **Simulação bilinear 2×** (resolução interna 2× do PPSSPP em OpenGL = config do Mike). Cada textura é amostrada como a GPU faz (RGBA
  não pré-multiplicado) e comparada com a amostragem pré-multiplicada, que é a referência sem sangramento. ΔL < 0 = franja escura;
  ΔL > 0 = franja clara.
- A simulação usa seis fundos: três claros (branco, bege da parede do quarto onde o P10 foi visto, cinza) e três escuros (preto,
  azul-noite, vermelho da explosão do Record). Uma franja só conta quando |ΔL| > 16. Os fundos escuros garantem que nenhuma
  correção troque a linha escura por uma linha branca indevida (pedido do Mike).
- A simulação é **calibrada pelo P10**: ela dá ΔL −33 no USOU!! pequeno, e o jogo mediu −36 (s16).
- **Classes** (as do pedido do Mike):
  - ARTEFATO_CONFIRMADO_NO_JOGO;
  - ARTEFATO_CONFIRMADO_EM_SIMULACAO: franja escura do PT muito acima da do JP;
  - RISCO_POTENCIAL: pequena;
  - CARACTERISTICA_ORIGINAL: o JP tem franja igual ou maior;
  - SEM_IMPACTO_VISUAL;
  - EXIGE_INVESTIGACAO_ADICIONAL: a melhor candidata ainda fica acima do JP.
- **Candidatas** (todas verificadas: texels visíveis e alfa idênticos ao PT atual; o PNG passa pelo codificador da A3, encode_to_gim P8,
  e decodifica idêntico, sem quantização dos visíveis):
  - **A (paleta):** troca só o RGB das entradas de alfa 0 pela cor do JP (branco na maioria; vermelho no NOVO; verde nos balões
    TKD). É a alteração mínima, a mesma técnica das candidatas da etapa D; as do os_icon e do sg_new se reproduzem byte a byte
    (md5 bc8bbc9a… e 4e5875c8…).
  - **B (sangramento):** cada texel transparente vizinho da arte recebe a cor média, ponderada pelo alfa, dos texels visíveis
    vizinhos, usando as entradas livres da paleta. Elimina a franja escura **sem criar franja clara**. Não existe quando a paleta
    já está cheia (CUT_ORN100/101, et_icon).
  - **Recomendada** = a de menor excesso de franja em relação ao original; em empate, a A.
- Scripts: `AG/scripts/e5_transparencias_07dez.py` (classificação + candidatas + folhas), `e5_varredura_simulada_07dez.py` (todas as
  texturas PT ≠ JP), `e5_lettering_cand3_paleta_07dez.py` (CAND3 do os_icon com a correção).

## 2. Resultado

**Etapa 1: as 23 texturas únicas das 90 linhas ESCURECEU da etapa D.** Elas confirmam o P05 e o P10 e acrescentam bd_pmenu,
CUT_ORN100/101, ORN100/101/118/146, et_icon/et_icon2 (D2) e bd_pmenu, bd_smenu, sg_page e TKD0026B/E (D1). Três delas são
característica original: CUT_PCUT04, bd_tmenu do D1 e ORN101 pequeno.

**Etapa 2: varredura com a mesma métrica sobre TODAS as texturas PT que diferem do JP** (`VARREDURA_SIMULADA_TODAS.tsv`: 573 texturas
únicas, D1 337 e D2 235, mais 1 não medida). O problema é **bem maior do que a heurística da etapa D indicava**. Os PNGs do lote final
"Pegou!" (30/11; 112 de 115 arquivos de `PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_c_30nov/`) têm os transparentes em
**(71,112,76)**, um verde-acinzentado que o critério "luminância < 64" não pegava. Nos cut-ins do JP esses texels são **brancos**
(56/56 no D2, 60/62 no D1). Na ISO de entrega do D1, os 61 cut-ins "Pegou!" têm os mesmos (71,112,76). Ocorrência nova **AG16** em `OCORRENCIAS_06DEZ.tsv`.

**Classificação final (209 texturas únicas; 295 linhas com cópias)** — `CLASSIFICACAO_E5.tsv/.json`, ações em `ACOES_E5.tsv`,
tabelas por grupo em `RESUMO_E5.md`:

| | Disco 2 | Disco 1 |
|---|---|---|
| artefato confirmado no jogo | 2 (os_icon P10; sg_new P05) | 0 (o sg_new do D1 é a mesma textura do P05) |
| artefato confirmado em simulação | 63 | 89 |
| risco potencial | 45 (quase todos balões com 5–25 px residuais) | 6 |
| característica original | 2 | 2 |
| **ação recomendada: CORRIGIR** (a candidata reduz a franja escura ≥ 30 px e não cria franja clara acima do JP/PT) | **57** | **84** |
| ganho pequeno (opcional) | 8 | 5 |
| sem ganho (o resíduo vem da própria arte, por exemplo bordas semitransparentes) | 44 | 6 |
| nenhuma (original) | 2 | 2 |
| protegido | 1 (CUT_ORN149, A27m4: **sem candidata**, só registro) | — |

**D2, CORRIGIR (57):**
- **interface:**
  - os_icon (B; P10, visto no jogo);
  - sg_new main + title (A; P05, visto no jogo);
  - bd_pmenu (B);
  - et_icon, et_icon2 (A).
- **cut-ins "Pegou!" (46):** CUT_ORN100, 101, 104, 106–110, 112–118, 120–122, 124–140, 143–148, 150–154, quase todos com a candidata A
  (branco, como o JP) e o CUT_ORN126 com a B.
  - Todos são do lote APROVADO DEFINITIVO de 30/11, exceto ORN120 e ORN126, que estão fora do 22NOV_ap.
  - A correção não muda nenhum pixel visível; o Mike decide se aplica.
- **Conversa a Dois:** CUT_PCUT03 (B).
- **ícones de Record:**
  - ORN100/101 grandes (A);
  - ORN118 grande e pequeno (A; EN original — a escolha "sem alteração" é do Mike);
  - ORN146 grande (B).
- A lista completa, com números, está em `RESUMO_E5.md` (D2 · grupos).

**Observações:**
- **"+ investigar" no RESUMO:** a melhor candidata ainda deixa mais franja que o JP. Nos balões do D2 a diferença é de 5–25 px e vem
  da arte (transparentes já brancos, como no JP): nenhuma ação. Nos cut-ins, o JP é outra arte ("Get!"), então a comparação é
  aproximada. A referência útil é a redução em relação ao PT atual.
- **Fundos escuros:** nenhuma ação CORRIGIR cria franja clara acima da do JP ou do PT (critério da tabela). A candidata A branca do
  os_icon criaria 811 px contra 576 do JP; por isso a recomendada ali é a B (350).
- **ORN149:** CUT_ORN149 aparece com franja simulada de 260 contra 58 do JP. A arte A27m4 está encerrada e protegida, então não há
  candidata. Fica só como informação para a conferência visual do Mike (o cut-in foi visto em OpenGL 2× por vídeo).
- **os_icon + lettering CAND3:** se o Mike escolher N1, N2 ou N4, as versões corrigidas estão em `lettering_CAND3_com_correcao/` (A e B
  de cada; franja escura 59 → 0; B: clara 431 → 343).

## 3. Arquivos
- `CLASSIFICACAO_E5.tsv` / `.json`: uma linha por textura única, com cópias, origem (JP/EN/PT), formato, entradas de alfa 0,
  política do JP, métricas por fundo, candidatas (md5 do GIM, sha256 do PNG) e verificações.
- `candidatas/D{1,2}__<caminho>__CANDIDATA_{A,B}.{gim,png}`: o PNG é o que entraria por uma linha nova do manifesto (22NOV_aq); o GIM
  é o resultado do codificador da A3.
- `folhas/D{1,2}__<caminho>.png`: JP × PT × candidatas, simulação 2× sobre bege/branco/noite, com zoom ×4 na pior franja escura do PT
  e na pior franja clara.
- `lettering_CAND3_com_correcao/`: as 3 CAND3 do os_icon D2 com A e B (`LISTA.tsv`).
- `VARREDURA_SIMULADA_TODAS.tsv`: a mesma métrica aplicada a todas as texturas PT que diferem do JP (573 únicas).
- `ACOES_E5.tsv`: ação por textura (CORRIGIR / ganho pequeno / sem ganho / nenhuma / protegido).
- `RESUMO_E5.md`: tabelas por disco e grupo, com a aprovação vigente (linha do manifesto 22NOV_ap).

## 4. Pendências antigas (E12): candidatas conferidas com a mesma métrica, pelo codificador da A3
- 14 degraus (`IF/candidatas/d2/degraus_01dez/`): transparentes brancos como o JP; franja igual à do PT atual. Nada a corrigir.
- ORN120 e ORN126, ícone e pequeno: sem franja escura (ORN126 grande: a B reduziria a franja clara de 812 para 64, mas é igual à do
  JP: opcional).
- **CUT_ORN120 e CUT_ORN126** (lote 30/11, pendentes): franja escura de 85 e 1.303 px (JP 7 e 0), vinda dos transparentes (71,112,76).
  Entram no AG16. As candidatas estão em `candidatas/D2__image_cutin__CUT_ORN12{0,6}.gim__CANDIDATA_*`, a partir do PT da ISO; quando
  o PNG definitivo for escolhido, aplicar a mesma correção a ele.

## 5. Integração
**07/12, tarde (autorizado pelo Mike):** o lote D2 (53 texturas) foi integrado numa ISO EXPERIMENTAL e validado no jogo. Ver `../ISO_EXP_D2_07DEZ/LEIA-ME.md`. Candidatas do D1: `../CANDIDATAS_D1_07DEZ/LEIA-ME.md`. O texto abaixo é o plano original.

- As que estão no manifesto (os_icon, bd_pmenu, CUT_ORN100/101, ORN100/101/118/146, et_icon/et_icon2) entram trocando o PNG da linha
  no manifesto seguinte (22NOV_aq), pelo caminho normal da A3. Os PNGs das candidatas já passam pelo codificador da A3 sem perda.
- O sg_new do D2 vem do `construir.py` (`imagens_texto.py`), que o D1 também usa. Para não mexer no D1, a proposta é uma linha nova
  só do D2 no 22NOV_aq ("sg_new.gim / sg_new.gim.gz", como já existe para o sg_page), em vez de alterar `imagens_texto.py`.
- Teste no jogo: a ISO de teste D2 única (`AG/PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md`), conferida em software 1× (nada deve mudar) e em
  OpenGL 2×: NOVO na Lista O.R.E., USOU!! na janela 946 (parede clara), minijogo, Extras, cut-in "Pegou!" e Records SIM/NÃO.
