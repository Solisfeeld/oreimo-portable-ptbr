# Auditoria de armazenamento e plano de otimização — 06–07/12/2026 — SÓ INVENTÁRIO E PLANO (nada apagado, movido, ligado ou compactado)

> **Atualização 07/12, 01h:** camadas **1 e 2 EXECUTADAS** com autorização do Mike (16,10 GiB recuperados; livre 4,85 → 20,95 GiB).
> Camada 1: só 0,86 dos 2,95 GiB, porque 11 pastas `saida_*` têm conteúdo único e ficaram. Camada 2: 15,23 GiB por links simbólicos de
> pasta e duas remoções de cópia exata. Relatório: `EXECUCAO_07DEZ/RELATORIO_EXECUCAO_CAMADAS_1_2.md`. **Camadas 3 e 4 NÃO autorizadas.**
> O Ollama foi reclassificado como ferramenta do projeto (preservar) e sai da camada 4. `Oreimo_Disco2_PTBR_TESTE_04.iso` é dependência do
> `testes_a3.py` (N4).

Pedido do Mike: `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_06DEZ_AUDITORIA_ESPACO.txt`. **Nenhuma limpeza será executada sem a
autorização específica do Mike, camada por camada.** Unidades: GiB = 2^30 bytes (os bytes exatos estão nos TSV).

Scripts (só leitura; gravam apenas nesta pasta): `../scripts/auditoria_espaco.py` (inventário, sha256 das duplicatas, md5 das ISOs,
pacotes), `../scripts/auditoria_espaco_isos.py` (tabela das ISOs), `../scripts/auditoria_espaco_camadas.py` (camadas sem dupla contagem).
As taxas de compactação foram medidas por `tar | zstd` em pipe, sem gravar arquivo.

| arquivo | conteúdo |
|---|---|
| `RESUMO.json` | totais, duplicatas por categoria e por diretório |
| `ARQUIVOS.tsv.gz` | os 285.265 arquivos: tamanho aparente, alocado, nlink, categoria, sha256 (quando comparado) |
| `DIRETORIOS.tsv` | aparente × alocado por diretório (níveis 1–3) |
| `MAIORES_50.tsv` | os 50 maiores arquivos |
| `DUPLICATAS.tsv.gz` | 24.708 grupos de conteúdo idêntico (sha256), com todos os caminhos |
| `ISOS.tsv`, `TABELA_ISOS.tsv/.md` | as 39 ISOs: md5, sha256 do C0 (21/11), finalidade, dependências, classe |
| `COMPACTADOS.tsv` | os 55 pacotes .tar/.tar.gz/.zip e quantos membros existem fora deles |
| `CATEGORIAS.tsv` | aparente/alocado/redundante por categoria |
| `CAMADAS.tsv`, `CAMADAS_ARQUIVOS.tsv.gz` | as 4 camadas do plano, arquivo a arquivo |

## 1. Inventário

* **Projeto:** 285.265 arquivos; **108,10 GiB aparentes, 108,68 GiB alocados** (a diferença de 0,58 GiB é o arredondamento em blocos de
  ~200 mil arquivos pequenos, sobretudo PNGs de captura). Nenhum hardlink; links simbólicos não seguidos (as raízes `d1final` e
  `d1retomada` apontam por link para as ISOs originais do D1, sem cópia).
* **Partição /home:** 139 GiB; **livre 4,40 GiB (4.721.848.320 bytes, 07/12 00h)**. O projeto ocupa ~78 % do disco.
* **Diretórios principais (alocado):** `build` 82,90 · `testes` 13,79 · `traducao` 2,72 · `backups` 2,37 · 4 ISOs originais 5,43 ·
  `entrega` 1,39 · `ferramentas` 0,04 · `oreimo-es-main` 0,03.
  `build`: `iso_teste` 19,3 · `ollama` 13,6 · `grafica` 12,9 · `d1final` 5,2 · `fase10/11/13/14` 5,0 cada · `d1retomada` 3,5 ·
  `ppsspp` 1,0 · `extraido` 1,0 · 16 pastas `saida*` 3,1 · `correcoes_mecanismos_17nov` 0,75 · `venv` 0,53 · `imagens` 0,50.
  `testes`: `visuais` 9,0 (372 execuções; 338 de outubro = D1) · `gravacao` 2,3 · `inspecao_*` 2,4.
