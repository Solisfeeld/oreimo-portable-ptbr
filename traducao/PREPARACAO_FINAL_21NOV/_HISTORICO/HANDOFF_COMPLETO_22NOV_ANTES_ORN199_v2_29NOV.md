# HANDOFF COMPLETO — Oreimo PT-BR (PSP, 2 discos) — continuidade da etapa gráfica (22/11/2026)

> Para outra IA continuar SEM depender da conversa anterior. Responda ao Mike **em português**. Leia antes, nesta ordem:
> `CLAUDE.md` (regras permanentes do projeto) → este arquivo → `traducao/PREPARACAO_FINAL_21NOV/DECISOES_MIKE_22NOV.tsv`
> (log cronológico de 22/11, uma linha por decisão/entrega) → `STATUS.md` → `FORMATOS.md` / `GLOSSARIO.md` se mexer em texto.
> O arquivo anterior `REPASSE_IA_22NOV.md` continua válido como resumo; ESTE é o documento completo e mais recente.

Abreviações: **D1/D2** Disco 1/2 · **JP/EN/PT** original japonês / patch inglês (Rinjinbu) / tradução brasileira ·
**IF/** = `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/` · **PF/** = `traducao/PREPARACAO_FINAL_21NOV/` ·
**A3** = ferramenta de sobreposição a partir do manifesto (`PF/ferramenta_a3/`) · **ENT** = `entrega/Oreimo_Disco1_PTBR.iso` (D1 entregue,
md5 53eab298…, INTOCÁVEL) · **F14** = `build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso` (ISO de teste do D2).

---

## ★★★★★★ 29/11, 4ª rodada — WARNING, ORN199, SIM/NÃO, BALÕES, VÍDEOS (LER PRIMEIRO; prevalece sobre tudo abaixo)
Estado completo em 8 grupos: `PF/PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md` (versões anteriores em `_HISTORICO/`).

**Manifesto VIGENTE = 22NOV_h** (`IF/MANIFESTO_IMAGENS_FINAIS_22NOV_h.tsv`)
* sha256 42e4c48afb7c27816c0f2ecb6ca5e4b96c49d15031cac71095e9003da47a435d; protegido contra gravação.
* Gerador: `IF/scripts/manifesto_orn199_warning_22nov_h.py`.
* Mudança: = g + 1 linha (D2 `image_main/ORN199.gim`).
* A3: `PADRAO = "22NOV_h"` (backup `execucoes/sobrepor_manifesto_ANTES_22NOV_h.py.txt`); testes **32/32**.
* Simulação do ORN199 sobre a F14 (`execucoes/simulacao_ORN199_D2_22NOV_h.json/.log`): 1 entrada no RES.DAT, OK. O GIM gerado tem
  sha256 fb32813b… = **o GIM aprovado do D1, byte a byte**.
* Nenhuma ISO gravada.

**Decisões e resultados**
* **WARNING (D2 image_main/ORN199) — RESOLVIDO.** Reuso direto do "CUIDADO!" do D1 ORN99, autorizado pelo Mike.
  * Fonte: a textura decodificada do GIM entregue no D1 (`traducao/disco1/sistema/historico_icones_ptbr/icones_ore/image_main@ORN99.gim/2026-10-25_1857_saida_3d5c6432.png`).
  * Cópia em `IF/candidatas/d2/ORN199_main_CUIDADO_reuso_D1_ORN99.png` (md5 cd262884…, protegida contra gravação).
  * Folha `IF/folhas/ORN199_WARNING_reuso_D1_29nov.png`.
  * Correção de um registro anterior: o PNG `build/imagens/pt_ui/image_main@ORN99.gim.png` é a ENTRADA do construtor (510 cores), não a
    textura entregue (134 cores). A fonte correta do reuso é o GIM entregue.
* **Cartão 「槇島沙織」 (D2 image_ornament/ORN199) — MANTIDO original** (decisão definitiva; o EN não traduziu). Não confundir com o ícone.
* **ORN100/101 — AGUARDAM ENVIO DO MIKE.**
  * SIM/NÃO em maiúsculas do Figma: "NÃO" aprovado visualmente; "SIM" falta só o M (proporção do S final de "YES").
  * Os PNGs **não estão no projeto**. As antigas "Sim/Não" continuam REJEITADAS e não podem ser usadas como substitutas; os arquivos não
    estão prontos para integração.
  * Depois do envio:
    * tamanhos 128 e 64×48;
    * CUT_ORN100/101 recompostos com o "Pegou!" aprovado (fundo verde e estilo preservados);
    * folha de conferência.
* **9 balões**: propostas em `PF/PAINEL_PENDENCIAS_29NOV/BALOES_RESERVADOS_PROPOSTAS_29nov.tsv`.
  * Colunas: JP, EN, PT registrada da fala, proposta, alternativa, contexto, pendência editorial.
  * Aguardam a escolha do Mike (revisão humana mantida). Nada importado ou composto.
  * Depois da escolha: padrão gráfico dos balões aprovados.
* **Vídeos**: nos 5 com texto JP, o EN NÃO traduziu nem legendou (.pmf idênticos byte a byte ao JP; nenhum arquivo de legenda).
  OIP_GEB01/02 (D1) já tratados. Decisão do Mike.
* Mantidos definitivamente (não listar como faltantes): 1up, botões, BG90A, CUT_PCUT06–10, cartão 槇島沙織, círculo "Disc".

**Progresso**: §9, tabela da 4ª rodada. D1 96,2 % feito / 99,1 % pronto; D2 76,5 % / 90,8 %; total 87,9 % / 95,6 %.

## ★★★★★ RECLASSIFICAÇÃO — 29/11, 3ª rodada
Classificação completa em 7 grupos: `PF/PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md` (a 1ª versão está em `_HISTORICO/`).

**Decisões do Mike (29/11)**
* **ORN100/101 APROVADOS** (SIM/NÃO ajustados por ele no Figma; o ponto era o M de "SIM").
  * Histórico: reprovados em 04/11 → ajuste → aprovação.
  * Os PNGs do Figma **não estão no projeto**: pedir ao Mike para integrar.
* **Mantidos por decisão**:
  * bd_item1 "1up";
  * START/SELECT (inglês);
  * BG90A e CUT_PCUT06–10 (o EN não traduziu);
  * círculo "Disc" dos ícones 144×80.
  * Não listar mais como "sem tradução".

**Achados (verificados, sem auditoria nova)**
* **ORN199 = dois recursos.**
  * (1) **WARNING!** (image_main 64×48) é pixel a pixel o ícone JP do D1 ORN99 → reusar o **"CUIDADO!" APROVADO do D1**
    (`build/imagens/pt_ui/image_main@ORN99.gim.png`, md5 9223fc2a…, = raiz oficial do D1 final). Não é tradução nova; falta só
    confirmar e registrar.
  * (2) **Cartão 「槇島沙織」** (image_ornament 128×128): o EN NÃO traduziu (EN = JP) e não há outro cartão desse tipo → decisão do
    Mike (manter × traduzir).
* **CUT_ORN100/101** (aprovados no manifesto em 17/11) contêm o "Sim/Não" antigo, reprovado → **precisam de correção** (recompor com
  o SIM/NÃO aprovado, mesmo método dos CUT_ORN102/103/120/149) quando os PNGs do Figma chegarem. Nada alterado.
* **9 balões reservados**: não estavam encaminhados. Já existe a PT da fala citada (tradução externa); faltam o texto PT do balão
  (`pt_final` vazio em `FASE14_RECURSOS_RESTANTES/BALOES_91.tsv`), a composição e a aprovação. Contam como "tradução nova".

**Progresso** recalculado na §9 com a coluna "mantidos por decisão": D1 96,2 % feito / 99,1 % pronto; D2 77,3 % / 92,0 %;
total 88,3 % / 96,1 %.

**O que realmente falta**
* tradução nova: 9 balões;
* correção: et_bg D2, CUT_ORN100/101;
* decisão: cartão ORN199, ORN126 (recuo), bd_thelp01, vídeos;
* aprovação visual: candidatas do grupo 5 + reuso WARNING;
* formalização: derivados 102/103/120/149 + registro do SIM/NÃO.

## ★★★★ CONTINUIDADE — 29/11, 2ª rodada (et_bg D1, manifesto 22NOV_g)
* **Manifesto VIGENTE = 22NOV_g** (`IF/MANIFESTO_IMAGENS_FINAIS_22NOV_g.tsv`, sha256 ffd6aaacce39482583ebe67ed3c4388d219ea237af16692e0a47b418e90375ae,
  0444; gerador `IF/scripts/manifesto_et_bg_d1_22nov_g.py`). Igual ao f, com uma única mudança, autorizada pelo Mike: o estado
  administrativo da linha do **et_bg D1**, de CANDIDATA para **APROVADO**. A imagem, o caminho e os hashes não mudaram: md5
  7b1b24a9803ac15285cb79ece1033d7e = o arquivo aprovado em 20/11, conferido pelo script antes de gravar.
* **A3**: `PADRAO = "22NOV_g"`; o par `("1", "et_bg.gim.gz")` saiu da `PENDENTES_LISTA` (o et_bg do D2 continua pendente).
  * Backup: `ferramenta_a3/execucoes/sobrepor_manifesto_ANTES_22NOV_g.py.txt`.
  * Testes: **32/32**.
  * Simulação do et_bg D1 sobre a ENT: com o f, `fora_por_estado` = 1; com o g, entra 1 entrada do RES.DAT, resultado OK
    (`execucoes/simulacao_et_bg_D1_22NOV_{f,g}.json/.log`).
  * Nenhuma ISO gravada; ENT md5 53eab298… intacta.
* **Os 7 arquivos da lista de 22/11 estão definitivamente resolvidos quanto à tradução.** Não voltar a tratá-los como traduções faltantes.
  A V5b dos selos é só uma correção opcional de posição.
* **Classificação corrigida das pendências** (pedido do Mike): `PF/PAINEL_PENDENCIAS_29NOV/INDICE_PAINEL_29NOV.md`. Ela prevalece sobre as
  pastas A/B/C do ZIP, que não foi regerado.
  * 1 · Sem tradução (decidir traduzir × manter): bd_item1, START/SELECT, vídeos, BG90A, CUT_PCUT06–10, ORN199, 9 balões.
  * 2 · Defeito real: só o et_bg D2.
  * 3 · Candidatas rejeitadas: ORN100/101.
  * 4 · Problema de recuo: ORN126.
  * 5 · Escolha de versão: bd_thelp01.
  * 6 · Candidatas aguardando aprovação.
  * 7 · Formalização.
  * Painéis (só montagem de imagens existentes): `PAINEL_1_SEM_TRADUCAO_29nov.png` e
    `PAINEL_2_DEFEITO_REJEITADAS_RECUO_ESCOLHA_29nov.png`; script `painel_pendencias_29nov.py`.
* **Divergência encontrada no ZIP**: o item ORN199 só traz o image_main 64×48, que é um ícone "WARNING!" (inglês do próprio JP). O cartão
  「槇島沙織」 é o image_ornament 128×128, mostrado no painel 1 a partir de `build/imagens/disco2/jp/`. Não é pendência nova.
* Percentuais **sem mudança**: o et_bg D1 já contava como resolvido, e a reclassificação não muda os totais (ORN100/101, ORN126 e
  bd_thelp01 já estavam em "decisão"/"candidata").
* **Próximo manifesto = 22NOV_h** (quando o Mike aprovar PIC1 V2, V5b ou outras candidatas). A partir do g; nunca sobrescrever.

## ★★★ RETOMADA — 29/11 (nova conta; contexto recuperado dos registros)
Conferido em 29/11 sem repetir testes: manifesto vigente 22NOV_f (sha256 1d8c4218…), b–f 0444; A3 com `PADRAO = "22NOV_f"`; ISO D1
`entrega/Oreimo_Disco1_PTBR.iso` md5 53eab298… intacta; nenhum arquivo do projeto mudou entre 22/11 20:02 e a retomada. Histórico da
sessão anterior: `2026-11-29-131834-this-session-is-being-continued-from-a-previous-c.txt` (raiz) + transcrito completo da sessão.
* **Lista dos 7 arquivos que precisavam de tradução nova (inventário de 22/11)** — TODOS com versão aprovada no manifesto 22NOV_f:
  1. D1 `image_event/CG201A.gim` (+7 cópias) — APROVADA 22/11 (manifesto b). 2–3. D1/D2 `sg_title_disc.gim.gz` — V4 APROVADA (vigente);
  V5b = candidata de correção opcional (aguarda o Mike). 4. D1 first.dat `save/ICON0.PNG`, 5. D2 `INSDIR/ICON0.PNG`, 6. D2 first.dat
  `save/ICON0.PNG`, 7. D2 first.dat `save/ICON1.PNG` — APROVADOS (legendas PT + círculo "Disc" original; manifesto f).
* **Progresso gráfico recalculado** (§9): D1 95,4 % feito / 98,3 % pronto; D2 72,9 % / 87,3 %; total 85,9 % / 93,6 %.
* **Folhas para o Mike**: PIC1 V2 `IF/folhas/PIC1_Disco_V2_22nov.png`; selos V5b `IF/folhas/SELOS_Disco_V5b_avaliacao_29nov.png` (NOVA,
  29/11, só comparação EN × V4 × V5b a 1×/4×/8×; script `IF/scripts/folha_selos_v5b.py`).
* **Divergências encontradas e corrigidas neste documento**: §1, §4, §5, §6.2, §6.5, §7, §10 ainda diziam "22NOV_e vigente" e "V1UF
  candidata" → atualizados para 22NOV_f / ícones encerrados (backup `_HISTORICO/HANDOFF_COMPLETO_22NOV_ANTES_RETOMADA_29NOV.md`).
* **Divergências que continuam (não corrigidas, exigem decisão/autorização)**: (a) et_bg D1 está FORMALIZADO (conta como resolvido), mas
  a linha do manifesto ainda diz CANDIDATA e a A3 o trata como PENDENTE (lista de 21/11) → numa integração ele ficaria de fora; corrigir
  numa revisão 22NOV_g. **→ RESOLVIDA em 29/11 (manifesto 22NOV_g; ver ★★★★).** (b) O ZIP mantém a V3 rejeitada na pasta C (anotado no índice interno). (c) `PENDENCIAS_GRAFICAS_22NOV*.tsv` e
  `REPASSE_IA_22NOV.md` são de 22/11 antes das últimas decisões — vale este handoff.
* **Próxima sequência recomendada**: (1) PIC1 V2 e selos V5b → decisão do Mike; (2) Lote 1 (ORN123/124/146/155, CG201C, KIFK_0028TD),
  tt_cesa, fl_info2/fl_info, et_bg2; (3) formalizações ORN102/103/120/149 (+ corrigir o texto do et_bg D1); (4) minijogo (bd_tbg, bd_m*,
  fonte Á); (5) decisões §6.4; (6) manifesto 22NOV_g com tudo o que for aprovado + testes A3; (7) com autorização: teste real da A3 em
  ISO descartável; (8) revisão editorial do D2 e integração/QA.

## ★★ DECISÃO DEFINITIVA — 22/11, 5ª rodada (LER PRIMEIRO; prevalece sobre tudo abaixo)
**Ícones pequenos 144×80: MANTER o círculo "Disc 1"/"Disc 2" ORIGINAL em inglês** (Mike aprovou a alternativa EN). Tentativas de traduzir
o círculo pequeno **ENCERRADAS** — não fazer novas variantes. V3 e V1UF REJEITADAS; V1U e V1UH SUBSTITUÍDAS; `_ICONES_FINAIS_22nov`
(círculo "Disco") = histórico (0444, segue no manifesto 22NOV_e, que é histórico também). Cada pasta tem `LEIA-ME_ESTADO_22NOV.md`.

| Ícone aprovado (IF/candidatas/_ICONES_DISC_EN_ORIGINAL/, 0444) | Destino(s) no jogo | md5 | sha256 |
|---|---|---|---|
| D1_raiz_ICON0_Disc_EN_original_22nov.png | ISO PSP_GAME/ICON0.PNG | 2c657a2ecdc46ab611b9c8aa01de08eb | 5b3b158c4fa28b7426248353bba62e4c8dd16e1ff1d67edf4ca16e1f0af358b7 |
| D1_INSDIR_ICON0_Disc_EN_original_22nov.png | ISO PSP_GAME/INSDIR/ICON0.PNG + first.dat save/ICON1.PNG | fe38ab6b7392c7d448113fd716c679ff | a31f57f563b0e452e9b199f78270e968e258058d32726d698eda772ab60cdb2c |
| D1_save_ICON0_Disc_EN_original_22nov.png | first.dat save/ICON0.PNG | 7cff1ae1300cfba8e92383a5cb67af72 | 969268df631df35ada2a70fee76a0470e9b5c18844c9a54101f5147edd6891e6 |
| D2_raiz_ICON0_Disc_EN_original_22nov.png | ISO PSP_GAME/ICON0.PNG | 7f7a65cebd9b2edd022427c21fbc1773 | 35bfb290a47d0d62cf1a7974e9732bb76ffc3c9d07b52b55e4af972e39c7a80e |
| D2_INSDIR_ICON0_Disc_EN_original_22nov.png | ISO PSP_GAME/INSDIR/ICON0.PNG + first.dat save/ICON1.PNG | 284df15b6105560c0eec540d975cd385 | 5af2ccab60b2ee6bda7c002d0f36a83f57b4af9caf5829ef6cd6e79b15209a05 |
| D2_save_ICON0_Disc_EN_original_22nov.png | first.dat save/ICON0.PNG | a08480804340e2382edd8cc25fea79da | 27c70521ae93ff922931bb90d5680bbfe6c159c70ff68de7b1b722e726c02265 |
Círculo = original pixel a pixel; legendas PT "DADOS DE INSTALAÇÃO/SALVAMENTO", números, logotipo, fundo e cores = ícones PT aprovados.
Registro: `IF/candidatas/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv` (6 linhas novas, 0444).

**A3 SINCRONIZADA COM 22NOV_f (22/11, 6ª rodada):** `PF/ferramenta_a3/sobrepor_manifesto.py` → `MANIFESTOS["22NOV_f"]` + `PADRAO = "22NOV_f"`
(backup `ferramenta_a3/execucoes/sobrepor_manifesto_ANTES_22NOV_f.py.txt`; manifestos b–f intactos, 0444). Conferência e × f: só 8 de 562 linhas
diferem (529, 551, 552, 553 no D1; 555, 556, 557, 558 no D2), só nas colunas candidata/caminho/md5/sha256/aprovação/observação; disco,
recurso, original JP e destino iguais; md5+sha256 = arquivos. **testes_a3.py: 32/32 OK** com o padrão 22NOV_f. **Simulação dos ícones**
(`--recursos ICON`, sem --aplicar): D1 sobre `entrega/Oreimo_Disco1_PTBR.iso` e D2 sobre `build/fase14/.../F14_candidata_recursos.iso` →
resultado OK, 0 divergências, 4/4 destinos PRONTO por disco (ISO ICON0, ISO INSDIR/ICON0, first.dat save/ICON1 e save/ICON0), sha256 depois =
arquivos aprovados, releitura do first.dat OK, recuperação do first.dat conferida em memória; relatórios `ferramenta_a3/execucoes/simulacao_icones_D{1,2}_22NOV_f.json/`.
Não exercitado: `--aplicar`/`--restaurar` (gravam ISO de teste — não autorizado). Nenhuma ISO gravada; ISO D1 md5 53eab298… intacta.
O texto abaixo que diz "A3 ainda aponta para 22NOV_e" está SUPERADO.

**MANIFESTO VIGENTE = `IF/MANIFESTO_IMAGENS_FINAIS_22NOV_f.tsv`** (0444, sha256 1d8c4218105756e6020e08392b71d8149d9279b751420c87c9ced2d083d6070a):
= 22NOV_e com SÓ as 8 linhas dos ícones trocadas (D1/D2 × ISO ICON0, ISO INSDIR/ICON0, first.dat save/ICON1, first.dat save/ICON0). Script
`IF/scripts/manifesto_icones_disc_en_22nov_f.py`. Manifestos b–e preservados (0444). **A3:** ainda aponta para 22NOV_e como padrão — próximo
passo: acrescentar "22NOV_f" em `MANIFESTOS` de `PF/ferramenta_a3/sobrepor_manifesto.py`, tornar padrão e rodar `testes_a3.py` (simulação;
esperado 32/32; alguns testes que conferem md5 dos ícones podem precisar apontar para os novos arquivos). Gravação real em ISO: não autorizada.

**Continuam candidatos, independentes (NÃO aprovar/reverter):** PIC1 V2 (`_PIC1_DISCO_V2/`, e424e19d… / f3a873e3…) e selos V5b
(`_DISCO/*_V5b_caixa_22nov.png`, bf33ecde… / 7069c686…). Aprovados vigentes deles = PIC1 v1 e selos V4 (no manifesto f).
**ZIP de pendências:** não regerado; `PENDENCIAS_ATUALIZACAO_22NOV.md` acrescentado ao ZIP e o `INDICE_PENDENCIAS.md` interno anotado:
os itens "círculos Disco dos ícones (V3)" (C/D1/13 e C/D2/19) estão ENCERRADOS (substituídos pelo Disc original aprovado).
Percentuais (§9) não recalculados.

## ★ ESTADO DE EMERGÊNCIA — 22/11, 4ª rodada (limite semanal em 99%) — LER ANTES DE TUDO
IF = `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV`, PF = `traducao/PREPARACAO_FINAL_21NOV`. Nada abaixo foi aprovado nem integrado automaticamente.

### Círculos "Disco" dos 6 ícones pequenos 144×80 (D1/D2 × raiz ICON0, INSDIR ICON0 = save/ICON1, save/ICON0)
| Versão | Estado | Pasta (IF/candidatas/) | md5 D1 raiz / INSDIR / save · D2 raiz / INSDIR / save |
|---|---|---|---|
| V1 (aprovada 22/11, NO MANIFESTO 22NOV_e, 0444 — NÃO TOCAR) | aprovada, mas reaberta | `_ICONES_FINAIS_22nov/*_FINAL_APROVADO_22nov.png` | 1d886c0ee1f0104ae8cc1cc297809d1e / c3cb30be09067c8e2423926a2da755ef / 52fc316c2e09b50d165e8390c4f73a18 · 98d3c171429b967bc0ecd50a2f1df60a / 637a40017b13bc398698dc0c7baddff0 / cffd435cb49779f3289a321dea92a5d5 |
| V3 pixel art manual | **REJEITADA** (piora visual: redesenho agressivo) | `_ICONES_DISCO_V3/` | 2b7b421f… / 3d232906… / a9490aad… · 37de04c5… / 27fc7612… / d9e3ed4b… |
| V1U (matriz única = palavra da V1 do D1, 3×10, x131, linhas 47–49 / raízes 55–57 e 54–56) | **REFERÊNCIA da última tentativa** (não aprovada: o D toca a borda esquerda) | `_ICONES_DISCO_V1U/` | = V1 no D1 · a70886c22d6f510bb827c865a05ac7f1 / add81f23f5d44b1729969ee755fca1fc / 44d17cf2f4c6f10ab911267c686b9e9e |
| V1UF (V1U 1 linha abaixo) | **REJEITADA** (deslocamento vertical indevido; palavra colada no número) | `_ICONES_DISCO_V1UF/` | 00dd6c9f… / f28592b4… / 5f667792… · 1009a1f0… / 194420bf… / fab10404… |
| **V1UH** (V1U − 1 px: canto sup. esq. do D → cor do círculo; mesma posição) | SUBSTITUÍDA (Mike escolheu o EN) | `_ICONES_DISCO_V1UH/*_Disco_V1UH_22nov.png` | e094497aac9ae8887104004e85495866 / 0bce065a81eabc345ada137ed3fbdf90 / 190f086cbc7dc5010cdd4ab10666195e / a81bb37b605306ba12c005db7ee96b15 / 092d23070cedc5994b0a347db733b9a5 / 74735cba8cee3ad4e3b46269717bdfca |
| **EN original** ("Disc 1/2" do original restaurado no círculo; resto = ícone PT aprovado) | **APROVADA (definitiva, 22/11)** | `_ICONES_DISC_EN_ORIGINAL/*_Disc_EN_original_22nov.png` | 2c657a2ecdc46ab611b9c8aa01de08eb / fe38ab6b7392c7d448113fd716c679ff / 7cff1ae1300cfba8e92383a5cb67af72 / 7f7a65cebd9b2edd022427c21fbc1773 / 284df15b6105560c0eec540d975cd385 / a08480804340e2382edd8cc25fea79da |

**4ª rodada — resultado:** V1UH: D → borda esquerda = 1 px livre em todas as linhas do D (D2 raiz/save 2 px); separação do número = 1 linha
(= V1U); "o" → borda direita = igual à V1U (D1 1 px; D2 raiz/save 0 px na linha do meio, pixel de borda quase laranja 0,11; não piorou).
EN: círculo idêntico ao original (56/56/56/62/75/62 px restaurados), fora do círculo idêntico à V1. Folha: `IF/folhas/ICONES_V1U_V1UH_EN_22nov.png`;
scripts `IF/scripts/icones_disco_v1uh_e_en.py`, `folha_icones_v1uh_en.py`; JSON `IF/candidatas/_ICONES_DISCO_V1UH/v1uh_e_en.json`.
Decisão pendente do Mike: V1UH ou EN original (se nenhuma, a V1 aprovada continua no manifesto 22NOV_e). Não fazer novas variantes.

**Pedido correto do Mike (22/11, definitivo):** a folga pedida é **HORIZONTAL**: 1 px entre o "D" e a borda ESQUERDA do círculo, partindo da
V1U, sem subir/descer "Disco", preservando a linha de base e a separação original entre "Disco" e o número; autorizado retoque mínimo no
extremo esquerdo do D ou ajuste de até 1 px na largura, sem aproximar o "o" da borda direita, sem reduzir a palavra inteira; matriz única nos 6.
**Autorização do Mike:** se o retoque não ficar visualmente satisfatório, **manter "Disc 1"/"Disc 2" originais em inglês** nos 6 ícones
pequenos (círculo original JP/EN restaurado pixel a pixel; legendas PT "DADOS DE INSTALAÇÃO"/"DADOS DE SALVAMENTO" e o resto do ícone
PT mantidos) — como candidata alternativa, sem aprovar automaticamente. Vale SÓ para os círculos pequenos (não para PIC1 nem selos).
Medição: o interior do círculo tem 11 px na linha do topo do D e 12 px nas linhas seguintes; a palavra tem 10 px → não há folga dos dois
lados na linha do topo do D sem mexer no D. Contato da V1U: D1 (130,47) cobertura 0,32; D2 INSDIR (130,47) 0,27 e (131,46) 0,26;
D2 raiz/save: D livre, só o "o" toca um pixel quase laranja (141,48) 0,11.

### Outros pendentes de aprovação (independentes)
* PIC1 "Disco" V2: `IF/candidatas/_PIC1_DISCO_V2/D1_PIC1_Disco_V2_22nov.png` (e424e19dcc738c4d358c819cd131b9c7), D2 (f3a873e36d1e620e02cd36f5c6ab7df6).
  Aprovado vigente (0444, manifesto): `_PIC1_FINAIS_22nov/D1_PIC1_FINAL_APROVADO_22nov.png` 4ac0475926068ce9421cd4147ad1da49, D2 62bab1bc8615ae1d8382368060986c68.
  Créditos "Tradução brasileira de fã / por Solisfeeld" IMUTÁVEIS.
* Selos V5b: `IF/candidatas/_DISCO/D1_sg_title_disc_V5b_caixa_22nov.png` (bf33ecde195d8031b2d96f4065f949eb), D2 (7069c686f929d56d714ab1ab366f4d61).
  Aprovados vigentes V4 (0444, manifesto): D1 1c8a01ba289c5b049f5980c2dada63aa, D2 a328ff4ac3f3451db6669da2abd41fa5.

### Âncoras que NÃO podem mudar
* Manifesto vigente **22NOV_e**: `IF/MANIFESTO_IMAGENS_FINAIS_22NOV_e.tsv` sha256 6acc336f473c4daa8cc68d3ba0c6801d3cb0f41f321ca2609b6726d94fb6f654 (0444).
  Ao aprovar ícones/PIC1/selos novos → gerar 22NOV_f (novo arquivo; nunca editar o e).
* ISO D1 entregue `entrega/Oreimo_Disco1_PTBR.iso` (md5 53eab298…) intocável; nenhuma ISO do D2 final; nenhum build nesta etapa.
* A3 (`PF/ferramenta_a3/`): 32/32 testes (`testes_a3.py`), só simulação; teste real de gravação/recuperação em ISO: NÃO autorizado.
* ZIP `PF/OREIMO_PENDENCIAS_GRAFICAS_22NOV.zip` (14,9 MB, 178 arq.): mantido; **contém a V3 rejeitada** na pasta C (itens 13 D1 / 19 D2) —
  ignorar; não contém V1U/V1UF/V1UH/EN.
* Registro de decisões: `PF/DECISOES_MIKE_22NOV.tsv` (uma linha por etapa).

### Pendências gerais (detalhes nas §5–§11)
* Gráfico: §6 (candidatas prontas: Lote 1 ORN123/124/146/155, CG201C, KIFK_0028TD, tt_cesa, fl_info2 halo, bd_tbg, bd_m*, fonte Á,
  et_bg2; formalizações ORN102/103/120/149; decisões manter/traduzir; et_bg D2 só com autorização). Percentuais: §9 (inalterados).
* Texto D2: 16.378 unidades `rev1`, 0 `ok`; 2.567 sem PT (importação NÃO autorizada) — §11.
* Integração do D2 (construir.py com manifesto aprovado + A3) e QA visual no PPSSPP: pendentes, só após as aprovações.

### Próximas ações recomendadas para outra IA (em ordem)
1. Mostrar ao Mike a folha da 4ª rodada (V1U × V1UH × EN original) e registrar a escolha; NÃO criar novas variantes dos círculos.
2. Mike decide PIC1 V2 e selos V5b.
3. Com as escolhas: gerar manifesto 22NOV_f (script novo em `IF/scripts/`, a partir do 22NOV_e) + rodar `testes_a3.py` (esperado 32/32) em simulação.
4. Seguir a lista §7 (Lote 1, formalizações, minijogo, decisões manter/traduzir).
5. Revisão do texto do D2 (rev1 → ok) e, com autorização, integração + QA.

## 0. ATUALIZAÇÃO — 3ª rodada de 22/11 (ler primeiro)
* **Círculos "Disco" dos ícones 144×80 — CORREÇÃO PENDENTE.** A **V3 (pixel art manual) foi REJEITADA pelo Mike** (22/11):
  redesenho agressivo demais. Pedido: voltar à **V1 aprovada**, só retoques mínimos, **uma única matriz** nos 6 ícones.
  A V1U (V1 unificada) melhorou, mas o D ainda tocava a borda → **substituída pela V1UF** (mesma matriz, 1 linha abaixo, x131 nos 6:
  1 px livre de lado/cima entre a tinta e a borda; custo: a palavra fica colada no topo do número) em `IF/candidatas/_ICONES_DISCO_V1UF/`
  (§5). Aguarda avaliação; V1U = histórico; os aprovados (`_ICONES_FINAIS_22nov`) seguem intactos e no manifesto.
* PIC1 V2 e selos V5b continuam aguardando a decisão do Mike (§5). Manifesto vigente continua **22NOV_e**.
* **ZIP de pendências**: `PF/OREIMO_PENDENCIAS_GRAFICAS_22NOV.zip` (§10).
* Estado do projeto completo (tradução/revisão/integração/testes): §11. Andamento gráfico recalculado: §9.

## 1. Onde o projeto está

### 1.1 Disco 1
* Entregue em 01/11 (ENT). Nunca sobrescrever. As imagens finais novas entram numa ISO NOVA só na integração (não autorizada).
* Manifesto vigente `IF/MANIFESTO_IMAGENS_FINAIS_22NOV_f.tsv` (desde 22/11; e = histórico), D1: 340 linhas, 333 com estado APROVADO.
* Reabertos por exceção em 22/11 (ver §5): selo `sg_title_disc` (V5b) e PIC1 (palavra "Disco" do círculo, V2). Ícones 144×80: ENCERRADOS (círculo "Disc" original aprovado).
* Pendentes no manifesto: FONTE.PGF (glifo Á), bd_mstart/mclear/mlost/mcomp (v1 provisórias), tt_cesa (aviso), et_bg
  (já FORMALIZADO em 22/11, o texto da linha 522 ainda diz CANDIDATA — atualizar só numa revisão autorizada).

### 1.2 Disco 2
* Só ISOs de teste (regra 4 do CLAUDE.md). Nada público.
* Manifesto 22NOV_f, D2: 221 linhas, 187 APROVADAS, 34 pendentes (todas listadas em §6).
* Reabertos: `sg_title_disc` (V5b) e PIC1 (V2).

### 1.3 Conjunto
* **Nada integrado em ISO.** A3 só em simulação (32/32 testes). Teste real de gravação/recuperação em ISO descartável:
  pendente, NÃO autorizado.

---

## 2. Decisões já tomadas (vigentes)
* Nomenclatura dos ícones do sistema: **DADOS DE SALVAMENTO** (セーブデータ) e **DADOS DE INSTALAÇÃO** (インストールデータ).
* **"Disc 1/2" → "Disco 1/2" em todos os elementos**: selos da tela de título (`sg_title_disc`), círculos dos ícones (ICON0
  raiz, INSDIR/ICON0 = save/ICON1, save/ICON0) e do PIC1. A decisão intermediária "manter o inglês" foi SUBSTITUÍDA
  (histórico: `IF/candidatas/_DISCO/LEIA-ME_NAO_USAR.md`; estado: `LEIA-ME_ESTADO_ATUAL.md`).
* **Regra do "Disco"**: caber na caixa da tinta do "Disc" original, mesma linha de base e mesmo eixo, menor se preciso, sem borrar;
  corrigir só onde houver defeito visual real; reabrir aprovado = nova candidata, aprovado preservado.
* Créditos do PIC1: **"Tradução brasileira de fã" / "por Solisfeeld"** — NÃO mudar (coerente com o aviso tt_cesa: "tradução de fã
  … realizada pela equipe Solisfeeld" + `solisfeeld.github.io/oreimo-portable-ptbr/`). Não propor outra redação sem erro concreto.
* Legenda DADOS DE SALVAMENTO = **VB**: M2A (M da referência do Mike) em x 100, "ENTO" +2 px, V corrigido em x 86.
* DADOS DE INSTALAÇÃO D2 = legenda aprovada do D1 na cor do D2 (150,37,46). Cores: D1 (4,111,59), D2 (150,37,46).
* START/SELECT: orientação provisória = manter em inglês (nomes dos botões físicos); NÃO estender a outros recursos.
* et_bg D2: seguir o padrão aprovado em 20/11 (fonte de pixel + "_" como o et_bg2), preservando o fundo e sem aproveitar o
  lettering do EN — **só com autorização específica**.

---

## 3. Aprovações registradas (definitivas)
Registro: `IF/candidatas/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv` (0444; MD5+SHA-256) e `IF/candidatas/_pt_CG30x/REGISTRO_APROVACOES_CG30x.tsv`.

| Recurso | Disco | Arquivo aprovado (0444) | md5 |
|---|---|---|---|
| CG201A | D1 | `IF/candidatas/_CG201A_D1/CG201A_D1_pt_APROVADA_22nov.png` | 3579feeece26ea3f919014c94ad7a6f8 |
| CG301A–CG311A | D2 | `IF/candidatas/_pt_CG30x/*APROVAD*` | ver registro CG30x |
| ICON0 raiz | D1 / D2 | `IF/candidatas/_ICONES_FINAIS_22nov/D?_raiz_ICON0_FINAL_APROVADO_22nov.png` | 1d886c0e… / 98d3c171… |
| INSDIR/ICON0 = save/ICON1 | D1 / D2 | `…/_ICONES_FINAIS_22nov/D?_INSDIR_ICON0_FINAL_APROVADO_22nov.png` | c3cb30be… / 637a4001… |
| save/ICON0 (VB) | D1 / D2 | `…/_ICONES_FINAIS_22nov/D?_save_ICON0_FINAL_APROVADO_22nov.png` | 52fc316c… / cffd435c… |
| VB (legenda, estágio sem círculo) | D1 / D2 | `IF/candidatas/_ICONES_SISTEMA/D?_save_ICON0_DADOS_DE_SALVAMENTO_ESCOLHIDA_VB_22nov.png` | 7cff1ae1… / a0848080… |
| PIC1 v1 (3 destinos) — **reaberto (V2)** | D1 / D2 | `IF/candidatas/_PIC1_FINAIS_22nov/D?_PIC1_FINAL_APROVADO_22nov.png` | 4ac04759… / 62bab1bc… |
| Selo "Disco" V4 — **reaberto (V5b)** | D1 / D2 | `IF/candidatas/_DISCO/D?_sg_title_disc_PT_APROVADA_22nov.png` | 1c8a01ba… / a328ff4a… |
| Records 128 px ORN102/103/120/149 | D2 | `IF/candidatas/d2/records/ORN*_ornament.png` | manifesto |
| et_bg (formalizado 22/11) | D1 | `IF/candidatas/d1/et_bg.gim.gz.png` | 7b1b24a9803ac15285cb79ece1033d7e |
| + todas as demais linhas APROVADO do manifesto 22NOV_e | | | |

---

## 4. Manifestos, A3 e testes

### 4.1 Manifestos (`IF/`, todos 0444; regra: revisão nova = arquivo novo com a letra seguinte; nunca sobrescrever)
| Versão | sha256 | Mudança |
|---|---|---|
| 22NOV_b | 3666e1b7… | + CG201A D1 |
| 22NOV_c | 808b874cdfa2e1bc1e1aefa00b69e29ddf02515b7ad96fa8ab99845c5084e6d6 | + ícones finais (ICON0 raiz, INSDIR/ICON0, first.dat save/ICON0 e save/ICON1) + selos V4 |
| 22NOV_d | 88fc71462bd9d3a6c086295e42b524d9133c068ec7d0318d91cb61e95b55f186 | + PIC1 v1 aprovado nos 3 destinos (+ first.dat:save/PIC1.PNG) |
| 22NOV_e | 6acc336f473c4daa8cc68d3ba0c6801d3cb0f41f321ca2609b6726d94fb6f654 | = d + correção só do texto `aprovacao_visual` da linha 520 (D2 et_bg) |
| 22NOV_f | 1d8c4218105756e6020e08392b71d8149d9279b751420c87c9ced2d083d6070a | = e + 8 linhas dos ícones 144×80 com o círculo "Disc" original (aprovado 22/11) |
| 22NOV_g (29/11) | ffd6aaacce39482583ebe67ed3c4388d219ea237af16692e0a47b418e90375ae | = f + estado do et_bg D1 corrigido para APROVADO (imagem/hashes iguais) |
| **22NOV_h (VIGENTE, 29/11)** | **42e4c48afb7c27816c0f2ecb6ca5e4b96c49d15031cac71095e9003da47a435d** | = g + D2 image_main/ORN199 ("CUIDADO!" reusado do D1 ORN99) |

Geradores: `IF/scripts/manifesto_icones_22nov_c.py`, `manifesto_pic1_22nov_d.py`, `manifesto_correcao_et_bg_d2_22nov_e.py`,
`manifesto_icones_disc_en_22nov_f.py`, `manifesto_et_bg_d1_22nov_g.py`.
**Quando o Mike aprovar V5b e/ou PIC1 V2**, criar 22NOV_h (a partir do g): trocar `candidata_escolhida`/`caminho_completo`/md5/sha256
das linhas `sg_title_disc.gim.gz` (D1, D2) e das 3 linhas do PIC1 de cada disco; registrar em `MANIFESTOS` da A3 e rodar os testes.

### 4.2 A3 (`PF/ferramenta_a3/sobrepor_manifesto.py`, LEIA-ME.md)
* Modo padrão SIMULAÇÃO; manifesto padrão `22NOV_g` (desde 29/11; antes 22NOV_f); `--manifesto` escolhe outro.
* Destinos: RES.DAT (PNG→GIM no formato JP, todas as cópias por cena), first.dat GIM, **first.dat PNG inteiro** (save/ICON0,
  save/ICON1, save/PIC1; 22/11), raiz da ISO (`ISO:PSP_GAME/…PNG`), FONTE.PGF, HUD (`--hud`).
* Conferências: hashes do candidato, dimensões = JP, destino (PNG JP mais próximo; irmãos byte a byte recebem o mesmo arquivo:
  INSDIR/ICON0 ↔ save/ICON1; PIC1 ↔ INSDIR/PIC1 ↔ save/PIC1), duplicados, irmão fora do filtro, releitura, recuperação byte a byte.
* **Testes: 32/32** (`build/venv/bin/python PF/ferramenta_a3/testes_a3.py <pasta_tmp>`, ~20 min → run_in_background).
* Simulações OK: T8 (ícones+selos D1/ENT e D2/F14), T9 (PIC1 3 destinos D1/D2), P3 (todos os aprovados do D1).
* **Não testado**: `--aplicar` (gravar ISO nova em `build/iso_teste/`) e `--restaurar`. Exigem autorização do Mike.

---

## 5. Reaberturas por exceção (22/11) — candidatas aguardando
| Recurso | Motivo (defeito real medido) | Candidata | md5 |
|---|---|---|---|
| Selo `sg_title_disc` D1/D2 | V4 passava da caixa do "Disc" (x 14–45 × 15–44/15–43) | `IF/candidatas/_DISCO/D?_sg_title_disc_V5b_caixa_22nov.png` (escala 0,805, x 16–43, vão do "i" aberto à mão) | bf33ecde… / 7069c686… |
| PIC1 D1/D2 (palavra do círculo) | v1 com 4 linhas úteis, s/c/o em blocos, "i" sem pingo | `IF/candidatas/_PIC1_DISCO_V2/D?_PIC1_Disco_V2_22nov.png` (manual nativo, altura do original, mesma base e eixo) | e424e19d… / f3a873e3… |
| Círculos dos 6 ícones 144×80 | — | **ENCERRADO 22/11: círculo "Disc" original aprovado** (`_ICONES_DISC_EN_ORIGINAL/`, manifesto 22NOV_f). Texto abaixo sobre V1UF/V1U/V3 = histórico. | — |
**V1UF** (REJEITADA 22/11 — histórico): mesma matriz da V1U, posição 1 linha abaixo (palavra logo acima do número), x131 nos 6. Na linha da V1U nenhuma coluna
dava folga (x131: D toca à esquerda; x132: "o" toca à direita). Resultado: nenhum pixel de borda ao lado/acima/abaixo da tinta nos 6;
D → borda = 1 px livre (D2 raiz/save: 2 px); só pelo canto (diagonal) o D ainda encosta num pixel de borda no D1 (cobertura 0,32) e no
D2 INSDIR (0,27). Custo: some a linha que separava palavra e número (a última linha da palavra fica colada no topo do número; linhas do
número intactas). Folha `IF/folhas/ICONES_Disco_V1UF_folga_22nov.png`; scripts `icones_disco_v1u_folga.py`, `folha_icones_disco_v1uf.py`; JSON `v1uf.json`.
V1U (substituída, histórico): Folhas: `IF/folhas/PIC1_Disco_V2_22nov.png`, `IF/folhas/ICONES_Disco_V1U_22nov.png` (V1 × V3 rejeitada × V1U; 1×, 12×, 24×; as 6 matrizes
extraídas + sobreposição: diferença máxima 0,0033 = arredondamento de 8 bits do laranja); V5b: prévia no relatório.
V1U: matriz = D1_INSDIR linhas 47–49, x131–140; linha = centro do círculo arredondado (D2 INSDIR: fica 1 linha acima para manter 1 linha
de separação do "2", como no D1); coluna = menor contato com o contorno entre as posições a < 1 px do centro → x131 nos 6 (D2 raiz/save:
centro da palavra +0,44 px; em x130 o canto do D encostaria no contorno claro). Limite físico: a matriz cabe inteira no interior dos 6, mas
nenhum ícone tem 1 px de folga em toda a volta (nem a V1). Script `IF/scripts/icones_disco_v1_unificado.py` (+ `folha_icones_disco_v1u.py`); JSON `v1u.json`.
**V3 REJEITADA** (`IF/candidatas/_ICONES_DISCO_V3/`, folha `ICONES_Disco_V3_manual_22nov.png`) = histórico; não integrar.
Os aprovados reabertos seguem 0444 e no manifesto. Ao aprovar V1UF/V2/V5b → manifesto 22NOV_f (trocar as linhas correspondentes).

---

## 6. Pendências restantes — lista operacional (classificadas; não misturar grupos)

### 6.1 Precisa de correção gráfica
| Recurso | Disco | Caminho | Problema | Folha | Ação |
|---|---|---|---|---|---|
| et_bg (versão 17/11) | D2 | `IF/candidatas/d2/et_bg.gim.gz.png` | fora do padrão de lettering aprovado em 20/11 | `PF/folhas/FORMALIZACAO_3_D2_et_bg_17nov.png` | refazer SÓ com autorização |

### 6.2 Candidata pronta — só aguarda aprovação
| Recurso | Disco | Caminho | Folha |
|---|---|---|---|
| Selos V5b | D1, D2 | §5 | `IF/folhas/SELOS_Disco_V5b_avaliacao_29nov.png` (folha formal, 29/11) |
| PIC1 "Disco" V2 | D1, D2 | §5 | `PIC1_Disco_V2_22nov.png` |
| ORN123, ORN124, ORN146 (128 + pequeno = cópia EN; cut-in com "Pegou!") | D2 | `IF/candidatas/d2/records/ORN1xx_ornament|main.png`, `…/cutins/D2/CUT_ORN1xx.png` | `IF/folhas/LOTE1_records_123_124_146_155_22nov.png` |
| ORN155 ("GOLPE ESPECIAL"; 3 arquivos) | D2 | idem | idem |
| CG201C ("Gya—" do Mike) | D2 | `IF/candidatas/d2/CG201C.gim.png` | `IF/folhas/LOTE1_CG201C_KIFK_0028TD_22nov.png` |
| KIFK_0028TD (contorno laranja) | D2 | `IF/candidatas/d2/KIFK_0028TD.gim.png` | idem |
| tt_cesa (aviso de créditos) | D1, D2 | `IF/candidatas/d?/first_dat__logo__tt_cesa.gim.png` (iguais, md5 44b95400…) | `IF/folhas/RESTANTES_A_tt_cesa_D1_D2_22nov.png` |
| fl_info2 (decidir só o halo) e fl_info | D2 | `IF/candidatas/d2/fl_info2.gim.gz.png`; fl_info = PT da F14 (fora do manifesto) | `IF/folhas/RESTANTES_B_fluxograma_D2_halo_22nov.png` |
| bd_tbg | D2 | PT da F14 (fora do manifesto) | `IF/folhas/RESTANTES_C_minijogo_22nov.png` |
| bd_mstart/mclear/mlost/mcomp | D1, D2 | `traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RECURSOS_CORRIGIDOS/imagens/d1_*_v1.png`, `d2_*_v5.png` | idem |
| FONTE.PGF (glifo Á) | D1, D2 | `…/RECURSOS_CORRIGIDOS/fonte/FONTE_A_agudo_v1_desl2.pgf` | idem (capturas `testes/visuais/v83_acentos/caixas`) |
| et_bg2 (imagem inteira; tipografia já aprovada) | D2 | `IF/candidatas/d2/et_bg2.gim.gz.png` | `IF/folhas/FORMALIZACOES_22nov.png` |

### 6.3 Só formalização (evidência pronta; falta a confirmação do Mike)
| Recurso | Classificação |
|---|---|
| Pequenos ORN102/103/120 (64×48) | derivação tecnicamente verificada (rederivação do 128 aprovado = 0 px) |
| Pequeno ORN149 | composição por script sobre a arte aprovada do Mike |
| CUT_ORN102/103/120/149 | composição por script (128 aprovado + "Pegou!" aprovado) com arredondamento de paleta (Δ médio 2,0–2,6) |
Folha: `IF/folhas/FORMALIZACOES_22nov.png`.

### 6.4 Depende só de decisão do Mike — **SUPERADA pela 3ª rodada de 29/11 (★★★★★)**
Na 3ª rodada: ORN100/101 → aprovados; bd_item1, START/SELECT, BG90A e CUT_PCUT → mantidos; ORN199 dividido; balões → tradução
nova. O texto abaixo (2ª rodada) fica como histórico.
* **Candidatas rejeitadas** (não são "sem tradução"): ORN100/ORN101 — rejeitadas em 04/11; aprovar como estão ou refazer.
* **Problema de recuo**: ORN126 (3 arquivos; texto aprovado em 18/11) — folha `IF/folhas/ORN126_recuo.png`.
* **Escolha de versão**: bd_thelp01 (D1, D2) — folha `traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png`.
* **Sem tradução (traduzir × manter)**:
  * BG90A, CUT_PCUT06–10, ORN199 (cartão = image_ornament 128×128);
  * bd_item1 ("1up"), START/SELECT (sg_psp_button / first.dat sg_button);
  * vídeos (D1 OIP_OP, OIP_ED; D2 OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA);
  * 9 balões reservados do D2.
Listas-fonte: `PF/PENDENCIAS_GRAFICAS_22NOV.tsv` (+ `_POR_ARQUIVO`, `PENDENCIAS_EM_BLOCOS_22NOV.tsv`; versões anteriores em `PF/_HISTORICO/`)
— atenção: essas listas não foram reescritas a cada aprovação de 22/11; vale o estado deste handoff + DECISOES_MIKE_22NOV.tsv.

### 6.5 Já resolvido (não reabrir)
CG201A; CG301A–CG311A (e CG312A); ícones de salvamento/instalação (VB, instalação D1/D2, ICON0 raiz); círculos "Disco" dos
ícones 144×80 (círculo "Disc 1/2" ORIGINAL aprovado 22/11, `_ICONES_DISC_EN_ORIGINAL/` — tradução do círculo ENCERRADA); Records 128 de
102/103/120/149; et_bg D1 (APROVADO; estado corrigido no 22NOV_g, 29/11); manifestos 22NOV_e, f e g; A3 sincronizada com o g (32/32);
os 7 arquivos da lista de 22/11 (tradução resolvida — não tratar como faltantes).

### 6.6 Casos "parecia aceitável, mas tinha defeito real" (encontrados em 22/11)
* Selos V4: aprovados, mas passavam 1–2 px da caixa do "Disc" → V5b.
* PIC1 v1: aprovado, mas o "Disco" estava achatado (4 linhas) e o "i" sem pingo → V2.
* Círculos dos ícones 144×80 (v1): aprovados, mas com matrizes diferentes entre D1 e D2 (no D2 raiz/save o "o" encosta na borda) →
  V3 pixel art manual (REJEITADA: redesenho demais) → V1U (matriz da V1 do D1 nos 6; o D ainda tocava a borda) → V1UF (1 linha abaixo, folga de 1 px).
* Linha 520 do manifesto (et_bg D2): texto de aprovação copiado do D1 → corrigido no 22NOV_e.
* (Para vigiar ao aprovar: o halo do fl_info2 e os letreiros provisórios do minijogo; nenhum defeito medido ainda.)

---

## 7. Próximos passos recomendados (na ordem)
1. Mike avalia: PIC1 V2 e selos V5b (os ícones 144×80 estão ENCERRADOS) → se aprovar, manifesto 22NOV_h (a partir do g) + testes A3 (32/32 esperados).
2. Lote 1 (ORN123/124/146/155, CG201C, KIFK_0028TD), tt_cesa, fl_info2 (halo), et_bg2 → aprovar/recusar.
3. Formalizações §6.3 → confirmar.
4. Minijogo (bd_tbg, bd_m*, Á) → aprovar ou pedir ajuste; acrescentar bd_tbg e fl_info ao manifesto se aprovados.
5. Decisões §6.4.
6. et_bg D2 → só com autorização específica.
7. Teste real da A3 numa ISO descartável (`--aplicar --saida build/iso_teste/<novo>_TESTE.iso` + `--restaurar`) → só com autorização.
8. Integração final (ISO nova; nunca sobrescrever ENT) → só com autorização.

---

## 8. Restrições permanentes
* Não apagar arquivos. Não sobrescrever ISOs (originais, ENT, testes existentes). Não gravar em `entrega/`.
* Não executar builds nem gravar ISO sem autorização do Mike.
* Não modificar recursos aprovados sem defeito real explicitamente identificado; se reabrir, nova candidata e aprovado preservado (0444).
* **Não reabrir CG201A. Não reabrir CG301A–CG311A (nem CG312A).**
* Não alterar ícones, selos ou PIC1 aprovados exceto as reaberturas já registradas (§5).
* Não mudar a redação dos créditos (PIC1 e tt_cesa). Não importar traduções textuais sem autorização.
* Não iniciar o et_bg do D2 sem autorização. Não aprovar nada por conta própria: apresentar folhas e parar.
* Não publicar nada (regra 5 do CLAUDE.md); não usar a config pessoal do PPSSPP; um teste do PPSSPP por vez.
* Python só com biblioteca padrão (+ Pillow/numpy/OpenCV/scipy em `build/venv` para imagens).

---

## 9. Andamento GRÁFICO (critério fixo; NÃO é a conclusão do jogo)
**Base**: linhas do manifesto 22NOV_e por disco (cada linha = um recurso num destino; a linha "1 e 2" da FONTE.PGF conta nos dois
discos) **+** itens fora do manifesto que ainda precisam de decisão/candidata (D1: bd_thelp01, bd_item1, 2 botões, 2 vídeos;
D2: bd_thelp01, bd_tbg, fl_info, BG90A, 5 CUT_PCUT, 2 ORN199, 4 ORN100/101, bd_item1, 2 botões, 3 vídeos, 9 balões).
Cópias por cena dentro do RES.DAT não contam. **Reaberturas contam como candidatas, não como feitas**: selo (1 linha/disco),
PIC1 (3 linhas/disco) e, nesta rodada, os ícones com círculo (4 linhas/disco: ICON0 raiz, INSDIR/ICON0, save/ICON1, save/ICON0).
ORN100/101 contam em "decisão" (aprovar como estão ou refazer); no ZIP estão na pasta B (rejeitadas).
**% feito** = resolvidos / escopo. **% pronto** = (resolvidos + candidatas prontas + só formalização) / escopo.

**Atualizado em 29/11** (mesmo critério; única mudança de estado: os 8 destinos dos ícones 144×80 — 4 por disco — passaram de
candidata a resolvidos com a aprovação definitiva do círculo "Disc" original; conferido com a A3 sobre o 22NOV_f: D1 340 linhas / 333 APROVADO,
D2 221 / 187; fora do manifesto D1 6, D2 30). Tabela de 22/11 (antes da aprovação): D1 326/14, D2 179/32 → 94,2 % / 71,3 % feito.

| | D1 | D2 | Total |
|---|---|---|---|
| Itens no escopo | 346 | 251 | 597 |
| Resolvidos | 330 | 183 | 513 |
| Candidatas prontas | 10 | 28 | 38 |
| Só formalização | 0 | 8 | 8 |
| Precisa correção | 0 | 1 | 1 |
| Depende de decisão | 6 | 31 | 37 |
| **% feito (gráfico)** | **95,4 %** | **72,9 %** | **85,9 %** |
| **% pronto (gráfico)** | **98,3 %** | **87,3 %** | **93,6 %** |

**Atualizado em 29/11, 3ª rodada** (mesmo escopo, D1 346 / D2 251; mudanças de estado: decisões do Mike de 29/11 + achados).
**% feito** = (resolvidos + mantidos por decisão) / escopo. **% pronto** = (feito + aguardam aprovação + só formalização) / escopo.
* D1: os 3 "mantidos" (bd_item1, 2 botões) saíram de "decisão".
* D2:
  * ORN100/101 (4) → resolvidos;
  * CUT_ORN100/101 (2) → resolvidos para correção;
  * mantidos 9 (BG90A, 5 PCUT, bd_item1, 2 botões);
  * WARNING ORN199 (1) → aguarda aprovação (reuso do D1);
  * 9 balões → tradução nova;
  * decisão restante 8 (cartão ORN199, ORN126 ×3, bd_thelp01, 3 vídeos).

| | D1 | D2 | Total |
|---|---|---|---|
| Itens no escopo | 346 | 251 | 597 |
| Resolvidos / aprovados | 330 | 185 | 515 |
| Mantidos por decisão | 3 | 9 | 12 |
| Aguardam só aprovação | 10 | 29 | 39 |
| Só formalização | 0 | 8 | 8 |
| Precisam de correção | 0 | 3 | 3 |
| Precisam de tradução nova | 0 | 9 | 9 |
| Dependem de decisão | 3 | 8 | 11 |
| **% feito** | **96,2 %** (333) | **77,3 %** (194) | **88,3 %** (527) |
| **% pronto** | **99,1 %** (343) | **92,0 %** (231) | **96,1 %** (574) |

**Atualizado em 29/11, 4ª rodada** (mesmo escopo, D1 346 / D2 251). A aprovação visual está separada da disponibilidade do arquivo final.
* **% feito** = (resolvidos com arquivo final + mantidos por decisão) / escopo.
* **% pronto** = (feito + aguardam aprovação visual com arquivo disponível + só formalização) / escopo.
* Aguardando envio, correção, tradução e decisão **não** contam em nenhum dos dois.

Mudanças no D2 desde a 3ª rodada:
* ORN100/101 (4): de resolvidos para "aguardam envio" (os PNGs do Figma não estão no projeto);
* WARNING ORN199 (1): de aguardando aprovação para resolvido (reuso aprovado, arquivo disponível, no manifesto h);
* cartão ORN199 (1): de decisão para mantido.

| | D1 | D2 | Total |
|---|---|---|---|
| Itens no escopo | 346 | 251 | 597 |
| Resolvidos (arquivo final disponível) | 330 | 182 | 512 |
| Mantidos por decisão | 3 | 10 | 13 |
| Aguardam aprovação visual | 10 | 28 | 38 |
| Aguardam envio do Mike (ORN100/101) | 0 | 4 | 4 |
| Só formalização | 0 | 8 | 8 |
| Correções gráficas (et_bg D2, CUT_ORN100/101) | 0 | 3 | 3 |
| Traduções faltantes (9 balões) | 0 | 9 | 9 |
| Decisões restantes (D1: bd_thelp01, 2 vídeos; D2: ORN126 ×3, bd_thelp01, 3 vídeos) | 3 | 7 | 10 |
| **% feito** | **96,2 %** (333) | **76,5 %** (192) | **87,9 %** (525) |
| **% pronto** | **99,1 %** (343) | **90,8 %** (228) | **95,6 %** (571) |

## 10. ZIP de pendências — `PF/OREIMO_PENDENCIAS_GRAFICAS_22NOV.zip` (14,9 MB, 178 arquivos)
Gerado por `PF/scripts_pacote/montar_zip_pendencias_22nov.py` (reaproveita a auditoria e as candidatas; sem nova varredura).
Pastas `A_SEM_TRADUCAO_OU_DECISAO` (10 itens), `B_PRECISA_CORRECAO` (2: et_bg D2, ORN100/101), `C_CANDIDATAS_PRONTAS` (20),
`D_FORMALIZACAO` (1 grupo: derivados 102/103/120/149), `E_MANTER_ORIGINAL` (256 recursos MANTIDO_DECISAO: TSV com a justificativa +
miniaturas por disco), cada uma por disco (D1, D2, D1_D2). Cada item: `JP_*`/`EN_*` (originais), `PT_*` (candidatos), `FOLHA_*`
(comparações) e `LEIA.txt` (caminho no jogo, estado, problema, próxima ação, prioridade, "NÃO HÁ CANDIDATO" quando for o caso).
Na raiz: `INDICE_PENDENCIAS.md` e `PENDENCIAS.tsv`. Uso: avaliar C (alta) → B → A → D; registrar cada decisão em DECISOES_MIKE_22NOV.tsv.
Para regerar depois de mudanças: apagar só a pasta de trabalho no scratchpad (o script recusa sobrescrever o ZIP; gerar com outro nome/data).
**Mantido sem regerar (pedido do Mike, 22/11):** o item dos círculos dos ícones dentro do ZIP ainda traz a **V3 — REJEITADA**; vale a
decisão definitiva: círculo "Disc" ORIGINAL aprovado (`IF/candidatas/_ICONES_DISC_EN_ORIGINAL/`, manifesto 22NOV_f); V3/V1U/V1UF/V1UH = histórico.

## 11. Estado do PROJETO COMPLETO (separado do gráfico; números verificáveis, sem % global inventado)
| Frente | Disco 1 | Disco 2 |
|---|---|---|
| Tradução (arquivos de cena) | 299 cenas, 18.852 unidades com PT | 269 cenas, 16.419 unidades com PT; **2.567 sem PT nos arquivos de cena** (inventário A6, `INVENTARIO_A6_2567.tsv`; importação NÃO autorizada) |
| Revisão editorial | 18.852 `ok` (100 %) | 16.378 `rev1` (1ª versão), **0 `ok`** — revisão editorial do D2 por fazer |
| Gráficos | §9 (D1 94,2 % feito) | §9 (D2 71,3 % feito) |
| Integração | ISO entregue em 01/11 (`entrega/Oreimo_Disco1_PTBR.iso`, intocável); imagens novas de 17–22/11 ainda NÃO integradas (exigem ISO nova) | só ISOs de teste (F14); nenhuma ISO final |
| Testes | testes do pipeline/visuais do D1 até a entrega (STATUS.md); A3: simulação OK | A3: simulação OK (F14); teste real de gravação/recuperação da A3: NÃO feito; QA visual/áudio do D2 no PPSSPP: pendente (ver STATUS.md) |
Pendências não gráficas: revisão editorial do D2 (rev1 → ok), importação das 2.567 unidades (com autorização), integração final dos
dois discos (ISO nova do D1 com as imagens novas; ISO do D2), QA no PPSSPP (Mike), teste real da A3 em ISO descartável.
