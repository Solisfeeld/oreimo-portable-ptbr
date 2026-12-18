# Scripts criados ou modificados na sessão de 30/11 a 01/12/2026

Abreviações: IF = `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/`, PF = `traducao/PREPARACAO_FINAL_21NOV/`,
EG = `traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/`.

Como rodar: `build/venv/bin/python <script>`, a partir da pasta do script. Todos os geradores de candidata, folha e manifesto recusam
sobrescrever e gravam as saídas como somente leitura (0444).

## 1. Contorno dos balões

| Script | Função |
|---|---|
| `IF/scripts/auditar_contorno_baloes_30nov.py` | Auditoria só de leitura das interrupções do anel colorido. Saída: `IF/auditoria_contorno_baloes_30nov/` |
| `IF/scripts/corrigir_contorno_baloes_30nov.py` | Candidatas corrigidas para D1 e D2, com mapa e `medidas.json`. Saída: `IF/candidatas/contorno_baloes_30nov/` |
| `IF/scripts/folha_contorno_baloes_30nov.py` | Folhas: KIFK antes × depois e os trechos localizados D1/D2 |
| `IF/scripts/manifesto_contorno_baloes_22nov_v.py` | Manifesto 22NOV_v: KIFK + 41 balões D2 já aprovados |

**`ferramentas/tukkomi.py` (modificado):**
- `anel_verde` passou a desenhar o anel por cima da sombra escura dos espinhos.
- `OREIMO_ANEL_LEGADO=1` restaura o comportamento antigo, conferido byte a byte.
- Backup: `IF/candidatas/contorno_baloes_30nov/tukkomi_ANTES_anel_sobre_sombra_30nov.py.txt`.
- **Risco:** um build do D1 sem essa variável aplicaria as 119 correções não autorizadas do D1.

## 2. Manifestos e registros

**`IF/scripts/manifesto_aprovar_recursos.py` (modificado):**
- Uso: `ANTERIOR NOVA SHA_ANT "D|recurso|texto" ...`.
- Troca só o texto de aprovação.
- Recebeu a variável `OREIMO_DATA` (padrão "30/11"). Backup: `PF/_HISTORICO/manifesto_aprovar_recursos_ANTES_22NOV_x.py.txt`.

Manifestos com gerador próprio:

| Script | Manifesto |
|---|---|
| `IF/scripts/manifesto_fl_info_22nov_y.py` | 22NOV_y: linha nova 522, fl_info D2 |
| `IF/scripts/manifesto_bd_tbg_22nov_z.py` | 22NOV_z: linha nova 352, bd_tbg D2 V3 |
| `IF/scripts/manifesto_missao_22nov_aa.py` | 22NOV_aa: as 8 linhas dos letreiros de missão (D1 V3b, D2 V2) |

**`PF/scripts_pacote/registros_aprovacao_recursos_30nov.py` (modificado):**
- Atualiza registro, handoff, STATUS, DECISOES, índice e LEIA-ME da A3.
- Recebeu `OREIMO_DATA` e passou a ler a data da linha "VIGENTE" anterior do handoff.
- Backup: `PF/_HISTORICO/registros_aprovacao_recursos_30nov_ANTES_22NOV_x.py.txt`.
- Uso: `ANT SHA_ANT NOVA SHA_NOVA RES_D1 AG_D1 RES_D2 AG_D2 TESTES "rótulo" "próximo" "folha" "simulação" D|recurso ...`.

## 3. A3

- **`PF/ferramenta_a3/sincronizar_manifesto.py`** (já existia; usado em v, w, x, y, z e aa): acrescenta o manifesto, troca o
  `PADRAO` e tira itens da `PENDENTES_LISTA`. Cada sincronização deixa um backup em `execucoes/sobrepor_manifesto_ANTES_<NOVA>.py.txt`.
- **`PF/ferramenta_a3/testes_a3.py`:** o teste N9 passou a usar o ORN126 como exemplo de pendente.
  - Backup: `execucoes/testes_a3_ANTES_N9_ORN126.py.txt`.
  - Quando o ORN126 for aprovado, o N9 precisa de outro exemplo pendente.

## 4. fl_info / fl_info2 (D2)

- `IF/scripts/fl_info_sem_halo_01dez.py` gera a candidata.
- `IF/scripts/folha_fl_info_sem_halo_01dez.py` gera a folha.
- O fl_info2 já existia (`fl_info2_pt.py`).

## 5. bd_tbg (D2)

