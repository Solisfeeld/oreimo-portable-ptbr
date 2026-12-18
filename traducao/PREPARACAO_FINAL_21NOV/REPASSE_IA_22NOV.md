> **01/12/2026: documento HISTÓRICO.** O repasse vigente é `traducao/PREPARACAO_FINAL_21NOV/REPASSE_IA_01DEZ.md`; o prompt de retomada, `PROMPT_RETOMADA_01DEZ.md` (raiz).

# REPASSE TÉCNICO — Oreimo PT-BR (PSP, 2 discos) — estado em 22/11/2026

Documento para outra IA continuar o trabalho sem perder contexto. Leia junto: `CLAUDE.md` (regras do projeto),
`STATUS.md`, `FORMATOS.md`, `GLOSSARIO.md`. Respostas ao Mike em **português**. Registro cronológico de todas as decisões de
22/11: `traducao/PREPARACAO_FINAL_21NOV/DECISOES_MIKE_22NOV.tsv` (anteriores: `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/DECISOES_IMAGENS.tsv`).

Abreviações: **D1/D2** = Disco 1/2 · **JP/EN/PT** = original japonês, patch inglês (Rinjinbu), tradução brasileira ·
**A3** = ferramenta de sobreposição de imagens a partir do manifesto · **F14** = ISO de teste do D2 da fase 14
(`build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso`) · **ENT** = ISO entregue do D1 (`entrega/Oreimo_Disco1_PTBR.iso`, md5 53eab298…, **intocável**).

---

## 1. Estado do projeto

### 1.1 Disco 1
* Entregue em 01/11 (`entrega/Oreimo_Disco1_PTBR.iso`, md5 53eab298…). **Não é refeita nem sobrescrita.**
* As imagens finais do D1 estão no manifesto e entram numa **ISO nova** só na integração final (não autorizada ainda).
* Manifesto 22NOV_e, D1: **340 linhas, 333 aprovadas**. Pendentes: FONTE.PGF (glifo Á), bd_mstart/mclear/mlost/mcomp (v1
  provisórias), tt_cesa (aviso de créditos), et_bg (FORMALIZADO em 22/11 — ver §2.5; o texto da linha 522 ainda diz CANDIDATA).
* Selo `sg_title_disc` D1: V4 aprovada no manifesto, **reaberta por exceção** (regra da caixa) → candidata V5b aguardando.

### 1.2 Disco 2
* Tradução textual em andamento/pré-integração (ver STATUS.md). Só ISOs de teste; nada público.
* Manifesto 22NOV_e, D2: **221 linhas, 187 aprovadas, 34 pendentes** (lista em §3).
* Selo `sg_title_disc` D2: igual ao D1 (V4 aprovada; V5b candidata).

### 1.3 Conjunto
* **Nada integrado em ISO.** A3 testada só em simulação (32/32 testes). Teste real de gravação/recuperação em ISO
  descartável: **pendente, NÃO autorizado**.

### 1.4 Definitivamente aprovado (não reabrir sem defeito real explícito)
| Recurso | Discos | Arquivo aprovado | md5 |
|---|---|---|---|
| CG201A ("Mudança de Perspectiva"/"História Alternativa") | D1 | `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/_CG201A_D1/CG201A_D1_pt_APROVADA_22nov.png` (0444) | 3579feee… |
| CG301A–CG311A (CGs de rota) | D2 | `candidatas/_pt_CG30x/*APROVAD*` (registro `REGISTRO_APROVACOES_CG30x.tsv`) | ver registro |
| ICON0 raiz (só logotipo + círculo "Disco") | D1/D2 | `candidatas/_ICONES_FINAIS_22nov/D?_raiz_ICON0_FINAL_APROVADO_22nov.png` | 1d886c0e… / 98d3c171… |
| DADOS DE INSTALAÇÃO (INSDIR/ICON0 = first.dat save/ICON1) | D1/D2 | `…/_ICONES_FINAIS_22nov/D?_INSDIR_ICON0_FINAL_APROVADO_22nov.png` | c3cb30be… / 637a4001… |
| DADOS DE SALVAMENTO (first.dat save/ICON0; legenda VB) | D1/D2 | `…/_ICONES_FINAIS_22nov/D?_save_ICON0_FINAL_APROVADO_22nov.png` | 52fc316c… / cffd435c… |
| PIC1 (raiz, INSDIR, first.dat save/PIC1) | D1/D2 | `candidatas/_PIC1_FINAIS_22nov/D?_PIC1_FINAL_APROVADO_22nov.png` | 4ac04759… / 62bab1bc… |
| Selos "Disco 1/2" V4 | D1/D2 | `candidatas/_DISCO/D?_sg_title_disc_PT_APROVADA_22nov.png` | 1c8a01ba… / a328ff4a… — **reaberto** (V5b) |
| Records D2 128 px: ORN102, ORN103, ORN120, ORN149 | D2 | `candidatas/d2/records/ORN*_ornament.png` | ver manifesto |
| + as demais 333 (D1) / 187 (D2) linhas APROVADAS do manifesto 22NOV_e | | | |

