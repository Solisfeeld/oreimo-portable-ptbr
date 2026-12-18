# Execução das camadas 1 e 2 do plano de espaço — 07/12/2026 (00h56–01h00) — CONCLUÍDA E VALIDADA

Autorização do Mike: `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_07DEZ_OTIMIZACAO_E5_E13.txt` (camadas 1 e 2; **3 e 4 NÃO
autorizadas, não executadas**). Script: `traducao/AUDITORIA_GLOBAL_06DEZ/scripts/espaco_executar_camadas12_07dez.py`, primeiro com
`--simular` e depois com `--executar`. Registro item a item: `REGISTRO.tsv` (720 linhas: caminho, bytes alocados, nº de arquivos,
hash, cópia preservada, verificação). Manifestos sha256 de cada pasta substituída: `manifestos/` (29 arquivos).

## 1. Espaço

| | bytes | GiB |
|---|---|---|
| livre antes (07/12 00h56) | 5.207.908.352 | 4,85 |
| livre depois (07/12 01h00) | 22.491.488.256 | 20,95 |
| **recuperado** (medido no disco) | **17.283.579.904** | **16,10** |
| soma do `REGISTRO.tsv` | 17.276.583.936 | 16,09 |

| camada | previsto no plano | realizado | diferença |
|---|---|---|---|
| 1 | 2,95 GiB | **0,86 GiB** (4 pastas `saida_*` + 685 `__pycache__`) | 2,09 GiB **não realizados**, de propósito (§2) |
| 2 | 15,23 GiB | **15,23 GiB** | — |

## 2. Camada 1 — o que saiu e o que ficou

Antes de remover, cada pasta `build/saida_*` foi conferida **folha a folha** do RES.DAT/first.dat (conteúdo descompactado) contra as
39 ISOs e todos os outros RES.DAT/first.dat do disco: `espaco_unicidade_saidas.py` → `UNICIDADE_SAIDAS.tsv` e
`UNICIDADE_SAIDAS_FOLHAS_UNICAS.tsv`. Usei também `RESDAT_FIRST_DAS_ISOS.tsv` (`espaco_resdat_das_isos.py`). As pastas só têm
RES.DAT, first.dat, envpsp.dat e `relatorio_construcao.json`: nenhum script, nenhum arquivo de tradução e nenhum PNG de candidata.

* **Removidas (4, sem conteúdo único):**
  * `saida_base_jp`: RES.DAT = o da entrega D1; envpsp = entrega;
  * `saida_sem_en`: RES.DAT/first.dat = os da `Oreimo_Disco1_PTBR_TESTE_sem_ingles.iso`; envpsp = entrega;
  * `saida_inspecao`: = `Oreimo_D2_cand_insp_CKUR0018A.iso`; envpsp = `V4_TESTE.iso`;
  * `saida_d2`: = `Oreimo_Disco2_PTBR_TESTE_04.iso`; envpsp = `V4_TESTE.iso`.

  **Consequência para a camada 4:** essas ISOs passam a ser a única cópia desses RES.DAT (além da entrega, que é protegida).
* **Mantidas (11; economia não realizada, 2,09 GiB):**
  * `saida21`, `saida20`, `saida_semnum`, `saida_D/E/F/G_*` e `saida_img`: de 494 a 686 gráficos e 83 OBJ de outubro que não existem
    em nenhum outro lugar (versões antigas de balões, cut-ins e interface do D1, estados antigos do texto). O
    `historico_icones.py` guarda só parte disso;
  * `saida_exp`: 289 OBJ únicos;
  * `saida_inspecao_d2`: um `map.dat` único;
  * `saida_inspecao_f7`: um `seekmap` único.

  Não são "comprovadamente regeneráveis", e por isso ficaram.
* **`__pycache__`:** 685 pastas dentro de `build/` (venvs, raízes de fase). O Python as recria. As de `ferramentas/`, `traducao/`,
  `backups/` e `oreimo-es-main/` não foram tocadas.

## 3. Camada 2 — deduplicação

