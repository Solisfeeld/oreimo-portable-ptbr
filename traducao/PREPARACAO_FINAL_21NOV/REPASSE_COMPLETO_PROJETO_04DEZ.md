# REPASSE COMPLETO — Oreimo PT-BR (PSP, 2 discos) — 04/12/2026

Documento para outro agente ou outra conta continuar o projeto **sem acesso a nenhuma conversa anterior**. Ele organiza o estado, as
regras, os fluxos e as pendências, e aponta para os documentos técnicos completos. Em caso de conflito, prevalecem, nesta ordem:
`CLAUDE.md` (regras permanentes), o `CHECKPOINT_04DEZ.md` (o que está em andamento) e este documento. Documentos datados mais antigos
(REPASSE_IA_01DEZ, HANDOFF_COMPLETO_22NOV, PROMPT_RETOMADA_01DEZ) são histórico.

**Estado da seção 2 (manifesto, A3):** ver a linha "ESTADO ATUAL" logo abaixo; ela é atualizada a cada etapa.

> **ESTADO ATUAL (04/12, fim da sessão):** formalização do ORN149 A27m4 **CONCLUÍDA**. Manifesto vigente **22NOV_ap** (sha256
> 293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b), A3 `PADRAO = "22NOV_ap"`; testes 32/32, 5 regressões OK, simulações
> 3/0/4 e 232/5/371/4 (= esperado). **ISO de teste do D2 gerada e validada** (etapa B do checkpoint): `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso`
> (md5 0bd94f1dc7af0ccd9188523ae30e639b; resumo `REC/ORN149_definitivos_A27m4_04dez/ISO_TESTE_D2_22NOV_ap.md`). **PPSSPP NÃO realizado** (é do Mike;
> roteiro no `PROCEDIMENTO_PPSSPP_ORN149.md` §2). Passos em `PF/CHECKPOINT_04DEZ.md`.

Abreviações usadas aqui e em todo o projeto:

| sigla | caminho (relativo a `/home/mike/Documentos/Oreimo/`) |
|---|---|
| R | raiz do projeto, `/home/mike/Documentos/Oreimo/` |
| IF | `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/` |
| PF | `traducao/PREPARACAO_FINAL_21NOV/` |
| EG | `traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/` |
| A3 | `PF/ferramenta_a3/` (ferramenta que aplica o manifesto sobre uma ISO) |
| REC | `IF/candidatas/d2/records/` |
| ENT | `entrega/Oreimo_Disco1_PTBR.iso` — D1 entregue, md5 53eab298…, **intocável** |
| F14 | `build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso` — ISO-base de teste do D2 |
| venv | `build/venv/bin/python` (Python com Pillow, numpy, scipy, OpenCV) |

---

## 1. Objetivo do projeto

Tradução brasileira nova de *Ore no Imouto ga Konna ni Kawaii Wake ga Nai Portable ga Tsuzuku Wake ga Nai* (PSP, 2 discos), feita
**a partir do japonês**. O produto final são duas **ISOs completas já traduzidas** (`entrega/Oreimo_Disco1_PTBR.iso` e
`entrega/Oreimo_Disco2_PTBR.iso`), que abrem no PPSSPP já em PT-BR, sem patch. Inclui diálogos, escolhas, menus, interface, imagens com
texto, legendas e vídeos. A ISO só está finalizada quando nada traduzível estiver pendente e não houver problema relevante aberto.

O dono do projeto é o **Mike**. Ele aprova tudo; nenhum agente aprova por ele. Relatórios ao Mike: português do Brasil, curtos e
objetivos, sem emojis.

## 2. Estado atual dos dois discos

| | D1 | D2 |
|---|---|---|
| ISO de referência | ENT (entregue em 17/10; não muda) | nenhuma ISO final; F14 é a base de teste |
| Texto | 18.852 unidades revisadas (`ok`) | 16.378 em `rev1`, **0 `ok`**; 2.567 unidades sem PT (inventário `PF/INVENTARIO_A6_2567.tsv`; importação **não autorizada**) |
| Imagens | quase tudo aprovado e no manifesto; o ENT ainda tem versões antigas de alguns recursos (ver §10) | quase tudo aprovado e no manifesto |
| Integração | qualquer mudança exige ISO nova do D1 + autorização | ISO final não gerada; ISO de teste com o manifesto vigente **não gerada** |