| Script | Saída |
|---|---|
| `IF/scripts/bd_tbg_subtitulo_01dez.py` | V1: Jost ajustada ao romaji JP, limpeza |
| `IF/scripts/folha_bd_tbg_subtitulo_01dez.py` | folha V1 |
| `IF/scripts/bd_tbg_subtitulo_cor_01dez.py` | V2: tons equalizados pelo romaji JP |
| `IF/scripts/folha_bd_tbg_subtitulo_cor_01dez.py` | folha V2 |
| `IF/scripts/bd_tbg_subtitulo_v3_01dez.py` | V3 = 75 % V1 + 25 % V2, **aprovada**, com a folha JP×V1×V2×V3 |

## 6. Letreiros de missão (bd_mstart, bd_mclear, bd_mlost, bd_mcomp)

**`IF/scripts/missao_letreiros_01dez.py`** — candidata de 01/12.
- "Missão" do D1 em Archivo, igual ao do D2.
- "!" tirado do inglês.
- Também é a biblioteca de medição e composição usada pelos scripts seguintes.
- Modificado em 01/12: `linhas()` ganhou um tratamento para linhas encostadas.
- Saída: `IF/candidatas/missao_01dez/`.

**`IF/scripts/missao_letreiros_v2_01dez.py`** — v2.
- D2 com as letras do próprio inglês do D2, escala 0,915.
- D1 ainda em Anton, com reposicionamento vertical.
- Brilho com deslocamento calibrado.
- O D2 desta versão foi o **aprovado**.

**`IF/scripts/missao_letreiros_v3_01dez.py`** — v3 do D1, com as letras do próprio inglês do D1 a 1×.

**`IF/scripts/missao_letreiros_v3b_01dez.py`** — v3b do D1, **aprovada**. Limita o alfa do brilho nas 8 linhas de cada borda ao envelope
do JP.

Folhas: `folha_missao_letreiros_01dez.py`, `_v2_`, `_v3_` e `_v3b_`.

Fontes novas em `ferramentas/fontes/`, com licença OFL e linha no LEIA-ME das fontes:
- `jost/Jost[wght].ttf`: subtítulo do bd_tbg;
- `archivo/Archivo[wdth,wght].ttf`: "Missão" do D1.

Referências do Mike (amostras do Figma), guardadas no projeto:
- `IF/referencias_mike/figma_missao_01dez/`: D2, escolhida a amostra A;
- `IF/referencias_mike/figma_missao_d1_01dez/`: D1, escolhida a amostra E.

## 7. Rascunhos preservados (não usar)

- `IF/candidatas/missao_01dez_RASCUNHO_*` e `missao_01dez_v2_RASCUNHO_*`.
- `missao_01dez_v3b_RASCUNHO_falhou_vazio`: o nome diz "vazio", mas a pasta contém 3 PNGs da 1ª tentativa, remapeados pela paleta
  inteira.
- `IF/folhas/*_RASCUNHO_*.png`.
- Logs `PF/ferramenta_a3/execucoes/*_22NOV_x_FALHA_caminho_python.log`: 1ª rodada que não executou.

## 8. Encerramento (01/12)
* `PF/scripts_pacote/montar_zip_pendencias_01dez.py` → `PF/OREIMO_PENDENCIAS_GRAFICAS_01DEZ.zip` (pendências vigentes; índice `PF/INDICE_PENDENCIAS_01DEZ.md`).
* `PF/scripts_pacote/montar_zip_repasse_01dez.py` → `PF/OREIMO_REPASSE_01DEZ.zip` (repasse para chat novo/outra conta).

### 01/12 (22NOV_ab)

**`IF/scripts/manifesto_aprovar_recursos.py` (modificado):** quando `candidata_escolhida` não existe a partir da raiz (caminho relativo à
etapa, como o da fonte em EG), usa `caminho_completo`. Backup: `PF/_HISTORICO/manifesto_aprovar_recursos_ANTES_22NOV_ab.py.txt`.

**`IF/scripts/folha_balao_reservado_01dez.py` (novo):** folha de apresentação de um balão reservado do D2 (JP × EN × PT v1 × PT com contorno
corrigido, 1× e 2×, zoom 8× dos pixels corrigidos). Só lê arquivos existentes. Saída: `IF/folhas/<BALÃO>_JP_EN_PT_01dez.png` (0444).

### 01/12 (22NOV_ac) — anel contínuo dos balões D2

- **`auditar_anel_escurecido_01dez.py` (novo, só leitura):** núcleo do anel escurecido onde o texto sai do balão (α ≥ 240, matiz da borda,
  brilho < 85 % do núcleo do JP). Saída `IF/auditoria_anel_escurecido_01dez/` (rascunhos: `_RASCUNHO_ref_mediana`, `_RASCUNHO_alfa192`).