Registro de aprovações dos ícones/selos/PIC1: `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv` (0444; MD5 + SHA-256 completos).

### 1.5 Candidatas prontas (aguardam só a avaliação do Mike)
ORN123/124/146/155 (128 + pequeno + cut-in), CG201C, KIFK_0028TD, tt_cesa, fl_info2 (halo), et_bg2 (imagem inteira),
bd_mstart/mclear/mlost/mcomp (D1 e D2), FONTE.PGF (Á), bd_tbg D2 e fl_info D2 (vêm da F14, fora do manifesto), selos V5b.

### 1.6 Só formalização (evidência registrada; falta a confirmação do Mike)
Pequenos ORN102/103/120 (derivação verificada, 0 px), pequeno ORN149 (script sobre a arte aprovada), cut-ins
CUT_ORN102/103/120/149 (script + arredondamento de paleta). et_bg D1: **formalizado** em 22/11 (hash = o aprovado).

### 1.7 Depende de decisão do Mike
bd_thelp01 (escolher versão; D1 e D2), ORN126 (recuo da linha; 3 arquivos), ORN100/ORN101 (candidatas rejeitadas em 04/11:
aprovar ou refazer), BG90A, CUT_PCUT06–10, ORN199, bd_item1 ("1up"), botões START/SELECT (orientação provisória: manter em
inglês, só para eles), vídeos (D1 OIP_OP/OIP_ED; D2 OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA), 9 balões reservados do D2.

### 1.8 Precisa de correção gráfica
* **et_bg D2** (`candidatas/d2/et_bg.gim.gz.png`, versão de 17/11): aplicar o padrão de lettering aprovado em 20/11 (fonte de
  pixel + "_" como o et_bg2). **Não iniciar sem autorização específica do Mike.**

---

## 2. Histórico essencial

### 2.1 Manifestos (`traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/`, todos 0444, nunca sobrescrever)
| Versão | sha256 | Conteúdo |
|---|---|---|
| 22NOV_b | 3666e1b7… | + CG201A D1 aprovada (8 destinos) |
| 22NOV_c | 808b874c… | + ícones finais (ICON0 raiz, INSDIR/ICON0, first.dat save/ICON0 e save/ICON1) + selos V4; PIC1 com nota de aprovação parcial |
| 22NOV_d | 88fc7146… | + PIC1 aprovado nos 3 destinos (+ first.dat:save/PIC1.PNG) |
| **22NOV_e (vigente)** | **6acc336f473c4daa8cc68d3ba0c6801d3cb0f41f321ca2609b6726d94fb6f654** | = d + correção administrativa: texto `aprovacao_visual` da linha 520 (D2 et_bg; era cópia do D1). Nada mais mudou. |

Scripts que geram cada revisão: `scripts/manifesto_icones_22nov_c.py`, `manifesto_pic1_22nov_d.py`, `manifesto_correcao_et_bg_d2_22nov_e.py`.

### 2.2 A3 (`traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/`)
* `sobrepor_manifesto.py`; manifesto padrão **22NOV_e** (`MANIFESTOS`/`PADRAO`); modo padrão = SIMULAÇÃO.
* Destinos: RES.DAT (GIM), first.dat GIM (`first.dat:logo/tt_cesa.gim`), **first.dat PNG inteiro** (`first.dat:save/ICON0.PNG`,
  `save/ICON1.PNG`, `save/PIC1.PNG` — novo em 22/11), raiz da ISO (`ISO:PSP_GAME/…PNG`), FONTE.PGF, HUD (`--hud`).
* Regras de irmãos: INSDIR/ICON0 ↔ save/ICON1 e PIC1 ↔ INSDIR/PIC1 ↔ save/PIC1 têm de receber o MESMO arquivo (JP idênticos).
* **Testes: 32/32** (`testes_a3.py <pasta_tmp>`; ~20 min; rodar com run_in_background).
* Simulações OK: T8 (ícones e selos, D1 ENT e D2 F14), T9 (PIC1 3 destinos, D1 e D2), P3 (todos os aprovados do D1).
* **Sem teste real** de `--aplicar` (gravação de ISO nova em `build/iso_teste/`) nem de `--restaurar`. Exige autorização.
* LEIA-ME.md da ferramenta descreve tudo.