**Progresso gráfico** (critério fixo, §9 do `PF/HANDOFF_COMPLETO_22NOV.md`; feito = (resolvidos + mantidos)/escopo; pronto = feito +
aguardando + só formalização):

| | D1 | D2 | Total |
|---|---|---|---|
| escopo | 347 | 251 | 598 |
| resolvidos | 341 | 232 | 573 |
| mantidos | 5 | 13 | 18 |
| só formalização | 0 | 2 (pequeno e cut-in do ORN120) | 2 |
| decisões do Mike | 1 (bd_thelp01) | 4 (ORN126 ×3, bd_thelp01) | 5 |
| **% feito** | **99,7 %** | **97,6 %** | **98,8 %** |
| **% pronto** | **99,7 %** | **98,4 %** | **99,2 %** |

A troca J → A27m4 do ORN149 **não muda o progresso**: os 3 formatos já estavam resolvidos com a J.

## 3. Manifesto de imagens e A3

- O manifesto é um TSV de 12 colunas em `IF/MANIFESTO_IMAGENS_FINAIS_<versão>.tsv`, 0444. Cada revisão é um arquivo novo com a letra
  seguinte (`…_an` → `_ao` → `_ap` → `_aq`). Nunca se edita um manifesto existente.
- Colunas: `disco`, `recurso`, `grupo`, `original_jp`, `candidata_escolhida`, `caminho_completo`, `md5`, `sha256`, `aprovacao_visual`,
  `ppsspp`, `destino_integracao`, `observacao`.
- **A A3 lê como PENDENTE** qualquer linha cuja `aprovacao_visual` contenha `CANDIDATA`, `aguarda`, `conferir`, `pendente` ou `derivado`.
  O texto de aprovação deve SUBSTITUIR o antigo, no formato "APROVADO DEFINITIVO (Mike, dd/mm): …".
- A A3 (`A3/sobrepor_manifesto.py`): dicionário `MANIFESTOS` (versão → caminho, sha256), `PADRAO` (versão vigente) e `PENDENTES_LISTA`.
  Ela confere o sha256 do manifesto, valida cada PNG (md5, sha256, dimensões, formato GIM do JP, ciclo codifica→decodifica) e, em
  `--aplicar`, grava uma ISO nova em `build/iso_teste/` (nunca em `entrega/`).
- **VIGENTE (04/12):** `22NOV_ap`, sha256 293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b, 578 linhas, A3
  `PADRAO = "22NOV_ap"` = ao com só as linhas 482, 550 e 551 trocadas pelos arquivos A27m4 (§6). Comparação:
  `IF/COMPARACAO_MANIFESTOS_22NOV_ao_x_ap.md`; formalização: `REC/ORN149_definitivos_A27m4_04dez/FORMALIZACAO_22NOV_ap.md`.
- **Anterior (preservado):** `22NOV_ao`, sha256 fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d (J do ORN149).
- **Próximo manifesto:** `22NOV_aq` (por exemplo, para registrar o resultado do PPSSPP na coluna `ppsspp` ou formalizar o ORN120).

**Comandos (todos a partir de R):**
```bash
# testes da A3 (esperado 32/32; ~minutos; rodar em segundo plano)
build/venv/bin/python PF/ferramenta_a3/testes_a3.py <pasta_tmp_nova> > PF/ferramenta_a3/execucoes/testes_a3_<versão>.log
# regressões dos balões (cada uma deve dar OK)
python3 testes/teste_anel_continuo.py; python3 testes/teste_faixa_branca.py; python3 testes/teste_fundo_bordas.py
python3 testes/teste_residuo_verde.py; python3 testes/teste_acabamento_contorno.py
# simulação (só leitura, não grava ISO)
build/venv/bin/python PF/ferramenta_a3/sobrepor_manifesto.py --disco 2 --hud --iso-base build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso \
    --relatorio PF/ferramenta_a3/execucoes/<dd>dez_D2_completo_hud_<versão>_simulacao
build/venv/bin/python PF/ferramenta_a3/sobrepor_manifesto.py --disco 2 --iso-base <F14> \
    --recursos '^(image_ornament/ORN149\.gim|image_main/ORN149\.gim|CUT_ORN149\.gim)$' --relatorio PF/ferramenta_a3/execucoes/<nome>
# ISO de teste (SÓ com autorização do Mike; 1,4 GB; conferir espaço livre antes)
build/venv/bin/python PF/ferramenta_a3/sobrepor_manifesto.py --disco 2 --hud --iso-base <F14> --aplicar \
    --saida build/iso_teste/<nome>.iso --relatorio PF/ferramenta_a3/execucoes/<nome>
python3 testes/verificar_recursos_finais.py build/iso_teste/<nome>.iso   # ATENÇÃO: refs do DISCO 1 fixas; no D2 usar o wrapper abaixo
build/venv/bin/python traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/verificar_recursos_finais_D2_04dez.py <iso_D2>   # comparar com a F14
```
(Use os caminhos completos; `PF` acima é `traducao/PREPARACAO_FINAL_21NOV`.)