- **`anel_continuo_baloes_01dez.py` (novo):** recompõe só a zona do texto fora do balão: sombra JP → anel (cor do núcleo JP, α 255, R 1,6) →
  camada de texto EXATA (geometria de `desenhar_linha`; trava: coincidência 100 % com o PT); paleta P8 respeitada. Saídas
  `candidatas/d2/anel_continuo_01dez/` (`<NOME>_v2.png` reservado, `<NOME>_anel_01dez.png` aprovado). Exceção de texto: DSAO_0003TB (14/11).
- **`conferir_anel_continuo_01dez.py` (novo):** escurecidos antes/depois, px sobre texto (0), fora da zona (0), cores, ciclo GIM (0).
- **`folha_anel_continuo_01dez.py`, `folha_acentos_pgf_01dez.py` (novos):** folhas 12×/24× e matriz/leitura dos acentos.
- **`manifesto_anel_continuo_22nov_ac.py` (novo):** 22NOV_ac.
- **`baloes_reservados_d2_29nov.py` (modificado, origem):** importa `ferramentas/tukkomi.py` (anel sobre a sombra) em vez da cópia legada da
  F14; `OREIMO_ANEL_LEGADO=1` reproduz as saídas de 29/11 byte a byte. Backup `PF/_HISTORICO/baloes_reservados_d2_29nov_ANTES_22NOV_ac.py.txt`.
  O `FASE14.../scripts/gerar_baloes.py` é histórico (cópia legada); não usar para gerar balões novos.
- **`testes/teste_anel_continuo.py` (novo):** cadeia atual D2/D1 sem núcleo escurecido; legado acusa; manifesto vigente da A3 com 0 px.

### 01/12 (22NOV_ad) — faixa branca sob o texto dos balões D2

- **`faixa_branca_baloes_01dez.py` (novo):** ajuste do degradê sobre o alfa SEM P8 (saída do tukkomi), só nos pixels brancos da área do texto;
  `aplicar()` reutilizável; trava de lettering; sem P8 do DSAO_0003TB regenerado em `candidatas/d2/faixa_branca_01dez/_sem_p8/` (texto de 14/11).
- **`auditar_faixa_branca_01dez.py` (novo, só leitura):** d16/degrau por balão (D2) e ciclo P8 (D1). Saída `IF/auditoria_faixa_branca_01dez/`
  (rascunho `_RASCUNHO_sem_DSAO`).
- **`conferir_faixa_branca_01dez.py`, `folha_faixa_branca_01dez.py`, `folha_faixa_branca_representativos_01dez.py`, `manifesto_ckur_0016tb_22nov_ad.py` (novos).**
- **`baloes_reservados_d2_final_29nov.py` (modificado, origem):** etapa 5 = `faixa_branca_baloes_01dez.aplicar`; saída `final_01dez/` (ou
  `$OREIMO_SAIDA_FINAL`); `OREIMO_FAIXA_LEGADA=1` reproduz `final/<NOME>_v1.png` byte a byte. Backup `PF/_HISTORICO/baloes_reservados_d2_final_29nov_ANTES_faixa_01dez.py.txt`.
- **`testes/teste_faixa_branca.py` (novo):** legado reproduz 29/11; cadeia corrigida sem faixa; CKUR_0016TB da cadeia = V2 aprovada; informa o manifesto.

### 01/12 — fio/mancha branca no miolo, fora do lettering (candidatas; manifesto 22NOV_af intacto)

- **`fundo_bordas_baloes_01dez.py` (novo):** referência = saída do tukkomi sem P8 (JP no miolo original + fundo reconstruído); desvio local =
  mediana 2D (21 × 41) de α_PT − α_ref, robusta; sementes no miolo interior liso, crescimento por conectividade, só miolo translúcido (α_ref ≤ f0);
  correção α = α_ref + desvio local; limpeza de degraus residuais. `--auditar` → `IF/auditoria_fundo_bordas_01dez/`. Rascunhos (critério
  "vizinhas", "mediana_vertical", "janela9x15", "sem_limpeza") em `PF/_HISTORICO/` e `_RASCUNHO_*`.
- **`conferir_fundo_bordas_01dez.py`, `folha_fundo_bordas_01dez.py`, `folha_fundo_bordas_representativos_01dez.py`, `folha_balao_atual_01dez.py` (6×) (novos/ampliados).**
- **`baloes_reservados_d2_final_29nov.py` (origem):** etapa 6 = `fundo_bordas_baloes_01dez.aplicar`. Backup `..._ANTES_fundo_01dez.py.txt`.
- **`testes/teste_fundo_bordas.py` (novo); `testes/teste_faixa_branca.py` (C considera a etapa 6; backup no histórico).**