* **50 maiores:** os 2 modelos do Ollama (7,55 + 4,87 GiB) e 48 ISOs/RES.DAT (`MAIORES_50.tsv`).
* **ISOs:** 39 arquivos, **54,3 GiB** (metade do projeto) — §4.
* **Temporários:** só 2 arquivos `.tmp/.bak/~` (desprezível); 1.682 `.log` (0,02 GiB); `__pycache__` 0,10 GiB.
* **Extrações intermediárias:** 295 arquivos em pastas `extraido` (5,58 GiB), dos quais 4,58 GiB são cópias idênticas nas raízes de fase;
  46 cópias de RES.DAT (8,73 GiB) entre extrações e saídas de build.
* **Ambientes e caches:** 8 venvs (4,11 GiB; 7 são cópias do `build/venv` dentro das raízes isoladas); Ollama 13,64 GiB.
* **Vídeos e capturas:** 104 vídeos (2,53 GiB: PMF extraídos em 10 cópias, AVIs do PPSSPP); 47 WAV (1,93 GiB); 224.429 imagens
  (18,36 GiB), 8,89 GiB delas em `testes/visuais`.
* **Duplicatas exatas (sha256, não por nome):** **30,16 GB (28,1 GiB) redundantes** em 24.708 grupos — imagens 10,1 GB, ISOs 7,5 GB,
  binários do jogo/extrações 5,3 GB, bibliotecas dos venvs 4,7 GB, vídeos 1,3 GB, textos/dados 1,2 GB.
* **Pacotes que duplicam conteúdo:** 55 pacotes (1,64 GiB); 34.144 dos 34.672 membros existem idênticos fora do pacote. O grosso é o
  backup C0 de 21/11 (`backups/C0_21nov/traducao.tar.gz`, 0,91 GiB), que é ponto de recuperação deliberado (deve ficar); os `.tar` de
  histórico do ORN149 (~0,3 GiB) repetem candidatas que também estão em pastas.

## 2. Classificação

| classe | o que entra | GiB (aprox.) | tratamento |
|---|---|---|---|
| essenciais e insubstituíveis | `traducao/` (cenas, sistema, documentos, auditorias), `ferramentas/`, documentos da raiz, `build/checkpoints/` (saves dos testes) | 2,8 | intocável |
| recursos definitivos aprovados | PNGs do manifesto 22NOV_ap (pastas de candidatas/definitivos, ex. ORN149 A27m4), `build/video_aprovado/`, fonte aprovada | dentro de `traducao/` e `build/` | intocável; hashes não mudam |
| referências originais | 4 ISOs originais, CSVs da raiz, `extrair_oreimo_gpda.py`, .zip, `oreimo-es-main/` | 5,5 | regra 1, intocável |
| histórico necessário | `_HISTORICO/`/`_historico/`, relatórios e evidências de fase, `testes/visuais` citados nos relatórios, `testes/gravacao` | ~13 | preservar; parte pode ser arquivada sem perda (camada 3) |
| backups de recuperação | `backups/C0_21nov` (21/11, somente leitura), backups das etapas em `PF/_HISTORICO/` | 1,1 + | preservar |
| reproduzíveis pelas ferramentas | `build/extraido` (isofs extrair), `build/saida*`, `build/imagens`, RES.DAT intermediários, venvs | ~10 | podem sair (camadas 1–2) |
| duplicatas exatas | cópias da ISO JP D2 nas raízes de fase, ISO de teste = entrega, venvs/extrações copiados, WAV/AVI copiados | 15,2 | camada 2 |
| ISOs de teste superadas | 25 ISOs (§4) | 34,7 | camada 4, só com decisão do Mike |
| temporários desnecessários | `__pycache__`, `.tmp` | 0,1 | camada 1 |
| candidatos à compactação sem perdas | capturas e gravações antigas (`testes/visuais`, `testes/inspecao_*`, `testes/gravacao`) | 14,1 | camada 3 |
| finalidade a investigar | `build/sondagem_ram`, `build/avisos_estudo`, `build/gravacao_t2`, `build/rec_*` (outubro, sem referência nos documentos); 19 AVI/WAV do PPSSPP sem cópia; Ollama | 15,0 | camada 4, depois da confirmação |