Resultados de referência do 22NOV_ap (04/12; idênticos aos do 22NOV_ao de 03/12; logs `execucoes/*22NOV_ap*`): testes 32/32; 5 regressões OK; ORN149 isolado 3 linhas / 0 fora / 4 entradas RES.DAT;
D2 completo `--hud` 237 linhas do disco, **232 entram, 5 fora por estado** (453 CUT_ORN120, 459 CUT_ORN126, 541 main ORN120, 546/547
ORN126), 371 entradas RES.DAT, 4 first.dat, 0 divergências.

## 4. Estrutura de pastas relevante

```
R/
  CLAUDE.md                    regras permanentes + estado vigente (ler primeiro)
  PROMPT_RETOMADA_04DEZ.md     prompt operacional de retomada (vigente)
  STATUS.md                    log cronológico de estado (topo = mais recente)
  FORMATOS.md, GLOSSARIO.md    formatos do jogo; estilo e termos da tradução
  Ore no Imouto (Japan|English v1) Disc 1|2/   as 4 ISOs ORIGINAIS (nunca modificar)
  *.csv, extrair_oreimo_gpda.py, *.zip, oreimo-es-main/        ORIGINAIS (nunca modificar)
  entrega/                     ISOs finais (ENT = D1 entregue)
  ferramentas/                 pipeline (construir.py, isofs.py, imagens_pt.py, tukkomi.py, disco2_imagens.py, ppsspp/, fontes/ …)
  testes/                      testes e regressões; testes/visuais/ (capturas do PPSSPP)
  build/                       descartável e reprodutível: extraido/, saida*/, iso_teste/, fase14/ (F14), venv/
  traducao/
    disco1/, disco2/           cenas (.txt com JP/EN/HB/ES/PT/NT/ST), sistema/ (envpsp, tukkomi.tsv, imagens_qa.tsv)
    IMAGENS_FINAIS_AUDITORIA_17NOV/  (IF) manifestos, VALIDACAO_TECNICA.tsv, DECISOES_IMAGENS.tsv, candidatas/, folhas/, scripts/
      candidatas/d2/records/   (REC) Records do D2; consolidações ORN149_definitivos_*
      candidatas/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv   registro de aprovações
    PREPARACAO_FINAL_21NOV/    (PF) continuidade: REPASSE_*, INDICE_PENDENCIAS_01DEZ.md, DECISOES_MIKE_22NOV.tsv,
                               HANDOFF_COMPLETO_22NOV.md, CHECKPOINT_04DEZ.md, ferramenta_a3/ (A3), scripts_pacote/, _HISTORICO/ (backups)
    ETAPA_GRAFICA_CONJUNTA_13NOV/ (EG) etapa gráfica anterior (fonte, prévias)
    PROPAGACAO_PEGOU_V12_17NOV/   cadeia do "Pegou!" dos cut-ins
```

## 5. Ferramentas principais