- **`manifesto_reservado_linha_nova.py` (novo, 22NOV_ah):** revisão do manifesto com uma linha nova para um balão reservado aprovado (sha256 do
  anterior, proteção 0444, destino copiado da linha do CKUR_0016TC, texto sem palavras de pendência).

- **`retoque_fresta_01dez.py` (novo, GSEN_0001TC v4):** fresta ≤ 2 px entre anéis numa caixa explícita → núcleo d79902/ff (regra do CKUR_0016TC).
- **`folha_juncoes_01dez.py`, `folha_antes_depois_regiao_01dez.py` (novos); `folha_balao_atual_01dez.py` (sufixo opcional de versão; backup no histórico).**

### 01/12 — resíduo verde da conversão verde → laranja (D2)

- **`auditar_residuo_verde_01dez.py` (novo, só leitura):** pixel G − R ≥ 3 e G − B ≥ 12 onde o JP não tem verde → `IF/auditoria_residuo_verde_01dez/`.
- **`residuo_verde_baloes_01dez.py` (novo):** etapa 7 da cadeia final (arte intocada → cor do JP; isolado no branco → branco vizinho; demais → curva laranja).
- **`retoque_pixels_01dez.py` (novo):** pixels explícitos → branco vizinho (GSEN_0005TA v3).
- **`baloes_reservados_d2_final_29nov.py`:** etapa 7 (backup `..._ANTES_residuo_verde_01dez.py.txt`). **`testes/teste_residuo_verde.py` (novo);
  `testes/teste_faixa_branca.py`** (C considera as etapas 6 e 7; backup).
- **`corrigir_residuo_verde_01dez.py`, `conferir_residuo_verde_01dez.py`, `folha_trechos_01dez.py` (novos):** correção do resíduo verde em balões
  existentes (= etapa 7), conferência + varredura de todo o D2, folha de trechos 12×. `residuo_verde_baloes_01dez.aplicar` ganhou `texto` e
  `limpo` (arte do balão ≈ JP → cor do JP; nunca texto JP apagado; paleta: só as cores novas menos usadas são aproximadas). Rascunhos no histórico.

### 01/12 — acabamento completo dos 90 balões D2 (candidatas)

- **`ultimas_d2_01dez.py`:** candidata mais recente de cada balão. **`acabamento_contorno_01dez.py`:** contorno original intacto → RGBA exato do JP
  (paleta: fusão protegida ≤ 3 níveis). **`auditar_acabamento_01dez.py`:** auditoria (ilhas, frestas, anel, verde, degraus, fios, faixa, GIM).
  **`acabamento_ilhas_frestas_01dez.py`:** ilhas → branco vizinho; fios paralelos ≥ 7 px → cor dos anéis vizinhos (rascunhos `_RASCUNHO_nucleo_*`,
  `_RASCUNHO_frestas_curtas`). **`conferir_acabamento_01dez.py`:** conferência final 90/90. **`folha_trechos_12_24_01dez.py`:** folhas 12×/24×.
- **2ª rodada (01/12):** `acabamento_contorno_01dez.reduzir` sem acúmulo de erro (rascunhos `_RASCUNHO_fusao_encadeada`, `_sem_reencaminhar`,
  `_protege_anel`); `acabamento_ilhas_frestas_01dez`: furos, fios só de 1 px (rascunho `_RASCUNHO_paredes_largas`), `aplicar()`; **`acabamento_cadeia_01dez.py`**
  (etapa 8 da cadeia final; backup `..._ANTES_acabamento_01dez.py.txt`); **`testes/teste_acabamento_contorno.py`** (novo); `teste_faixa_branca.py` C com etapa 8.
- **`manifesto_acabamento_22nov_ak.py` (novo):** 22NOV_ak (88 balões → versão final; GSEN_0005TA linha nova; KIFK_0028TD e KIFK_0030TA fora).

### 01/12 (22NOV_al) — degraus pontuais e universo de 91

- **`degraus_pontuais_01dez.py` (novo):** degrau vertical no miolo translúcido que excede o da saída sem P8 em ≥ 12 (fronteira texto/miolo e bordas da
  arte) → degradê de referência + desvio local; na borda da arte, coluna de 3 px = RGBA do JP; paleta existente/redução sem acúmulo (rascunhos
  `_RASCUNHO_proprio_pixel`, `_sem_reserva`, `_reserva_media`, `_257cores`). Incluído na etapa 8 (`acabamento_cadeia_01dez.py`).
- **`conferir_91_01dez.py` (novo):** conferência dos 91 de BALOES_91.tsv (versão mais recente). `ultimas_d2_01dez.py` e `teste_acabamento_contorno.py`
  selecionam pelos 91 nomes. **`manifesto_kifk_22nov_al.py`** (novo).
