# Tradutor contextual JP → PT-BR (TSV/XLSX + MCP opcional)

Programa que lê planilhas TSV do projeto (ou de qualquer formato equivalente) e, para cada unidade
sem PT, monta um pedido com JP, falante, ouvinte, gêneros, contexto, falas vizinhas, terminologia e,
como versões secundárias, EN/ES. O pedido vai para um **mecanismo de tradução local real**
(Ollama + TranslateGemma 12B). A resposta só entra na coluna PT da linha certa depois de passar na
validação estrutural.

* Só biblioteca padrão do Python 3 (o XLSX também é gravado com `zipfile`).
* A planilha de entrada **nunca é gravada**: a saída é sempre outro arquivo.
* Sem tradução válida, a unidade fica **pendente**: PT vazio, linha intocada, motivo registrado no
  checkpoint. Não há texto substituto.
* Não há filtro editorial: nada é trocado por eufemismo nem suavizado, e o programa não reescreve a
  resposta. Ele só faz limpezas técnicas documentadas (§8) e recusa o que não é tradução.
* **Validação estrutural ≠ fidelidade.** Toda tradução sai como `AGUARDANDO REVISÃO`, para revisão
  humana contra o JP.

Todos os comandos abaixo foram executados nesta máquina em 06/11/2026.

---

## 1. Tecnologia e configuração ativa

| Componente | Escolha |
|---|---|
| Mecanismo | **Ollama 0.40.7** local (`build/ollama/`, sem sudo, sem systemd, sem `~/.ollama`) |
| Modelos | **`translategemma:12b`** (Google, Gemma 3, 8,1 GB, tradutor) e `qwen3:8b` (5,2 GB, só para o revisor da estratégia experimental; `ollama_local.sh remover qwen3:8b` libera o espaço) |
| Estratégia padrão | **`direta`** com a receita **`completo_sem_estilo`** (escolhida pelo benchmark, §12) |
| Estratégia experimental | `en_pt_revisao_jp`: rascunho EN→PT (TranslateGemma) + revisão pelo JP (`qwen3:8b`, 5,2 GB) — **inferior nos testes** (§15) |
| Servidor | flash attention + cache KV `q8_0` + cache de prompt desligado (`LLAMA_ARG_CACHE_RAM=0`, `LLAMA_ARG_CTX_CHECKPOINTS=1`), `num_ctx` 4096, temperatura 0, seed 42 |
| Execução | RTX 2060 6 GB: 22 das 49 camadas na GPU, o resto na CPU |
| Programa | `tradutor.py` (terminal) e `tc/mcp_servidor.py` (MCP, opcional) |

Hardware: i7-10750H (12 threads), 14 GiB de RAM + 4 GiB de swap, RTX 2060 Mobile 6 GB (driver 580,
CUDA 13). Espaço ocupado por `build/ollama/`: 8,8 GB.

## 2. Pesquisa de soluções (fase 1)