## 3. Imagens

* As rodadas gráficas em `traducao/` (candidatas, consolidações, folhas) somam **1,76 GiB**. Delas, 1,09 GiB têm cópia idêntica em outro
  lugar e 0,74 GiB repetem-se dentro de `traducao/` (4.051 grupos: candidata = consolidação = definitivo). Folhas e ampliações: 3.257
  arquivos, 0,68 GiB, só 0,15 GiB de folhas repetidas. **Ganho máximo ~1 GiB**, e exigiria trocar arquivos de histórico por links ou
  mudar caminhos citados em documentos — **não recomendado**: o ganho é pequeno diante do risco de quebrar referências.
* O volume grande de imagens está fora das rodadas: `testes/visuais` (8,89 GiB; 2,9 GiB repetidos dentro da própria pasta, quadros
  iguais de uma mesma execução) e cópias de `build/imagens` nas 7 raízes de fase (~0,58 GiB cada).
* **Recompressão PNG sem perdas não compensa:** com o Pillow (`optimize=True`), 120 capturas sorteadas ficaram **18,7 % maiores**,
  porque o PPSSPP já grava PNG bem compactado; `oxipng`/`optipng` não estão instalados (instalar é mudança de ambiente). Conferido
  que os pixels não mudam, mas **nenhum PNG foi regravado**. Também não proponho mudar RGBA→RGB: muda o hash de evidências.
* **O que funciona: pacotes `.tar.zst`** por execução de captura. O zstd com janela longa elimina os quadros repetidos: medido
  **55 %** de redução nas 14 execuções grandes amostradas (2,21 → 1,00 GB), **21 %** nas pequenas, **50 %** em `testes/gravacao`,
  `inspecao_grafica` e `inspecao_v4_f7` medidos inteiros (4,00 → 1,99 GB). Sem perdas: o pacote restaura os mesmos bytes; manifesto
  sha256 antes, verificação depois, e só então a pasta sai.
* Matrizes, máscaras, referências, originais e aprovados: **fora de qualquer compactação ou recompressão**.
* As ampliações e folhas que um script do projeto gera de novo poderiam ser apagadas, mas cada uma é evidência citada num relatório;
  a política (§6) evita gerá-las em excesso daqui em diante, sem apagar as existentes.

## 4. ISOs (tabela completa em `TABELA_ISOS.md`)

39 ISOs, 54,3 GiB. md5 de todas medido em 06/12; as 33 que já existiam em 21/11 têm sha256 no `backups/C0_21nov/ISOS.sha256`.

| grupo | ISOs | GiB | preservar? |
|---|---|---|---|
| originais JP/EN | 4 | 5,43 | sim (regra 1) |
| entrega D1 (md5 53eab298) | 1 | 1,39 | sim (intocável) |
| em uso: 22NOV_ap (teste do ORN149 pendente), F14 (base da 22NOV_ap; A3 e 3 scripts), D1_candidata_retomada (enumerar_pt.py, manifesto_texto.py, 119 correções não autorizadas), V4_INTEG_TESTE (`auditoria_bd_thelp01.py`, pendência E12) | 4 | 5,79 | sim, enquanto as dependências existirem |
| duplicatas exatas: 4 cópias da ISO JP D2 nas raízes fase10/11/13/14 (md5 1b774694 = original) e `Oreimo_Disco1_PTBR_TESTE_base_jp_fonte_aprovada.iso` (= entrega) | 5 | 6,97 | não: o conteúdo continua no original/na entrega |
| superadas: 5 `estavel_*` (D1 30–31/10, base EN), 9 `grafica/T_*` (13/11), `TESTE_04`, `V4_TESTE`, `CANDIDATA_TESTE`, `cand_insp_CKUR0018A` (D2, 04–08/11), `TESTE_sem_ingles`, `base_jp_fonte_aprovada_995c9a3e`, `D1_candidata_final`, F10, F11, F13, backup da entrega anterior do D1 (55305fb6) | 25 | 34,74 | decisão do Mike (camada 4); nenhuma é dependência de script; só documentos as citam |