### 2.3 Decisões importantes de 22/11
* Nomenclatura: SAVE DATA → **DADOS DE SALVAMENTO**; INSTALL DATA → **DADOS DE INSTALAÇÃO**.
* **"Disc 1/2" → "Disco 1/2" em todos os elementos** (selos da tela de título + círculos dos ícones + PIC1). A decisão
  intermediária de manter o inglês foi substituída (histórico em `candidatas/_DISCO/LEIA-ME_NAO_USAR.md` e `LEIA-ME_ESTADO_ATUAL.md`).
* Regra do "Disco": caber na caixa da tinta do "Disc" original, mesma linha de base e eixo, menor se preciso, sem borrar.
* Créditos do PIC1: **"Tradução brasileira de fã" / "por Solisfeeld"** — não mudar (coerente com o aviso tt_cesa: "tradução de fã …
  realizada pela equipe Solisfeeld" + site `solisfeeld.github.io/oreimo-portable-ptbr/`).
* VB de SALVAMENTO: M2A em x 100, "ENTO" +2 px, V corrigido em x 86 (aprovada).

### 2.4 Recursos reabertos por exceção
* Selos `sg_title_disc` V4 (aprovados) → V5b candidata (a V4 passava 1–2 px da caixa do "Disc"). A V4 continua no manifesto
  até o Mike decidir; os arquivos V4 estão 0444.

### 2.5 Formalizações registradas em 22/11
* et_bg D1: aprovação visual de 20/11 formalizada (md5 7b1b24a9… igual ao aprovado).
* et_bg2 D2: só a tipografia aprovada (20/11); imagem inteira candidata.
* Derivados ORN102/103/120/149: classificados (derivação verificada / script / paleta) — aguardam confirmação.

### 2.6 Arquivos que NÃO devem ser alterados
* As 4 ISOs originais, `entrega/*.iso`, CSVs da raiz, `extrair_oreimo_gpda.py`, `.zip`, `oreimo-es-main/` (regra 1 do CLAUDE.md).
* Todos os manifestos (`MANIFESTO_IMAGENS_FINAIS_*.tsv`), o registro de aprovações, e todo arquivo `*APROVAD*` (0444).
* CG201A, CG301A–CG311A (e CG312A), ícones finais, PIC1 finais, selos V4 (histórico), legendas VB e DADOS DE INSTALAÇÃO.

---

## 3. Lista operacional (pendências restantes)

Base de caminhos das candidatas: `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/` (abrev. `IF/`); folhas em `IF/folhas/`.

| Recurso | Disco | Caminho (candidata) | Tipo | Estado | Folha | Próxima ação |
|---|---|---|---|---|---|---|
| sg_title_disc V5b | D1, D2 | `IF/candidatas/_DISCO/D?_sg_title_disc_V5b_caixa_22nov.png` | selo título | candidata (reabertura) | `IF/folhas/` (a gerar sob pedido; prévia no relatório) | aprovação → manifesto f |
| ORN123/124/146 (128, pequeno, cut-in) | D2 | `IF/candidatas/d2/records/ORN12x_*.png`, `…/cutins/D2/CUT_ORN12x.png` | Record | candidata (cópia EN; cut-in com Pegou!) | `LOTE1_records_123_124_146_155_22nov.png` | aprovação |
| ORN155 (3) | D2 | idem ORN155 | Record | candidata ("GOLPE ESPECIAL") | idem | aprovação |
| CG201C | D2 | `IF/candidatas/d2/CG201C.gim.png` (RES.DAT image_event/CG201C.gim) | CG | candidata ("Gya—" do Mike) | `LOTE1_CG201C_KIFK_0028TD_22nov.png` | aprovação |
| KIFK_0028TD | D2 | `IF/candidatas/d2/KIFK_0028TD.gim.png` | balão | candidata (contorno laranja) | idem | aprovação |
| tt_cesa | D1, D2 | `IF/candidatas/d?/first_dat__logo__tt_cesa.gim.png` (iguais) | aviso | candidata | `RESTANTES_A_tt_cesa_D1_D2_22nov.png` | aprovação |
| fl_info2 (halo) | D2 | `IF/candidatas/d2/fl_info2.gim.gz.png` | fluxograma | fonte/tamanho aprovados; halo pendente | `RESTANTES_B_fluxograma_D2_halo_22nov.png` | decidir o halo |
| fl_info | D2 | PT da F14 (fora do manifesto) | fluxograma | sem aprovação | idem | aprovação → manifesto |
| bd_tbg | D2 | PT da F14 (fora do manifesto) | minijogo | sem aprovação | `RESTANTES_C_minijogo_22nov.png` | aprovação → manifesto |
| bd_mstart/mclear/mlost/mcomp | D1, D2 | `traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RECURSOS_CORRIGIDOS/imagens/d1_*_v1.png`, `d2_*_v5.png` | minijogo | provisórias | idem | aprovação |
| FONTE.PGF (Á) | D1, D2 | `…/RECURSOS_CORRIGIDOS/fonte/FONTE_A_agudo_v1_desl2.pgf` | fonte | provisória | idem (capturas v83_acentos) | aprovação |
| et_bg2 | D2 | `IF/candidatas/d2/et_bg2.gim.gz.png` | Extras | tipografia aprovada | `FORMALIZACOES_22nov.png` | aprovação final da imagem |
| derivados ORN102/103/120/149 | D2 | `IF/candidatas/d2/records/ORN1xx_main.png`, `cutins/D2/CUT_ORN1xx.png` | Record | formalização | `FORMALIZACOES_22nov.png` | confirmação |
| et_bg | D2 | `IF/candidatas/d2/et_bg.gim.gz.png` | Extras | precisa correção | `PREPARACAO_FINAL_21NOV/folhas/FORMALIZACAO_3_D2_et_bg_17nov.png` | refazer SÓ com autorização |
| bd_thelp01 | D1, D2 | (fora do manifesto) | minijogo | escolha pendente | `AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png` | decisão |
| ORN126 (3) | D2 | `IF/candidatas/d2/records/ORN126_*` | Record | texto aprovado; recuo | (anteriores) | decisão |
| ORN100/ORN101 | D2 | (construtor; imagens_qa) | Record | rejeitadas 04/11 | — | decisão (aprovar/refazer) |
| BG90A, CUT_PCUT06–10, ORN199, bd_item1, START/SELECT, vídeos, 9 balões | D1/D2 | — | vários | sem decisão | listas em `PENDENCIAS_GRAFICAS_22NOV.tsv` | decisão |

Listas-fonte: `traducao/PREPARACAO_FINAL_21NOV/PENDENCIAS_GRAFICAS_22NOV.tsv` (+ `_POR_ARQUIVO`, `PENDENCIAS_EM_BLOCOS_22NOV.tsv`;
versões anteriores em `_HISTORICO/`). **Atenção:** essas listas não foram reescritas a cada aprovação de 22/11 — o estado
atual é o deste documento + `DECISOES_MIKE_22NOV.tsv`.

---

## 4. Restrições permanentes
* **Não apagar arquivos.** Não sobrescrever ISOs. Não gravar em `entrega/`.
* **Não executar builds** nem gravar ISOs sem autorização (o `--aplicar` da A3 só em `build/iso_teste/`, com autorização).
* Não modificar recursos aprovados sem motivo real explicitamente identificado; se reabrir, gerar nova candidata e preservar a aprovada.
* **Não reabrir CG201A; não reabrir CG301A–CG311A (nem CG312A).**
* Não alterar ícones, selos (exceto a reabertura V5b já registrada) ou PIC1 aprovados.
* Não mudar a redação dos créditos ("Tradução brasileira de fã / por Solisfeeld"; aviso tt_cesa).
* Não iniciar o et_bg do D2 sem autorização específica. Não importar traduções textuais sem autorização.
* Não publicar nada (regra 5 do CLAUDE.md); não usar a config pessoal do PPSSPP.
* Não aprovar nada por conta própria: apresentar folhas e parar para a avaliação visual do Mike.
* Manifestos novos: sempre arquivo novo (letra seguinte), 0444, o anterior preservado; atualizar `MANIFESTOS` na A3 e rodar os testes.

---

## 5. Andamento (22/11) — base de contagem
Base = linhas do manifesto 22NOV_e por disco (cada linha = um recurso × destino; a linha "1 e 2" da FONTE.PGF conta nos dois)
+ itens fora do manifesto que ainda dependem de decisão/candidata. Ocorrências internas (cópias por cena no RES.DAT) não contam.

| | D1 | D2 | Total |
|---|---|---|---|
| Itens no escopo | 346 | 251 | 597 |
| Resolvidos (aprovados/formalizados) | 333 | 186 | 519 |
| Candidatos prontos (aguardam avaliação) | 7 | 25 | 32 |
| Só formalização (derivados) | 0 | 8 | 8 |
| Precisa correção | 0 | 1 | 1 |
| Depende de decisão | 6 | 31 | 37 |
| **% feito** | **96,2 %** | **74,1 %** | **86,9 %** |
| **% pronto** (feito + prontos + formalização) | **98,3 %** | **87,3 %** | **93,6 %** |