| Opção | JA → PT-BR | Contexto | Glossário | Local | Custo | Situação |
|---|---|---|---|---|---|---|
| **DeepL API** ([docs](https://developers.deepl.com/docs/api-reference/translate)) | sim | campo `context` | os pares de glossário da documentação consultada não incluem português | não | pago | adaptador `deepl`, **não testado** (sem chave) |
| **DeepL MCP** ([repo](https://github.com/DeepLcom/deepl-mcp-server)) | sim | `context` | `glossaryId` | não | o da API | pronto, mas quem dirige é o Claude, não um lote independente |
| **LibreTranslate/Argos** ([docs](https://argos-translate.readthedocs.io/en/stable/)) | via inglês | não | não | sim | grátis | adaptador `libretranslate`, **não testado** |
| **Ollama + TranslateGemma** ([modelo](https://ollama.com/library/translategemma)) | sim | no prompt | no prompt | **sim** | grátis | **escolhido e testado** |

O `translategemma:4b` foi testado e removido: descartava `<fN>`, `【】` e `♪`. Para reinstalar:
`./ollama_local.sh baixar translategemma:4b`.

## 3. Fase 2: problemas encontrados, causas e mudanças

| Problema observado | Causa técnica identificada | Mudança implementada |
|---|---|---|
| 「我が」→"nosso", 「狭間」→"vale", 「口だけは達者」→"finja ser habilidosa" (vindos do EN) | o EN entrava **antes** do JP, como "referência auxiliar", com o nome do falante (`Kuroneko「…＿…」`) | EN/ES vão **depois** de todo o contexto, como "versões de outros tradutores, só para conferir a leitura; contêm erros; siga o JP"; limpeza de `Nome「」` e `＿` |
| "NÃO DISPONÍVEL" usado como referência ES | o valor não era reconhecido como ausente | `NÃO DISPONÍVEL`/`NÃO DETERMINADO` contam como ausentes |
| Ruído no pedido ("resumo: cena ainda não lida", "({'俺': 8})", "pelo texto EN") | colunas de controle interno do `humana_disco2` eram enviadas | essas colunas e trechos saem do pedido; as falas vizinhas das colunas `contexto_antes/depois` entram **sem PT** |
| Estilo da Kiririn não chegava | o GLOSSARIO tem "Kirino", e Kiririn é a persona | apelidos na config (`estilos_apelidos`: Kiririn→Kirino, Kuronyan→Kuroneko) |
| A nota "como o personagem fala" fez o modelo **inserir** bordões ("Esta humilde pessoa está aqui") | o TranslateGemma tratou o estilo como conteúdo | receita padrão **sem** essa nota (`completo_sem_estilo`) |
| 118 de 323 linhas do glossário nunca eram usadas | chaves com anotações (`(título da série)`, `A / B`, `〜`, `**`) | leitura normalizada (§6); 292 termos utilizáveis; o arquivo não é alterado |
| Rubi de pronúncia confundia o modelo (`稀人（まれびと）`) | toda leitura era enviada | furigana só em hiragana → envia só a base; leitura em katakana (glosa) continua |
| Bloco de escala na palavra errada | o modelo reposicionava as tags | bloco alinhado à frase é **traduzido sozinho** (associação garantida); se o modelo repetir num segmento o texto de outro, a unidade fica pendente |
| Eco `subordinado (subordinado)`, `ｎａ――` | respostas malformadas não reconhecidas | validação rejeita eco entre parênteses e letras de largura total |
| `conhecê-lo(a)` | instrução fraca para ouvinte indeterminado | instrução de construção neutra natural ("É um prazer"); validação avisa `o(a)` |
| 30–80 s por fala | o `llama-server` guardava até 32 *checkpoints* de ~131 MiB e até 8 GB de cache de prompt na RAM → swap | limites no servidor local (§10): RSS máx. 11,8 → 7,9 GB; 7,9 s/fala |
| Sinais de sentido misturados aos estruturais | um só campo `avisos` | verificador linguístico separado (`verificacao`, "VERIFICAR SENTIDO" nas observações) |

## 4. Instalação (já feita nesta máquina)

```bash
cd /home/mike/Documentos/Oreimo
mkdir -p build/ollama && cd build/ollama
curl -L -o o.tar.zst https://github.com/ollama/ollama/releases/download/v0.40.7/ollama-linux-amd64.tar.zst
zstd -dc o.tar.zst | tar -x --exclude='lib/ollama/cuda_v12*' && rm o.tar.zst
cd ../..
ferramentas/tradutor_contextual/ollama_local.sh iniciar
ferramentas/tradutor_contextual/ollama_local.sh baixar translategemma:12b
```

## 5. Executar o modelo local

```bash
ferramentas/tradutor_contextual/ollama_local.sh iniciar | parar | estado | modelos
```

O servidor escuta só em `127.0.0.1:11434`, guarda os modelos em `build/ollama/models` e carrega um
modelo por vez. Ele **não sobe sozinho** depois de reiniciar o computador. Os parâmetros do §1 valem só
para este servidor (nada global é alterado); para mudá-los, use variáveis de ambiente no `iniciar`, por
exemplo `LLAMA_ARG_CACHE_RAM=8192 ./ollama_local.sh iniciar`.

## 6. Glossário

`config/oreimo.json` carrega, só para leitura: `traducao/disco2/humana/glossario_consolidado.tsv`
(prioridade no PT), `personagens.tsv` (acrescenta gênero), `relacoes.tsv` (relação falante × ouvinte) e
as tabelas de estilo do `GLOSSARIO.md`.

* **Seleção:** entram no pedido só os termos cujo JP aparece **na própria unidade**, do mais longo ao
  mais curto, sem repetir subtermos (máx. 20). O glossário inteiro nunca é enviado.
* **Leitura normalizada** (a mesma para qualquer glossário):
  - linhas que são regra de estilo (sem japonês na chave) ou têm referência de cena (`@`) são ignoradas;
  - `(…)` e textos em português na chave viram nota;
  - `**`, `` ` `` e `[provisório]` saem do PT; "provisório" fica registrado na nota;
  - `A / B` é pareado com o PT quando o número de alternativas bate;
  - `〜` vira um trecho variável;
  - o mesmo termo com outro sentido vira "outro sentido: …" na nota, para o contexto decidir.
* **Sem substituição cega.** O programa não troca palavras. Se o termo não aparece no PT, isso vira
  aviso para a revisão (pode ter virado pronome).
* **Conflito encontrado:** o glossário traz o título da série em PT **provisório**
  ("Não tem como minha irmã ser tão fofa assim"), mas a tradução humana do prólogo manteve o título
  romanizado. Com o termo no pedido, o modelo misturou as duas formas. A decisão é do projeto.

Ver os termos selecionados para uma unidade:
`tradutor.py inspecionar ARQ.tsv --mostrar-pedido 'CENA|IDX'`.

## 7. Contexto: o que chega ao modelo

As receitas (`--receita`, ou `receita` na config) definem o que entra no pedido:

| Receita | JP | falante/ouvinte/gênero | estilo do personagem | nota de cena + vizinhas (JP) | glossário | EN/ES |
|---|---|---|---|---|---|---|
| `v1` | ✓ | ✓ | ✓ | ✓ (com ruído) | ✓ (chaves exatas) | antes de tudo |
| `jp` | ✓ | – | – | – | – | – |
| `pers` | ✓ | ✓ | ✓ | ✓ | – | – |
| `pers_glos` | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| `completo` | ✓ | ✓ | ✓ | ✓ | ✓ | depois, como versões não confiáveis |
| **`completo_sem_estilo`** (padrão) | ✓ | ✓ | – | ✓ | ✓ | depois, como versões não confiáveis |

As colunas vêm do perfil detectado pelo cabeçalho:

| Perfil | Arquivo real | Editáveis |
|---|---|---|
| `final_pendente` | `TRADUCAO_FINAL_PENDENTE.tsv` | `pt`, `estado`, `observacoes` |
| `humana_d2` | `pendentes.tsv` e lotes iguais | `pt`, `estado`, `observacoes` |
| `revisao_d2` | `auditoria_fidelidade_revisao.tsv` (proposta a partir de `pt_atual`) | `pt`, `estado`, `observacoes` |
| `auditoria_d1` | Disco 1 `auditoria_fidelidade/ocorrencias.tsv` (proposta em `PT_CORRIGIDO`) | `PT_CORRIGIDO`, `ESTADO` |

Outros formatos: copie `config/perfil_exemplo.json`. Para falante e ouvinte, o programa entende:
`Nome (FEMININO) — fala`, vários ouvintes (plural; grupo misto → masculino plural), `NÃO DETERMINADO`
(o modelo é instruído a não identificar a pessoa e a usar uma construção neutra natural) e
`NÃO SE APLICA (narração)`. `--cenas traducao/discoN/cenas` acrescenta as falas consecutivas reais
**com o PT já existente das vizinhas**. Por isso não use `--cenas` no benchmark: a resposta vazaria.

Ver o pedido exato de uma unidade:

```bash
python3 ferramentas/tradutor_contextual/tradutor.py inspecionar ARQ.tsv --mostrar-pedido 'CENA|IDX' [--receita jp]
```

## 8. Códigos especiais e validação estrutural

| JP | Enviado ao modelo | Exigido no PT |
|---|---|---|
| `｛N：texto｝` | `<fN>texto</fN>` | mesma sequência de N, mesma ordem, balanceada, nenhum bloco vazio |
| `① ♪ 【 】` | literal | mesma quantidade |
| `《base：leitura》` | base (furigana) ou `base（glosa）` (katakana) | nenhum `《》` |
| `＿` | removido | opcional; o programa não insere `＿` nem `¶` |

Estratégia para os blocos de fonte (`--blocos`):

| Situação | O que o programa faz |
|---|---|
| a fala inteira dentro de um bloco | traduz o interior e recoloca o bloco |
| `segmentar` (padrão): todo bloco coincide com um limite de frase | cada bloco e cada trecho fora dele são traduzidos separadamente, com a linha inteira só como contexto, e montados de volta; se um segmento repete a tradução de outro, a unidade fica pendente |
| bloco no meio da frase | tags `<fN>` no texto; a quantidade e a ordem são conferidas, mas **a palavra envolvida não é garantida** |
| `--verificar bloco` (opcional, chamadas extras) | traduz o interior de cada bloco sozinho e sinaliza quando o trecho envolvido no PT não compartilha nenhuma palavra com essa tradução isolada |

Se a 1ª resposta for rejeitada, há uma 2ª tentativa que informa o erro ao modelo; depois disso a unidade
fica pendente.

**Rejeitado** (não entra na planilha):
- resposta vazia;
- japonês restante, letras de largura total;
- eco entre parênteses;
- rótulos do pedido na resposta;
- cópia do EN, resposta em inglês, ou recusa/comentário em vez de tradução;
- códigos perdidos, trocados ou desbalanceados, ou `「」`, `《》`, TAB.

**Limpeza mínima** (registrada como aviso):
- aspas ou `「」` em volta da resposta inteira;
- prefixo `Tradução:`;
- quebras de linha juntadas em uma;
- `＿`/`¶` inseridos pelo modelo, removidos;
- `♪`/`①` finais recolocados;
- `【】` em torno de um termo inequívoco do glossário.

## 9. Validação: estrutura × sentido

| | Validação **estrutural** (`avisos` / erros) | Verificação **linguística** (`verificacao`) |
|---|---|---|
| O que é | ids, ordem, colunas intocadas, códigos, malformação; tamanho (possível omissão/acréscimo); termo do glossário ausente; caixas do jogo | sinais heurísticos: pergunta virou afirmação, negação sumiu, exclamação sumiu, fala casual no JP sem marca coloquial no PT; `--verificar bloco` |
| Efeito | erro = unidade rejeitada; aviso = vai para observações | nunca rejeita; vai para observações como "VERIFICAR SENTIDO" e para o relatório (`com_sinal_linguistico`) |
| Eficácia medida (§12) | 0 erro de código aceito na receita padrão | **baixa**: dos 15 problemas confirmados na receita padrão, só 2 tinham sinal, e houve 4 sinais em unidades sem problema |

```bash
python3 $T validar --saida SAIDA.tsv --caixas-oreimo        # estrutura + avisos de caixa
python3 $T mostrar --saida SAIDA.tsv --estado traduzida     # JP / EN / PT / avisos / VERIFICAR SENTIDO
python3 -B ferramentas/humana_disco2.py validar SAIDA.tsv --provisorias   # validador oficial (Disco 2)
```

Uma unidade sem sinal **não** está confirmada como fiel. A fidelidade continua dependendo de revisão
humana (§13).

## 10. Desempenho e memória (medido)

| Situação | s/fala | RSS do llama-server | RAM disponível mín. |
|---|---|---|---|
| servidor antigo após horas de uso (v1, 50 falas) | 38,3 (30–85) | 11,7 GB | 2,7 GB (swap 4/4 GB) |
| reiniciado, padrões | 8,9 | 11,1 GB | 6,8 GB |
| + flash attention + KV q8_0 | 7,9 | 10,1 GB | 8,7 GB |
| + `num_ctx` 2048 | 7,1 | 10,1 GB | 8,8 GB (não adotado: arrisca truncar pedidos longos) |
| **+ cache de prompt e checkpoints limitados (atual), 30 falas** | **7,9 (mediana 6,6)** | **7,9 GB** | **10,2 GB** |

* Com os limites atuais, 27 de 30 traduções saíram **idênticas** às da execução sem limites. As outras
  3 variaram: o servidor não é determinístico bit a bit quando o estado de cache muda, mesmo com
  temperatura 0. O sentido não melhorou nem piorou de forma sistemática.
* **Limite real do hardware:** 6 GB de VRAM comportam 22/49 camadas; o resto roda na CPU. Uma fala com
  a receita padrão (~720 tokens de pedido) leva 6–10 s. As 232 pendências do Disco 2 levariam ~35–45 min
  com a RAM livre. Navegadores e o VS Code abertos disputam a RAM; se ficar lento,
  `ollama_local.sh parar && ollama_local.sh iniciar`.
* Uma tradução por vez (`OLLAMA_NUM_PARALLEL=1`); o modelo fica carregado 10 min após o último uso.

## 11. Processar lotes, interromper, retomar, MCP

```bash
cd /home/mike/Documentos/Oreimo
T=ferramentas/tradutor_contextual/tradutor.py
ferramentas/tradutor_contextual/ollama_local.sh iniciar
python3 $T provedores
python3 $T inspecionar ENTRADA.tsv
python3 $T amostra   ENTRADA.tsv --saida build/tradutor_contextual/LOTE/saida.tsv -n 5
python3 $T traduzir  ENTRADA.tsv --saida build/tradutor_contextual/LOTE/saida.tsv --caixas-oreimo [--limite N] [--chave 'CENA|IDX']
#  Ctrl+C a qualquer momento: o checkpoint e o TSV são gravados; a unidade em andamento é refeita depois
python3 $T retomar   --saida build/tradutor_contextual/LOTE/saida.tsv --caixas-oreimo
python3 $T progresso --saida build/tradutor_contextual/LOTE/saida.tsv
python3 $T validar   --saida build/tradutor_contextual/LOTE/saida.tsv --caixas-oreimo
python3 $T exportar  --saida build/tradutor_contextual/LOTE/saida.tsv --xlsx build/tradutor_contextual/LOTE/revisao.xlsx
```

Opções úteis: `--receita`, `--blocos segmentar|tags`, `--verificar heuristicas|bloco` (repetível),
`--refazer` (retraduz o que o programa já fez), `--repetir-pendentes` e, para a estratégia experimental (§15),
`--estrategia en_pt_revisao_jp`, `--revisao sempre|condicional` e `--revisor-modelo`.

Arquivos gerados ao lado da saída:
- `.checkpoint.jsonl`: diário com fsync a cada unidade, incluindo receita, campos enviados, tempo, tokens e parâmetros;
- `.trabalho.json`: parâmetros da execução;
- `.erros.jsonl`: respostas brutas rejeitadas;
- `.relatorio.json`: cobertura, pendências, avisos e sinais;
- `.backups/`: versões anteriores do TSV;
- `.lock`: trava contra duas execuções.

Linhas que já têm PT nunca são enviadas nem tocadas. Uma nova execução é idempotente.

**MCP** (só controle; quem traduz é o processo `tradutor.py` com o Ollama local). Ferramentas:
`estado`, `inspecionar`, `iniciar_lote` (aceita `estrategia`, `receita`, `revisao`), `parar`, `progresso`,
`resultados`, `validar`, `caminhos`.
Registro no Claude Code (**não executado**: altera a configuração do Claude Code, fora do projeto):

```bash
claude mcp add tradutor-contextual -- python3 /home/mike/Documentos/Oreimo/ferramentas/tradutor_contextual/tc/mcp_servidor.py
```

## 12. Benchmark de fidelidade

**50 unidades reais e neutras**:
- 12 do prólogo do Disco 2, onde estavam os erros conhecidos (referência `rev1`);
- 8 do Disco 2 com blocos de fonte (referência `rev1`);
- 30 do Disco 1 (referência **verificada**, `ST: ok`).

Elas cobrem narração, perguntas, negação, sarcasmo, insultos, falantes masculinos e femininos, ouvinte
conhecido e indeterminado, rubis, `【】`, `♪`, EN divergente e termos do glossário.

```bash
cd /home/mike/Documentos/Oreimo
B=ferramentas/tradutor_contextual/benchmark
python3 -B $B/montar_benchmark.py        # entrada.tsv (PT vazio, contexto sem PT nenhum) + referencia.tsv; falha se houver vazamento
python3 -B $B/rodar_benchmark.py --receitas v1 completo_sem_estilo --reiniciar   # tempo e memória em <receita>/recursos.json
python3 -B $B/rodar_benchmark.py --so-comparar v1 completo_sem_estilo            # comparacao.tsv lado a lado
python3 -B $B/avaliacoes.py && python3 -B $B/resumir_avaliacao.py                # avaliação registrada → resumo_avaliacao.md
```

Saídas em `build/tradutor_contextual/benchmark/`. A referência PT nunca entra no pedido. A **avaliação
de sentido não é automática**: foi feita pelo Claude (IA) lendo cada saída contra o JP, está registrada
em `benchmark/avaliacoes.py` com uma nota por unidade e **precisa ser conferida por um humano**. Palavras
diferentes das da referência não contam como erro.

Resultados (50 unidades por receita; "problemas" = unidades traduzidas com pelo menos um problema):

| Receita | traduzidas | sem problema | sentido | registro | omissão | acréscimo | termo | código | naturalidade | s/fala |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 (versão anterior) | 48 | 21 | 17 | 6 | 2 | 3 | 1 | 1 | 4 | 38,3¹ |
| jp | 49 | 14 | 18 | 9 | 2 | 6 | 9 | 1 | 4 | 5,3 |
| pers | 48 | 12 | 24 | 2 | 0 | 8 | 8 | 3 | 6 | 10,5 |
| pers_glos (glossário antigo) | 48 | 13 | 24 | 2 | 0 | 7 | 4 | 3 | 6 | 10,9 |
| completo (glossário antigo) | 48 | 29 | 11 | 3 | 1 | 2 | 2 | 1 | 5 | 10,8 |
| completo_r2 (glossário novo) | 45 | 26 | 10 | 3 | 0 | 2 | 1 | 0 | 8 | 14,7² |
| **completo_sem_estilo_r2 (padrão)** | 46 | **31** | **8** | 4 | 0 | 2 | 2 | **0** | 4 | 15,8² (mediana 8,1) |

¹ servidor sob pressão de memória. ² antes dos limites de cache; com eles, 7,9 s (§10).

Conclusões:
* **Tirar o EN piorou** (`jp`, `pers`): sem ele, o TranslateGemma erra nomes ("O gato preto", "Kurokone"),
  pessoa ("quarto **dele**" por 「アンタの部屋」) e gênero. O que reduz a contaminação é pôr o EN **depois**,
  rotulado como não confiável e com os dados limpos. Na receita padrão, 「狭間」, 「口だけは達者」, 「体よく」
  e 「中二」 saíram corretos.
* **Mais contexto não é sempre melhor**: a nota de estilo do personagem induziu bordões inventados.
* Diferenças de 2–3 erros entre receitas estão dentro da variação de uma execução de 50 falas (§10:
  3 de 30 falas mudam entre execuções idênticas). A melhora v1 → padrão (17 → 8 erros de sentido;
  21 → 31 falas sem problema) é maior que essa variação.
* Pendências subiram de 2 para 4: falas com gagueira/interjeição em blocos (190, 25, 107) e 【】 perdido
  são **recusadas** em vez de aceitas erradas. Teste dos 4 segmentados: sem a linha como contexto,
  os 4 foram aceitos, mas 3 com sentido errado; com a linha, 1 foi aceito (correto) e 3 ficaram
  pendentes. Ficou o modo com a linha.

## 13. Limitações que continuam

* **Erros de sentido persistem** (8 em 46 na receita padrão):
  - 「我が」 ainda vira "nosso";
  - 「喚く」 → "latindo" (erro do próprio modelo: aparece também sem EN);
  - "eles" para um grupo de garotas;
  - 「あるっちゃある」 perde a hesitação;
  - 「お邪魔しております」 → "Muito prazer";
  - "amigas da **minha** irmãzinha" (pessoa errada);
  - "conhecê-la" (gênero inventado) em uma das execuções.
* **Registro**: a Kiririn continua suavizada em 「っつーの」 ("Não se preocupe com essas coisinhas") e o
  「でござる」 da Saori se perde às vezes. O modelo não segue bem instruções de registro.
* **Blocos no meio da frase**: a quantidade e a ordem são garantidas; a palavra envolvida, não.
  Gagueiras com blocos tendem a ficar pendentes.
* **Verificador linguístico fraco**: só detecta parte dos problemas (§9). Não existe verificação
  automática confiável de acréscimos e omissões curtas, nem de pessoa ou gênero.
* **Não determinismo**: ~10 % das falas mudam entre execuções idênticas.
* **Recusas**: se o modelo responder outra coisa, a unidade fica pendente. O programa não contorna nada.
  Isso foi testado só com conteúdo neutro.
* Revisão humana obrigatória: pronomes, sujeitos ocultos, gênero, registro, piadas e honoríficos,
  conforme o CLAUDE.md, antes de qualquer `APROVADA` (o tradutor nunca marca `APROVADA`).

## 14. Testes

```bash
cd /home/mike/Documentos/Oreimo/ferramentas/tradutor_contextual
python3 -m unittest discover -s testes -p 'test_tradutor.py' -v     # 60 testes, provedor SIMULADO
python3 -m unittest discover -s testes -p 'test_real_ollama.py' -v  # 2 testes, Ollama REAL (pulados com aviso se indisponíveis)
```

Os simulados cobrem:
- leitura e gravação: TSV byte a byte, XLSX;
- códigos e blocos: segmentação, duplicação entre segmentos;
- perfis reais, pessoas e gêneros, referências ausentes ou "NÃO DISPONÍVEL";
- receitas e o que cada uma envia, rubi furigana × glosa;
- glossário normalizado (o arquivo real é conferido intacto);
- verificador linguístico, eco, largura total;
- falhas do provedor, interrupção e retomada, checkpoint truncado, adulteração da saída, MCP;
- estratégia `en_pt_revisao_jp` (14 testes): EN→PT, revisão que corrige erro herdado do EN, mudança sem
  justificativa verificável ignorada, citação inventada, EN "NÃO DISPONÍVEL" (fallback JP), ES ausente,
  gênero desconhecido, termos do glossário, códigos postos pela revisão (2ª tentativa) e códigos perdidos
  (pendente), falha no rascunho e na revisão, retomada entre etapas sem refazer rascunhos, colunas TSV
  intactas, resultado suspeito sinalizado, modo condicional, substituição só por palavra inteira, trocas
  de gênero de 3ª pessoa, honoríficos e "registro" recusados.

Ponta a ponta real: benchmark (§12), lote sintético com interrupção e `retomar`, e lote real disparado
pelo MCP.

## 15. Estratégia experimental `en_pt_revisao_jp` (fase 3, 07/11/2026)

### Como funciona

| Etapa | Quem faz | O que recebe | O que sai |
|---|---|---|---|
| A. Rascunho | TranslateGemma 12B, modelo de prompt oficial **inglês→PT-BR** | EN limpo, falante/ouvinte/gênero, relação, nota de cena, termos | 1ª versão em PT (sem códigos) |
| — sem EN válido (`NÃO DISPONÍVEL`, vazio) | fallback explícito: estratégia direta (JP→PT) com a receita padrão | | rascunho com `base = jp` |
| B–C. Conferência | `qwen3:8b` (revisor; configurável em `config/oreimo.json` → `revisor`), saída JSON estruturada | JP (códigos protegidos uma única vez como `<fN>`), rascunho, EN, ES ("pode estar errado; nunca decidir por maioria"), pessoas, vizinhas (JP), termos (provisórios marcados) | lista de problemas: `tipo` (lista fechada), `trecho_jp`, `trecho_pt`, `correcao` |
| D. Final | **o programa**, não o modelo | cada correção | o rascunho com as substituições aceitas |

Por que o EN é a base: traduzir uma frase inglesa compreensível para PT tende a ser mais fácil para o
modelo. O JP é a autoridade: o revisor só pode corrigir apontando o trecho do JP. O ES é apoio para
ambiguidade, rotulado como possivelmente errado.

Uma correção só é aplicada se:
- o `trecho_jp` existe no JP e é curto (aponta o problema, não a linha inteira);
- o `trecho_pt` aparece **uma vez, como palavra inteira**, no rascunho;
- a correção é curta (correção pontual, não reescrita);
- não troca o gênero de uma 3ª pessoa nem de alguém sem gênero confirmado (vira sinal "conferir");
- não remove termo do glossário nem honorífico (`-shi`→`-san` é recusado);
- se é do tipo "registro", deixa o PT **mais coloquial** quando o JP é casual.

Depois disso o texto passa pela mesma validação estrutural (códigos, japonês restante etc.). Se faltarem
códigos, há uma 2ª tentativa; se ainda faltarem, a unidade fica pendente. Uma falha em qualquer etapa
também deixa a unidade pendente, com o PT vazio.

As etapas são processadas por blocos (`lote_etapas`, padrão 25): primeiro todos os rascunhos, depois todas
as revisões. Os dois modelos não cabem juntos nos 6 GB de VRAM, e assim o modelo é trocado por bloco, não
por fala. Os rascunhos ficam em `SAIDA.etapas.jsonl`, e `retomar` não os refaz (testado: interrupção na
revisão; os 11 rascunhos foram reaproveitados). Cada registro do checkpoint guarda `etapas`: rascunho,
base, problemas aceitos e descartados (com o motivo), se mudou e a similaridade.

```bash
# estratégia experimental
python3 $T traduzir ENTRADA.tsv --saida build/tradutor_contextual/LOTE/saida.tsv --estrategia en_pt_revisao_jp [--revisao condicional]
python3 $T mostrar  --saida build/tradutor_contextual/LOTE/saida.tsv          # rascunho, revisão, correções aplicadas
python3 -B ferramentas/tradutor_contextual/benchmark/diagnostico.py <pasta da execução>   # diagnostico.tsv
# voltar à configuração recomendada: omitir --estrategia (padrão "direta" na config)
```

### Resultados (avaliação feita pelo Claude, IA, contra o JP — conferir; detalhes em `benchmark/avaliacoes_fase3.py`)

**1. O TranslateGemma como revisor** (sonda com 3 erros conhecidos + 1 frase correta): manteve
「我が」→"nosso", **piorou** 「稀人」 e não corrigiu o registro. Ele retraduz em vez de revisar, e foi
descartado como revisor.

**2. `qwen3:8b` como revisor, 14 falas com erros conhecidos (mesmos rascunhos):**

| Variante | corrigidos | parciais | estragados | não corrigidos | mantidos corretos | pendentes | s/fala |
|---|---|---|---|---|---|---|---|
| reescrita livre, sem raciocínio | 0 | 0 | 3 | 7 | 4 | 0 | 25 |
| reescrita livre, com raciocínio | 2 | 1 | 4 | 4 | 2 | 1 | 93 |
| correções pontuais, sem raciocínio | 1 | 0 | 2 | 5 | 6 | 0 | 15 |
| correções pontuais, com raciocínio | 1 | 0 | 4 | 3 | 5 | 1 | 125 |

Os acertos são locais ("**meu** mundo", "Prazer em te conhecer"). Os estragos vêm de reescrever a frase
("Peço desculpas por ter intrudido"), de trocar o gênero de uma 3ª pessoa (Kuroneko virou "um cara") e de
gramática quebrada ("aos minha pés").

**3. Benchmark completo (50 falas reais, mesma entrada da fase 2), A × B:**

| | **A: direta `completo_sem_estilo`** | B: `en_pt_revisao_jp` (pontual, sem raciocínio) |
|---|---|---|
| traduzidas / pendentes | 46 / 4 | 45 / 5 |
| unidades com algum problema | **15** | 20 |
| erros de sentido | **8** | 12 |
| rascunhos EN→PT com problema | — | 23 (muitos erros herdados do EN: 「狭間」→"vale", 「口だけは達者」→"finja ser habilidoso", 「邪気眼電波女」→"garota maliciosa e delirante") |
| efeito da revisão | — | **0 corrigidos**, 1 parcial, **4 estragados**, 15 não corrigidos, 25 corretos mantidos |
| s/fala | **≈8** (§10) | 14,1 (duas etapas) |
| RSS do servidor | 7,9 GB | 8,1 GB |

**4. Teste controlado** (EN **errado de propósito** em 10 falas reais neutras: possessivo, sujeito,
negação, destinatário, plural, coloquial suavizado, acréscimo, termo, imperativo, ambiguidade que o ES
resolve):
- B corrigiu **0 de 10** e ainda embaralhou 4 ("Por que eu está me chutando").
- A, que lê o JP primeiro, acertou **4** (plural, acréscimo ignorado, destinatário, 「人間風情」) e **2 em
  parte**.

### Conclusão

Nos testes, a estratégia nova é **inferior** à direta. Ela importa os erros do EN para o rascunho, e o revisor
de 8B que cabe nesta máquina não os desfaz: com qualquer variante, estraga tanto quanto conserta. Por isso o
padrão continua `direta` + `completo_sem_estilo`, e `en_pt_revisao_jp` fica disponível só como experimento.

Ela pode valer a pena com um revisor mais forte, configurado em `revisor` (um modelo maior de instrução
com bom japonês, local ou externo). Isso precisa de mais RAM/VRAM ou de um serviço pago, e o benchmark e o
teste controlado devem ser rodados de novo antes de mudar o padrão:

```bash
python3 -B ferramentas/tradutor_contextual/benchmark/rodar_benchmark.py --receitas completo_sem_estilo --estrategia en_pt_revisao_jp --sufixo _X --reiniciar
python3 -B ferramentas/tradutor_contextual/benchmark/montar_controle.py
python3 -B ferramentas/tradutor_contextual/benchmark/rodar_benchmark.py --receitas completo_sem_estilo --estrategia en_pt_revisao_jp --entrada build/tradutor_contextual/benchmark/controle_en/entrada.tsv --sufixo _controleX
```

O modo `--revisao condicional` (revisar só quando houver sinal, código ou termo ausente) existe e está testado,
mas **não foi medido**: como a revisão sempre ativa não melhorou o resultado, revisar menos não o melhoraria.