Dependências conferidas por busca do nome em `ferramentas/`, `testes/*.py`, scripts e documentos de `traducao/` (fora de `_HISTORICO`).
ISO comprimida não compensa: amostras de 100 MB com zstd reduziram só 0–20 % (áudio e vídeo já comprimidos). Arquivar ISO = registrar
o hash e o comando que a gerou e removê-la, ou levá-la para mídia externa.

## 5. Plano de economia (cada arquivo conta numa só camada; nada executado)

| camada | itens | arquivos | GiB liberados | espaço temporário |
|---|---|---|---|---|
| **1 — conservadora** | 15 pastas `build/saida_*` experimentais (out–nov; regeneráveis por `construir.py --dir-saida`; `build/saida`, a padrão, fica) + `__pycache__` | 5.798 | **2,95** | nenhum |
| **2 — deduplicação** | ISO = entrega (1,39); 4 cópias da ISO JP D2 nas raízes de fase (5,58); extrações idênticas nas raízes (4,58); venvs idênticos nas raízes (3,52); 1 WAV do PPSSPP já copiado (0,16) | 12.120 | **15,23** | nenhum |
| **3 — arquivamento sem perdas** (`.tar.zst` + manifesto sha256, uma pasta por vez) | `testes/visuais` (9,11 GiB → ganho estimado 3,33), `testes/inspecao_*` e `testes/gravacao` (4,67 → 2,34) | 102.902 | **≈ 5,7** (estimativa por amostragem) | até ~0,3 GiB por vez (a maior execução) |
| **4 — ampla (decisão do Mike)** | 25 ISOs superadas (34,74); modelos do Ollama (13,64); 19 AVI/WAV do PPSSPP sem cópia (0,87; 4 citados em documentos); 4 pastas de estudo de outubro (0,47) | 239 | **49,73** | nenhum |
| **total** | | | **≈ 73,6 GiB** | |

Detalhes e condições:

* **Camada 1.** Antes: rodar `ferramentas/historico_icones.py` (acumulativo; lê os RES.DAT de `build/saida*`) para garantir que
  nenhuma versão de gráfico se perca do histórico. Nenhum script lê essas pastas por padrão (só aparecem como exemplo de uso em 2 docstrings).
* **Camada 2.** As raízes de fase ficam completas em texto (scripts, cenas, relatórios, ISO da fase). Para reproduzir uma fase,
  recria-se a cópia da ISO JP, o `extraido` (`isofs.py extrair`) e o venv (cópia de `build/venv`). Os comandos ficam num LEIA-ME dentro de
  cada raiz. Alternativa a remover: hardlink para o original (mesmo inode, mesmo caminho), que **o Mike proibiu nesta etapa** e que tem
  risco: uma escrita acidental na cópia alteraria o original. **Recomendo remover, não ligar.**
* **Camada 3.** Para cada pasta, nesta ordem: gerar o manifesto sha256; empacotar; testar o pacote (`zstd -t` e listar); restaurar numa
  pasta temporária e comparar com o manifesto; só então remover a pasta. Os documentos que citam caminhos de captura passam a valer
  para o pacote, e um índice `testes/visuais/ARQUIVADOS.tsv` registra a correspondência. Começar pelas execuções de outubro (D1 entregue).