| ferramenta | função |
|---|---|
| `ferramentas/isofs.py` | lê/extrai/grava arquivos da ISO |
| `ferramentas/oreimo_script.py`, `oreimo_core/` | formato RES.DAT/OBJ (vendorizado de oreimo-es, CC BY-NC-SA) |
| `ferramentas/alinhar.py`, `espanhol.py`, `tradfile.py` | arquivos de cena (JP/EN/HB/ES + PT) |
| `ferramentas/construir.py` | build da ISO do D1 (texto + envpsp + imagens); **cuidado com tukkomi.py, §10** |
| `ferramentas/imagens_pt.py`, `tukkomi.py`, `disco2_imagens.py`, `imagens_texto.py` | imagens com texto (balões, menus, cut-ins) |
| `ferramentas/ppsspp/rodar_ppsspp.sh` + `cenarios/` | PPSSPP isolado, sem janela, com checkpoints; nunca a config pessoal; um teste por vez |
| `PF/ferramenta_a3/sobrepor_manifesto.py` | aplica o manifesto sobre uma ISO (simulação ou `--aplicar`) |
| `PF/ferramenta_a3/sincronizar_manifesto.py` | cria manifesto novo a partir do anterior, trocando linhas |
| `PF/ferramenta_a3/testes_a3.py` | 32 testes da A3 |
| `PF/scripts_pacote/registros_aprovacao_*.py` | atualiza STATUS, HANDOFF, DECISOES_MIKE, registro de aprovações, painel, LEIA-ME da A3 e recalcula o progresso, com backup em `PF/_HISTORICO/` |
| `IF/scripts/` | scripts das imagens (cada rodada gráfica tem o seu; ver os LEIA-ME das consolidações) |
| `testes/verificar_recursos_finais.py` | confere uma ISO gerada (texturas, áudio, ids de voz, saltos, manifesto) |

Comandos do texto (D1): ver `CLAUDE.md` §"Fluxo de trabalho".

## 6. ORN149 (PODRE) — versão definitiva e histórico

**Aprovação definitiva do Mike (04/12):** os três formatos da **A27m4** são as versões finais; **cut-in A** escolhido; a **B** fica só como
alternativa experimental documentada. Todo trabalho artístico e de refinamento de px do ORN149 está **encerrado**; nenhuma nova
intervenção gráfica está autorizada.

Pasta: `REC/ORN149_definitivos_A27m4_04dez/`

| formato | arquivo | sha256 | md5 | linha do manifesto |
|---|---|---|---|---|
| ícone 128×128 | `ORN149_ornament.png` | 4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6 | cf1c4e668e03bc4a5ce8369c4915a6d1 | 550 `image_ornament/ORN149.gim` |
| pequeno 64×48 | `ORN149_main.png` | 9a4d6f6756f7f441b8b6368cb78dd744ebe8e02136a6fa1ad7e1b9982d8edda3 | eaed456c47452b35974f5909804d2f78 | 551 `image_main/ORN149.gim` |
| cut-in A 128×128 | `CUT_ORN149.png` | cdf09385d945aa3767557d158a3f22ea74e57389fe0ee7af1a7f7a8d74155e9d | 6673d48b1ed5edb743ca553751499d0f | 482 `CUT_ORN149.gim` |
| cut-in B (experimental, fora do manifesto) | `alternativa_B/CUT_ORN149.png` | 1e4f1582c187a04d1377693621f290d8a4755680a7fad738c5b5fa8e913b4d94 | 9e59e6dc7cd3eb6009ca4e94def73685 | — |

**O que a A27m4 é:**
- composição tipográfica da **J** (família condensada), com o lettering transladado **3 px para baixo e 1 px para a direita** e a caveira
  **1 px para baixo e 1 px para a esquerda** (anexo 27, posição pintada pelo Mike);
- pé do P arredondado (pé do R do ROTTEN), O mais limpo (A27r), fumaça acima do P recomposta sobre o fundo limpo;
- **todos os retoques do Mike no Paint preservados**: 19 px na A27m (haste branco-clara e topo do P) e 4 px na A27m2 (topo do D, base do O);
- **6 px de canal vermelho corrigidos** (5 na A27m3 + o (39,98) na A27m4, que ficou **RGBA 239,0,0,246**);
- os dois px isolados naturais herdados da J, (52,108) α 187 e (59,105) α 139, foram **preservados de propósito**;
- auditoria **20/20** verificações gerais + **9/9** da correção; 255 cores; transparência canônica; ciclo GIM formato 5 sem perda.

**Linhagem e situação de cada versão** (todas preservadas, 0444, com SHA256SUMS):