| item | n | cópia preservada | como ficou o caminho |
|---|---|---|---|
| `build/iso_teste/Oreimo_Disco1_PTBR_TESTE_base_jp_fonte_aprovada.iso` (sha256 7cfecbde…) | 1 | `entrega/Oreimo_Disco1_PTBR.iso` (mesmo sha256) | removida; só documentos a citavam, nenhum script |
| WAV do PPSSPP `NPJH50568_2026-10-26_00-59-41.wav` (a27b2d3a…) | 1 | `testes/gravacao/v52_BKIR_0103T_auto/` (mesmo sha256) | removido do perfil isolado; a evidência continua em `testes/` |
| `build/venv` das 7 raízes isoladas (1.761 arquivos cada, sem contar `__pycache__`) | 7 | `build/venv` | **link simbólico de pasta**: `…/raiz/build/venv/bin/python` continua funcionando (conferido: numpy, PIL e cv2 importam; `sys.prefix` continua sendo o da raiz). Os scripts da F14 que mandam rodar com `build/fase14/raiz/build/venv/bin/python` seguem válidos |
| `build/extraido/<disco>` das 7 raízes (11–15 arquivos cada) | 18 | `build/extraido/<disco>` | link simbólico de pasta |
| cópia da ISO JP D2 nas raízes fase10/11/13/14 (sha256 fbb0d374… = original) | 4 | `Ore no Imouto (Japan) Disc 2/` (original, regra 1) | link simbólico de pasta, **o mesmo padrão que `d1final`/`d1retomada` já usavam** para as ISOs do D1 |

* **Nenhum hardlink.** Antes de cada troca, todos os arquivos foram comparados por sha256 com a cópia preservada (conjunto de arquivos
  e links internos iguais). Depois de cada troca, o manifesto foi refeito através do link e conferiu.
* Cada raiz recebeu um `LEIA-ME_LINKS_07DEZ.md`: o que virou link, o aviso de que escrever por esses caminhos altera a cópia
  preservada e como voltar a ter a cópia física.
* **Novas dependências a respeitar:** `build/venv`, `build/extraido/` e as ISOs originais agora sustentam também as 7 raízes de fase.
  Não podem ser apagados nem alterados sem refazer as cópias físicas antes.

## 4. Validação depois da limpeza (sem build)

| conferência | resultado | evidência |
|---|---|---|
| md5 das 9 ISOs protegidas (4 originais, entrega, 22NOV_ap, F14, D1_candidata_retomada, V4_INTEG_TESTE) | **9/9 iguais** ao inventário de 06/12 | `VALIDACAO_ISOS_PROTEGIDAS.txt` |
| backups | C0 21/11: 6/6 pacotes SUCESSO; A6 e40a4218… OK; E2B: ferramentas (4) e 269 cenas conferem com o `SHA256_ANTES` | `VALIDACAO_POS_LIMPEZA.txt` |
| manifesto 22NOV_ap / A3 / envpsp D1 | 293772fa… / `PADRAO = "22NOV_ap"` / cf4f87fd… — inalterados | idem |
| 29 links novos | 29/29 resolvem | idem |
| venvs e caminhos das 7 raízes | venv OK nas 7; os caminhos existentes são os mesmos de antes (as raízes do D2 nunca tiveram ISOs do D1 e vice-versa) | `VALIDACAO_DEPENDENCIAS_RAIZES.txt` |
| pipeline oficial em memória (`ag11_validar_build_independente.py`) | 268/269 OBJ = F14 = 22NOV_ap; o diferente é `_AKYO_0000A` (os 18 blocos do tipo 104, esperado); envpsp = F14 | `VALIDACAO_EM_MEMORIA_OFICIAIS_POS_LIMPEZA.{json,log}` |
| testes da A3 | **32/32** | `testes_a3_pos_limpeza.log` |
| regressões gráficas (acabamento_contorno, anel_continuo, faixa_branca, fundo_bordas, residuo_verde) | **5/5 OK** | `teste_*_pos_limpeza.log` |
| `teste_quebra.py` | 73.916/73.916 | `teste_quebra_pos_limpeza.log` |
| `build/iso_teste/` | inalterado (nenhuma ISO criada) | — |
| **não executado** | `teste_roundtrip_disco1.py`: grava uma ISO temporária, e o Mike pediu que não houvesse build só para testar a limpeza | — |

## 5. Achado de dependência para a camada 4

`traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/testes_a3.py` (caso N4) usa a existência de
`build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso` para testar a recusa "já existe". Essa ISO **não pode sair** sem antes ajustar esse
teste. Registrado em `TABELA_ISOS`.

## 6. Ollama (reclassificado a pedido do Mike)

Não é cache descartável. É a ferramenta do projeto `ferramentas/tradutor_contextual/` (README de 06–07/11: TranslateGemma 12B como
tradutor e `qwen3:8b` como revisor experimental; benchmark de 50 falas; estratégia `en_pt_revisao_jp`), com resultados em
`build/tradutor_contextual/` (benchmark, `traducao_232`, testes reais). Classe: **ferramenta do projeto, preservar**. Sai da camada 4. Os
modelos e a ferramenta não foram tocados.