* **Camada 4.** Uma ISO por vez, com a confirmação do Mike: o hash fica registrado (`TABELA_ISOS.tsv`). Reprodutibilidade: as das raízes
  de fase (F10, F11, F13, D1_candidata_final) podem ser refeitas pela própria raiz; as de outubro e 13/11 não, com as ferramentas atuais.
  Ollama: `ollama_local.sh remover <modelo>` (ou apagar `build/ollama/models`); voltar a usar exige baixar de novo, cerca de 13 GiB.
  AVIs/WAVs do PPSSPP: 4 são citados (s15–s18 e outubro); proponho copiar esses 4 para a pasta da evidência antes de limpar.
* **Ordem sugerida:** 1 → 2 → (a ISO de teste do D2 pós-A6 já cabe com folga) → 3 → 4 caso a caso. Só as camadas 1 e 2 liberam
  18,2 GiB, sem perder nenhum conteúdo único.

## 6. Política de armazenamento (proposta para tornar permanente)

1. **Sem cópias idênticas.** Uma raiz isolada nova não copia ISO original, `extraido` nem venv. Usa link simbólico só de leitura para a
   ISO original (como já fazem `d1final`/`d1retomada`) e o `build/venv` do projeto. A cópia física só entra quando a fase precisa alterar o
   arquivo, e com justificativa no LEIA-ME.
2. **Reaproveitar referências.** Recorte JP, capturas de referência e moldes são gravados uma vez, numa pasta de referência, e citados
   por caminho + sha256. Candidatas novas não recopiam a referência.
3. **Folhas úteis.** Uma folha por decisão (antes/depois na escala do jogo + uma ampliada). Folhas intermediárias de rodadas descartadas
   não são gravadas: o script e os parâmetros que as geram ficam registrados.
4. **Scripts reproduzem os intermediários.** Toda imagem intermediária (ampliações, máscaras derivadas, simulações) tem o script e o
   comando registrados. O que é reproduzível não vai para `_HISTORICO` como arquivo.
5. **ISOs de teste agrupadas.** Uma ISO de teste reúne um lote de correções. Ajuste pequeno é conferido por ISO de inspeção ou validação em
   memória. Ao criar uma ISO nova do mesmo disco, a anterior entra na lista de remoção com hash e comando registrados, e sai com a
   autorização do Mike. A pasta `build/iso_teste/` mantém no máximo a vigente de cada disco, mais as que têm dependência declarada.
6. **Temporários identificados.** Trabalho descartável vai para `build/_tmp_<data>_<assunto>/` e é apagado no fim da etapa (a lista entra no
   checkpoint). Gravações do PPSSPP saem da pasta VIDEO/AUDIO do perfil isolado logo após a sessão: as citadas vão para a pasta da
   evidência, e as outras entram na lista de remoção.
7. **Dependências registradas.** Toda ISO, raiz isolada e pasta grande tem no LEIA-ME: finalidade, quem depende dela (scripts e
   documentos), como reproduzi-la e quando pode sair. Esta auditoria (`TABELA_ISOS.tsv`) é a base inicial, refeita com os mesmos scripts.
8. **Backups suficientes.** Um backup por etapa que altera arquivos oficiais (tar.gz + sha256 em `PF/_HISTORICO/`), mais o ponto de
   recuperação C0. Sem backups encadeados do mesmo conteúdo: um backup novo que repete integralmente o anterior não é gravado (conferência
   por sha256).
9. **Continuidade entre contas e agentes.** Todo caminho citado em documento continua válido. O que for arquivado ou removido fica num
   índice (`ARQUIVADOS.tsv`: caminho antigo → pacote ou hash + comando de reprodução), e o checkpoint registra cada limpeza feita,
   com data e autorização. A qualidade da documentação e das auditorias não é reduzida para economizar espaço.

## 7. Restrições cumpridas nesta etapa

Nada foi apagado, movido, ligado, compactado definitivamente ou regravado. As medições de compactação usaram pipe, sem arquivo. A única
escrita foi esta pasta (`ESPACO_06DEZ/`, ~15 MB), os 3 scripts em `../scripts/` e os documentos de continuidade. As ISOs, os históricos,
os recursos aprovados, os caminhos usados por scripts e os arquivos pessoais fora do projeto não foram tocados.