| versão / pasta em REC | situação |
|---|---|
| `ORN149_definitivos_03dez/`, `_anexo24_03dez/`, `_F1_03dez/` | aprovadas em seu tempo e superadas |
| `ORN149_definitivos_J_03dez/` (J) | aprovada em 03/12 e formalizada no 22NOV_ao; **substituída pela A27m4 no 22NOV_ap** (04/12) |
| `ORN149_definitivos_K3.2_03dez/` (K3.2) | aprovada em 03/12 (noite), **superada artisticamente**; nunca formalizada |
| `podre_lettering_J_desce_04dez/`, `_J_refino_04dez/` (R1–R3) | rodadas descartadas (só posição) |
| `podre_lettering_J_anexo27_04dez/` (A27, A27b), `_A27_peP_04dez/`, `_A27r_04dez/`, `_A27m_04dez/` | rodadas intermediárias |
| `ORN149_definitivos_A27m2_04dez/` (A27m2) | aprovada artisticamente (04/12); auditoria 19/20 (5 px de canal) |
| `ORN149_definitivos_A27m3_04dez/` (A27m3) | candidata técnica, superada pela A27m4 |
| **`ORN149_definitivos_A27m4_04dez/` (A27m4)** | **DEFINITIVA** (Mike, 04/12), **formalizada no 22NOV_ap**; registro `APROVACAO_DEFINITIVA_04DEZ.md` |
| `alternativa_B/` de cada consolidação | alternativa experimental, nunca no manifesto |

Documentos técnicos completos da A27m4 (na pasta): `LEIA-ME.md`, `RELATORIO_TECNICO.md` (auditoria, o (39,98), evolução J → A27m4 no §8),
`METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` (métodos §1–§6.12), `APROVACAO_DEFINITIVA_04DEZ.md`, `FORMALIZACAO_22NOV_ap.md`, `PREPARACAO_FORMALIZACAO.md`, `PROCEDIMENTO_PPSSPP_ORN149.md`,
`conferencia_tecnica.json`, `folhas/`, `historico/` (tar das rodadas e consolidações anteriores), `scripts/`.
Conhecimento consolidado e o que é reutilizável: `PF/CONHECIMENTO_ORN149_04DEZ.md`.

## 7. Fluxo de trabalho com o Mike

1. **Apresentar** a comparação existente do item (JP × EN × PT, 1× e ampliado, nos fundos relevantes) e as medidas. Um item por vez.
2. **Candidata nova só quando o Mike pedir**: por script reproduzível a partir dos originais, arquivo novo em 0444, nunca sobrescrever;
   rascunhos renomeados `_RASCUNHO_<motivo>`, nunca apagados. Toda saída de rodada vai para pasta nova (o script recusa se existir).
3. **Defeito encontrado numa versão aprovada:** apresentar antes de alterar; corrigir só os px autorizados (o Mike costuma autorizar
   px a px).
4. **Aprovação:** registrar com as palavras do Mike; consolidar (pasta `<item>_definitivos_<versão>_<data>/` com LEIA-ME, relatório,
   métodos, auditoria, folhas, histórico, scripts, SHA256SUMS/MD5SUMS).
5. **Formalização (só com autorização):** manifesto novo; A3 (`MANIFESTOS`, `PADRAO`, `PENDENTES_LISTA`) com backup em
   `A3/execucoes/sobrepor_manifesto_ANTES_<versão>.py.txt`; testes 32/32; regressões; simulações; `VALIDACAO_TECNICA.tsv` (acrescentar,
   com backup em `IF/_historico_validacao/`); registros (`PF/scripts_pacote/registros_aprovacao_*.py`); `DECISOES_IMAGENS.tsv`;
   `FORMALIZACAO_<versão>.md` na consolidação com esperado × obtido.
6. **ISO de teste e PPSSPP:** cada um com autorização própria. Testes visuais são do Mike; dizer exatamente qual ISO abrir e qual cena olhar.
7. **Documentar imediatamente** cada etapa concluída (regra permanente, §12).

## 8. Critérios de qualidade gráfica (exigência do Mike)

- Deve parecer localização oficial; quem não viu o JP não percebe a troca. Base = recursos originais da ISO JP; preservar a identidade
  visual; decidir se é composição bilíngue (trocar só o inglês) ou peça única (recompor um título PT coeso).
- Tipografia compatível (peso, contorno, sombra, kerning, acentos sem corte); sem distorcer nem encolher demais. Fontes OFL em
  `ferramentas/fontes/`.
- Fundo limpo (sem restos, sem retângulos chapados); preservar os px originais fora da região editada.
- Manter dimensões, coordenadas, alfa e formato (P8 do JP, ≤ 256 cores, transparência canônica); avaliar em 480×272.
- Validar lado a lado JP × PT (1× e ampliado) e no PPSSPP. Nada é "aprovado" só por ter sido convertido.
- Não usar geração automática de imagens. Não alterar arte sem texto.
- Preferências demonstradas no ORN149: o Mike decide posições pintando no Paint (capturas em `referencias/mike/`), quer os retoques dele
  preservados literalmente, quer transparências naturais do vórtice preservadas, prefere a referência EN (ROTTEN) como régua, quer
  correções px a px com critério explícito e não aceita "regra global" que mexa em mais do que o autorizado.

## 9. Auditoria e testes (métodos)

- **Linhagem, não render:** versão N × N−1 = só os px registrados; partes herdadas iguais à origem; áreas de correção salvas.
- **Mapas de diferença** e contagem exata de px alterados a cada passo; asserts no script (recusa se mudar mais do que o previsto).
- **Hashes:** sha256 e md5 completos em LEIA-ME, relatório, manifesto e SHA256SUMS/MD5SUMS (`LC_ALL=C sha256sum -c --quiet SHA256SUMS`).
- **Reprodutibilidade:** ensaio em pasta temporária (`OREIMO_SAIDA=<pasta>`) e `cmp` byte a byte.
- **Ciclo GIM:** codificar no formato do JP (5 = P8) e decodificar; 0 px visíveis diferentes.
- **Canais e transparências:** régua do ROTTEN (`IF/scripts/canais_podre_03dez.py`).
- Testes da A3 e regressões: §3.

## 10. Restrições permanentes e riscos

**Restrições (do Mike; ver CLAUDE.md):**
- Nunca modificar os originais (4 ISOs, CSVs da raiz, `extrair_oreimo_gpda.py`, .zip, `oreimo-es-main/`).
- D1 intocado (ENT); inconsistências do D1 só se registram. D2 só em ISOs de teste até a aprovação.
- Nada público (site, README, release, archive) sem autorização; não versionar ISOs, RES.DAT nem textos do jogo.
- Pedir autorização antes de operações destrutivas, de ISO/build, de PPSSPP com config pessoal, e para cada formalização.
- Não sobrescrever nem apagar versões, manifestos, rascunhos, referências, máscaras, camadas, scripts ou relatórios. Backup antes de editar
  registros (`PF/_HISTORICO/`).
- Não aplicar métodos retroativamente sem autorização. Não reabrir itens encerrados. Não aprovar por conta própria.
- Não declarar nada "validado" sem o teste correspondente; teste no jogo é do Mike.
- Pouco espaço em disco (~7,9 GB livres em 04/12; cada ISO tem 1,4 GB).

**Riscos conhecidos:**
- `ferramentas/tukkomi.py` corrige o contorno dos balões por padrão desde 30/11: um build do D1 precisa de `OREIMO_ANEL_LEGADO=1` enquanto
  as 119 correções do D1 não forem autorizadas.
- Números de linha do manifesto mudaram no 22NOV_y (+1 a partir da 522) e no 22NOV_z (+1 a partir da 352); "linha N" vale só para o
  manifesto da época (482/550/551 valem para an, ao e ap).
- Teste N9 da A3 usa o ORN126 como exemplo de pendente; quando o ORN126 for aprovado, o N9 precisa de outro exemplo (backup antes).
- O ENT (D1) tem versões antigas de: subtítulo do bd_tbg, glifo Á, letreiros e balões. Só muda com ISO nova do D1 e autorização.

## 11. Erros cometidos antes e como evitar

- Contagem esperada errada no plano (233 em vez de 232 no 22NOV_ao): conferir quais linhas já entravam no manifesto anterior antes de
  prever a contagem da simulação.
- Texto de aprovação com palavra lida como pendente (22NOV_q inutilizado; 22NOV_am → an): conferir `TEXTO_PENDENTE` antes de gravar.
- Re-render sem reclassificar os canais (A27 criou 4 px de canal abaixo da régua que só apareceram na consolidação): reclassificar depois
  de QUALQUER translação ou re-render.
- Métrica de emenda contando pares que tocam a letra (falso salto de 255): excluir pares que tocam a máscara da letra.
- Rótulos de folhas cortados / acentos na fonte padrão do PIL: ensaiar as folhas em pasta temporária e olhar antes de gravar na pasta final.
- Leitura invertida da métrica de vãos do pequeno (maior = mais fechado): ver `METODO_…` §5.3.

## 12. Regra permanente de documentação (Mike, 04/12)

Toda etapa significativa é documentada **imediatamente após sua conclusão**: aprovações, correções, scripts alterados, candidatas,
consolidações, formalizações, testes, regressões, descobertas técnicas, mudanças de manifesto ou da A3, ISOs geradas, pendências novas,
decisões do Mike e resultados no jogo. STATUS, repasse, retomada e checkpoint acompanham o estado real. Operações longas são divididas em
passos com checkpoint persistente (`PF/CHECKPOINT_<data>.md`), que registra o concluído, o iniciado, o não executado, o aprovado, o que
depende de aprovação, os arquivos modificados e o próximo passo seguro. Nunca registrar como concluído o que está em andamento.

## 13. Pendências reais (04/12), em ordem

1. ~~Formalização do ORN149 A27m4 (22NOV_ap)~~ — **CONCLUÍDA em 04/12**.
2. ~~ISO de teste do D2~~ — **GERADA E VALIDADA em 04/12** (`build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso`; `ISO_TESTE_D2_22NOV_ap.md`).
3. **Teste do ORN149 no PPSSPP pelo Mike** (PRÓXIMO) — não realizado; roteiro completo (§2) em `REC/ORN149_definitivos_A27m4_04dez/PROCEDIMENTO_PPSSPP_ORN149.md`.
4. **ORN120**: pequeno e cut-in, só formalização — aguardam o Mike.
5. **ORN126** (ícone, pequeno e cut-in): decisão do recuo — aguarda o Mike.
6. **bd_thelp01** (D1 e D2): escolher a PT — aguarda o Mike.
7. **14 candidatas de degraus pontuais** em balões aprovados do D2 (`IF/candidatas/d2/degraus_01dez/`, folha
   `IF/folhas/DEGRAUS_PONTUAIS_D2_14_01dez.png`) — aguardam o Mike.
8. **Sem autorização (só registro):** 119 correções de contorno do D1; subtítulo do bd_tbg no D1.
9. **Fora da etapa gráfica:** 2.567 unidades do D2 sem PT; revisão editorial do D2 (0 `ok`); integração das ISOs; teste real da A3 numa
   ISO descartável; QA visual/áudio do D2 no PPSSPP; publicação. Todos dependem de autorização.

Detalhes e histórico de cada pendência: `PF/INDICE_PENDENCIAS_01DEZ.md` (atualizações datadas no topo).

## 14. Confirmar dentro do jogo (nada disso foi testado)

- ORN149 A27m4 nos 3 formatos (procedimento acima). O caminho até o Record foi lido nos scripts, não jogado.
- Recursos de 30/11–01/12 sem captura: letreiros de missão D2 V2, bd_tbg D2, fl_info/fl_info2 D2, tt_cesa, KIFK_0028TD e balões D2 com
  contorno novo. Contagem completa pela coluna `ppsspp`: `PF/INDICE_PENDENCIAS_01DEZ.md` §2.6.
- Áudio, sincronia de voz e animações: sempre teste manual do Mike.

## 15. Documentos para ler, por ordem

1. `CLAUDE.md`; 2. `PROMPT_RETOMADA_04DEZ.md`; 3. este arquivo; 4. `PF/CHECKPOINT_04DEZ.md` (e qualquer checkpoint mais novo);
5. topo de `PF/INDICE_PENDENCIAS_01DEZ.md`; 6. últimas linhas de `PF/DECISOES_MIKE_22NOV.tsv`; 7. topo de `STATUS.md`;
8. para imagens: o LEIA-ME da consolidação do item e `IF/DECISOES_IMAGENS.tsv`; 9. para texto: `FORMATOS.md`, `GLOSSARIO.md`.
