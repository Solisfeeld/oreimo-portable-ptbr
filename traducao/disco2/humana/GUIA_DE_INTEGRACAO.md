# Guia de tradução e integração — Disco 2 (Oreimo Portable PT-BR)

Este guia explica, do começo ao fim, como traduzir as unidades pendentes do Disco 2, revisá-las, integrá-las aos
arquivos do projeto e reconstruir a ISO de teste. Todos os comandos abaixo existem no projeto e foram executados em
04/11/2026. Rode tudo a partir da raiz do projeto (`/home/mike/Documentos/Oreimo`).

> Regra de ouro: **nada entra no jogo sem a aprovação do Mike.** Tradução provisória fica só nas planilhas de revisão
> (`traducao/disco2/revisao_humana/`). O importador só aceita linhas com estado `APROVADA`.

---

## 0. Mapa dos arquivos

| arquivo / pasta | para que serve | editar? |
|---|---|---|
| `traducao/disco2/revisao_humana/<CENA>.tsv` | **planilha de trabalho**, uma por cena (241 cenas) | sim: só `pt`, `estado`, `observacoes` |
| `traducao/disco2/humana/pendentes.tsv` | índice consolidado de todas as unidades sem PT (gerado) | não (regenerado) |
| `traducao/disco2/humana/reservadas.tsv` | unidades que o Claude não traduz: motivo, JP, EN, ES, falante, ouvinte (com gênero) e contexto (§B.5) | não |
| `traducao/disco2/humana/auditoria_fidelidade.tsv` | traduções preservadas, não aprovadas, para conferência externa (§B.6) | não |
| `traducao/disco2/cenas/<CENA>.txt` | arquivos de cena **definitivos** (o que vai para a ISO) | não à mão: só pelo importador |
| `traducao/disco2/lotes_revisao/*.py` | lotes que geraram as provisórias (histórico) | não |
| `ferramentas/humana_disco2.py` | gerar, validar e importar planilhas | — |
| `testes/teste_humana_disco2.py` | teste automático do importador (12 verificações) | — |
| `GLOSSARIO.md`, `traducao/nomes.tsv`, `traducao/disco2/nomes.tsv` | termos e nomes | consultar |
| `traducao/disco2/humana/INSTRUCOES_PARA_OUTRA_IA.md` | contexto e regras para quem traduz | consultar |

Não altere: as ISOs originais, `oreimo-es-main/`, os CSVs da raiz, `entrega/` (a ISO definitiva do Disco 1), os
arquivos de cena do Disco 1.

---

## A. Como localizar uma fala

Cada unidade tem uma chave estável **(cena, idx)**:

* **cena** = nome do script do jogo, ex. `_DSAO_0060B` (o prefixo diz a rota: `_BKIR` Kirino, `_CKUR` Kuroneko,
  `_DSAO` Saori, `_EMAN` Manami, `_FAYA` Ayase, `_GSEN` Sena, `_IYAM` irmãs da Kuroneko, `_JDAI` Daisuke,
  `_KIFK` Kanako, `_LTAM` Tamaki);
* **idx** = índice do bloco no script **japonês** (o `@N` do arquivo de cena). Não muda nunca.

Para ver uma unidade:

```bash
# na planilha de revisão (uma linha por unidade)
grep -P '^_DSAO_0060B\t56\t' traducao/disco2/revisao_humana/_DSAO_0060B.tsv
# no arquivo de cena (JP, EN, ES e o PT já integrado)
grep -n -A5 '^@56 ' traducao/disco2/cenas/_DSAO_0060B.txt
```

Colunas da planilha (UTF-8, separadas por tabulação, uma linha por unidade):

| coluna | conteúdo |
|---|---|
| `cena`, `idx` | chave da unidade — **não editar** |
| `tipo` | `fala`, `titulo` (título da cena) ou `aviso` (mensagem de sistema) |
| `locutor_jp`, `locutor_pt` | quem fala (vazio = narração); nome PT de `traducao/nomes.tsv` / `traducao/disco2/nomes.tsv` |
| `genero_locutor` | gênero de quem fala (de `humana/personagens.tsv`, só o confirmado pela obra); na narração, o do narrador da cena |
| `destinatario` | a quem a fala se dirige, quando há evidência; senão `NÃO DETERMINADO` |
| `genero_destinatario` | gênero do destinatário (mesma tabela); `NÃO DETERMINADO` se não houver base |
| `evidencia_destinatario` | por que: `vocativo no JP: 「京介」`, `provável: diálogo alternado só entre A e B (±4)`, `mais de dois locutores…`, `narração…`, `pensamento`, `Teatro…` |
| `relacao` | relação entre quem fala e o destinatário (`humana/relacoes.tsv`), ex. `irmãos…`, `melhores amigas…` |
| `personagens_cena` | todos os que falam na cena, com o gênero (quem não fala não aparece) |
| `situacao_cena` | rota; título da cena; narrador (e a evidência); resumo — só nas cenas lidas (`humana/resumos_cenas.tsv`), senão `cena ainda não lida` |
| `forma_enunciado` | narração, pensamento, pergunta/exclamação (pela pontuação), reação sem palavras, título, aviso; a intenção (provocação, brincadeira…) vem do contexto |
| `notas_linguisticas` | pronomes e tratamentos que aparecem no JP (1ª/2ª pessoa, さん/先輩/兄貴…, plural), sujeito omitido, partículas de registro feminino/masculino |
| `jp` | texto japonês original — **não editar** (o importador compara com o arquivo de cena) |
| `en` | tradução inglesa (patch de fãs) da mesma unidade; `NÃO DISPONÍVEL` se não houver |
| `alinhamento_en` | `id de voz (confiável)`, `sequência (…)` ou `ALINHAMENTO INCERTO` (ver abaixo) |
| `es` | tradução espanhola (`oreimo-es-main`, feita a partir do EN); `NÃO DISPONÍVEL` em 6.182 unidades |
| `alinhamento_es` | `pelo texto EN`, `NÃO DISPONÍVEL` ou `ALINHAMENTO INCERTO` |
| `contexto_antes`, `contexto_depois` | as 2 unidades anteriores e as 2 seguintes (`locutor: JP → PT`, separadas por ` ‖ `) |
| `codigos` | comandos do JP que têm de continuar no PT (ver B.3) |
| `pt` | **a tradução** (vazio = ainda não traduzida) |
| `estado` | `PENDENTE DE TRADUÇÃO`, `AGUARDANDO REVISÃO` ou `APROVADA` |
| `observacoes` | notas de tradução e avisos automáticos (EN cortado, locutor sem nome PT, motivo de reserva) |

**Contexto narrativo.** As colunas de contexto são calculadas (`humana_disco2.py revisao`) e **não inventam nada**:
gênero só quando a obra confirma (os figurantes e os nomes incertos ficam `NÃO DETERMINADO`); destinatário só com
vocativo no próprio JP ou quando apenas duas pessoas falam em volta (marcado "provável" — confira: alguém calado pode
estar na cena, e a fala pode ser para o grupo); narrador pela contagem de 俺/あたし na narração ou pelo resumo de uma
cena lida. Para corrigir ou completar: `humana/personagens.tsv` (jp, pt, genero, descricao, fonte),
`humana/relacoes.tsv` (a, b, relacao) e `humana/resumos_cenas.tsv` (cena, resumo, leitura, narrador); depois
`python3 ferramentas/humana_disco2.py revisao --todas` regera as planilhas sem perder PT, estado nem notas. O importador
ignora essas colunas.

**Alinhamento das referências.** O EN foi casado com o JP pelo **id de voz** (11.978 unidades, confiável) ou pela
**sequência** do script (3.436 narrações, 1.214 falas com o mesmo locutor, 241 títulos). `ALINHAMENTO INCERTO`
(6 unidades no EN, 4 no ES) = o locutor não confere, o EN junta ou divide falas, ou a mesma linha EN aparece na
unidade vizinha: confira pelo contexto antes de usar. O ES foi casado pelo texto EN; onde o EN está incerto o ES também
fica. Observações automáticas apontam quando o EN é bem mais curto que o JP (possível corte). As referências são
auxiliares: **a fonte é o japonês**.

---

## B. Como preencher uma tradução

1. Abra `traducao/disco2/revisao_humana/<CENA>.tsv` num editor que preserve tabulações e UTF-8 (LibreOffice Calc:
   importar como "Texto CSV", separador **tabulação**, sem delimitador de texto, conjunto de caracteres UTF-8; ou VS Code).
2. Escreva a tradução na coluna `pt` e mude `estado` para `AGUARDANDO REVISÃO`. Só o Mike muda para `APROVADA`.
3. Não mexa em `cena`, `idx`, `jp` nem na ordem das colunas. Pode reordenar linhas (o importador usa a chave).

### B.1 Forma do texto

* **Sem nome do personagem e sem 「」**: o jogo põe o nome e os ganchos sozinho.
  Certo: `Bom, acho que é isso. Fim das dicas!` — Errado: `Kiririn「Bom…」`.
* Acentos e ç normalmente (UTF-8). A fonte do jogo tem todos os acentos do português.
* Reticências: `…` → `...` (três pontos por `…`; `……` sozinho/no início = `......`). Travessão `――` → `——`.
  `！？` → `!?`. Risada de internet `ｗ`/`ｗｗｗ` → `k`/`kkk` (não trocar por "hahaha").
* Aspas: `『…』` e `「…」` internos viram `"…"`.

### B.2 Quebras de linha e caixas

* Não quebre linhas à mão: o construtor quebra sozinho (largura real da fonte, 480 unidades, 3 linhas por caixa) e
  cria caixas de continuação quando a fala não cabe. **Nunca corte conteúdo para caber.**
* `＿` força uma quebra de linha; `¶` força uma nova caixa. Use só se a quebra automática ficar ruim.
* O `＿` que aparece no **JP** é a quebra do original: no PT é opcional (normalmente omita).

### B.3 Códigos que não podem sumir

| código | o que é | regra |
|---|---|---|
| `｛N：texto｝` | escala: o motor desenha o texto a N% (gritos, sussurros) | manter `｛N：` e `｝` em volta do trecho correspondente; mesma quantidade de cada `N` que o JP |
| `①` | símbolo de coração do jogo | manter |
| `♪` | nota musical | manter |
| `《kanji：rubi》` | rubi (leitura/apelido sobre o kanji) | **não** copiar; traduzir o sentido (ex.: `《運命の記述：デスティニー・レコード》` → `Registro do Destino`) |
| `【】` | colchetes do JP | conforme o sentido |

Exemplo com escala: JP `｛120：ええええ――っ！？｝` → PT `｛120：Quêêê——!?｝`.

### B.4 Dúvidas

Escreva a dúvida em `observacoes` (ex.: `dúvida: sujeito omitido; EN diz "she"; contexto sugere Kirino`) e deixe o
estado `AGUARDANDO REVISÃO`. O texto de `observacoes` vai para a linha `NT:` do arquivo de cena na importação.
Não separe observações com `; ` dentro de uma mesma nota (o `; ` separa notas).

### B.5 Unidades reservadas

Linhas com `observacoes` começando por `depende de tradução humana: …` foram avaliadas uma a uma e **não** recebem
tradução do Claude. Ficam com `pt` vazio e `PENDENTE DE TRADUÇÃO EXTERNA`; o tradutor externo preenche normalmente.

`traducao/disco2/humana/reservadas.tsv` (TSV puro, uma linha por unidade reservada) traz, por cena e `idx`:

| coluna | conteúdo |
|---|---|
| `cena`, `idx` | identificador exato da unidade (chave do arquivo de cena; não alterar) |
| `motivo` | motivo registrado pelo Claude para a reserva (preservado tal como foi gravado) |
| `tipo` | fala, narração, título, aviso, escolha |
| `falante` | `Nome (MASCULINO/FEMININO)` + `— fala` ou `— narração/pensamento`; `Nome (GÊNERO NÃO DETERMINADO)` se o gênero não está confirmado; `NÃO DETERMINADO` sem identificação; `NÃO SE APLICA (...)` em títulos/avisos |
| `ouvinte` | `Nome (MASCULINO/FEMININO)`; `NÃO SE APLICA (narração/pensamento)`; `NÃO DETERMINADO` sem evidência; `— o jogador` nos teatros das fadas |
| `jp` | fala do script japonês do Disco 2, com os comandos (｛N：｝, ①, ♪); `＿` marca quebra de linha original |
| `en` | fala correspondente da versão inglesa do Disco 2 (alinhada por id de voz ou sequência, como nas planilhas) |
| `es` | fala do projeto espanhol (`oreimo-es-main`) para o Disco 2, ou `NÃO DISPONÍVEL` |
| `contexto` | rota e cena, situação/resumo da cena, forma do enunciado, evidência do ouvinte, relação, personagens da cena e as falas imediatamente antes e depois |

Gênero: só o confirmado em `humana/personagens.tsv` (cada entrada com a fonte). Ouvinte vem da evidência do script
(vocativo, réplica, resumo da cena); sem evidência, `NÃO DETERMINADO` — não presuma que toda fala vai para o Kyousuke.
A tabela é regerada por `python3 ferramentas/humana_disco2.py reservadas` (o `integrar` já a completa para as cenas do
lote). São metadados de referência: nada disso vai para o texto do jogo.

### B.6 Auditoria de fidelidade (conferência externa)

`traducao/disco2/humana/auditoria_fidelidade.tsv` (gerado por `python3 ferramentas/auditoria_fidelidade_d2.py`) lista
traduções do Claude que estão **preservadas nas cenas, mas não aprovadas** e que o Claude não revisa: romance nas rotas
Kuroneko, Sena e Saori e no epílogo da Kirino, traduzido antes do critério de 04/11. A lista é mínima (marcadores no JP
como 好き, キス, 付き合, 恋人, 胸, 水着): as demais unidades românticas dessas cenas também não tiveram revisão de
fidelidade do Claude. Para conferir: abra a cena, compare JP × PT e corrija pela importação (`--sobrescrever` só com
APROVADA).

---

## C. Como revisar e aprovar

* `AGUARDANDO REVISÃO` = provisória (Claude, outra IA ou tradutor). Não está na cena nem na ISO.
* `APROVADA` = o Mike conferiu. Só estas são importadas.
* Para aprovar: confira JP × PT (sentido, quem fala com quem, sujeitos omitidos, gênero), terminologia
  (`GLOSSARIO.md`, nomes), registro de cada personagem (GLOSSARIO §4) e a caixa; mude `estado` para `APROVADA`.
* Conferir a planilha sem gravar nada:

```bash
python3 ferramentas/humana_disco2.py validar traducao/disco2/revisao_humana/_DSAO_0060B.tsv              # só as APROVADAS
python3 ferramentas/humana_disco2.py validar traducao/disco2/revisao_humana/_DSAO_0060B.tsv --provisorias # + as AGUARDANDO
python3 ferramentas/humana_disco2.py validar todas --provisorias                                         # as 241 planilhas
```

  Erros (bloqueiam a importação): JP alterado, `pt` vazio numa APROVADA, `pt` com `「」`, código do JP ausente ou `｛｝`
  desbalanceado, unidade inexistente, unidade que já tem outro PT na cena. Avisos de caixa (não bloqueiam): `CURTA`,
  `PREP`, `EXPR`, `MEIO`, `ORFA`, `REFORMULAR?` — mostram como a fala será dividida (`＿` = linha, `¶` = caixa).
* Campos faltando: `python3 ferramentas/humana_disco2.py situacao` conta as unidades por estado.
* Uma linha `APROVADA` nunca é sobrescrita por `humana_disco2.py revisao` (regerar a planilha preserva PT, estado e notas).

---

## D. Como importar

O importador grava o PT **aprovado** no arquivo de cena (`traducao/disco2/cenas/<CENA>.txt`), com `ST: rev1` e
`NT: tradução humana (importada em AAAA-MM-DD); <observações>`.

```bash
# 0) cópia de segurança das cenas (recuperação: ver F.6)
mkdir -p backups/disco2 && cp -a traducao/disco2/cenas backups/disco2/cenas_$(date +%F_%H%M)

# 1) simulação: confere tudo e não grava nada
python3 ferramentas/humana_disco2.py importar traducao/disco2/revisao_humana/_DSAO_0060B.tsv --simular
#   APROVADAS: 13; prontas: 13; erros: 0; avisos de caixa: 0 (simulação: nada gravado)

# 2) importação real
python3 ferramentas/humana_disco2.py importar traducao/disco2/revisao_humana/_DSAO_0060B.tsv
#   APROVADAS: 13; prontas: 13; erros: 0; avisos de caixa: 0

# 3) depois de importar, regenerar o índice (as importadas saem dele)
python3 ferramentas/humana_disco2.py exportar
```

Comportamento (coberto por `python3 testes/teste_humana_disco2.py`, 12/12 em 04/11):

* só linhas `APROVADA` entram; `AGUARDANDO REVISÃO` e `PENDENTE DE TRADUÇÃO` são ignoradas;
* **se houver qualquer erro no arquivo, nada é gravado** (corrija e repita; `--parcial` grava só as linhas sem erro);
* unidade que já tem PT igual: ignorada (reimportar é seguro); PT diferente: erro, salvo `--sobrescrever`;
* o importador também aceita `traducao/disco2/humana/pendentes.tsv` (mesmas colunas), mas a planilha de trabalho é a
  da cena;
* depois de importar, a unidade deixa de aparecer em `revisao_humana/<CENA>.tsv` quando a planilha for regerada
  (`humana_disco2.py revisao <CENA>`): ela já está na cena.

---

## E. Como validar

Depois de cada lote importado:

```bash
python3 ferramentas/verificar.py --disco 2            # nomes, códigos ｛N：｝, termos O.R.E., formato  → "Problemas: 0"
python3 ferramentas/auditar_caixas.py --disco 2       # divisão em caixas/linhas → traducao/disco2/auditoria_caixas.tsv
python3 ferramentas/sincronizar_envpsp.py --disco 2   # copia títulos de cena traduzidos para a interface (lista de cenas)
python3 ferramentas/revisar_pronomes.py --disco 2 --cena _DSAO_0060B   # unidades com risco de pronome/gênero
python3 ferramentas/progresso_disco2.py               # unidades e caracteres com PT (métricas separadas)
python3 testes/teste_humana_disco2.py                 # o importador continua correto (12/12)
```

* `auditar_caixas` devolve código 1 se houver `CURTA`, `PREP` ou `EXPR`: reformule fielmente essas falas.
* Largura: o construtor mede com a tabela real de avanço da fonte; `REFORMULAR?` = a fala excede o limite por 1 linha.
* Comparação de scripts e recursos (depois de construir, item F):

```bash
python3 testes/comparar_resdat_d2.py        # RES.DAT PT × JP: entradas a mais/a menos = 0; .wav.vol (boca) idênticos
python3 testes/verificar_iso_final.py build/iso_teste/<ISO>.iso --dir-saida build/saida_d2 --base-jp --disco 2   # 11/11
```

### E.1 Teste no PPSSPP (isolado, sem janela, sem som)

O lançador nunca usa a configuração pessoal do PPSSPP; **um teste por vez** (trava; código 98 se já houver outro).

```bash
ISO=$(realpath build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso)
# abertura (tutorial das fadas) com as escolhas de Record (direcional + □) e capturas a cada segundo
ferramentas/ppsspp/rodar_ppsspp.sh $ISO ferramentas/ppsspp/cenarios/escolher_record.py testes/visuais/disco2/<pasta> --iso "$ISO" --max 540
# título → Conexão de dados → Disc 1 (lê os saves do Disco 1 no cartão isolado)
ferramentas/ppsspp/rodar_ppsspp.sh $ISO ferramentas/ppsspp/cenarios/conexao_dados.py testes/visuais/disco2/<pasta> --teclas left --opcao 2
# folha de contato das capturas
python3 ferramentas/ppsspp/folha_contato.py testes/visuais/disco2/<pasta>/q 4
```

Para ver uma cena específica sem jogar o caminho até ela, use uma **ISO de inspeção** (só teste): a cena escolhida
entra no lugar da abertura.

```bash
python3 ferramentas/construir.py --disco 2 --base-jp --inspecao _DSAO_0060B --dir-saida build/saida_inspecao \
    --saida build/iso_teste/Oreimo_D2_inspecao_DSAO_0060B.iso
ISO=$(realpath build/iso_teste/Oreimo_D2_inspecao_DSAO_0060B.iso)
ferramentas/ppsspp/rodar_ppsspp.sh $ISO ferramentas/ppsspp/cenarios/escolher_record.py testes/visuais/disco2/insp_DSAO_0060B --iso "$ISO" --max 300
```

(O roteiro `escolher_record.py` lê o script `_AKYO_0000A` da ISO, que na ISO de inspeção é a cena escolhida.)

**Conferir se a fala aparece certa**: na folha de contato, cada caixa deve mostrar o texto PT inteiro, com acentos, sem
letra cortada, sem `｛`/`｝` visíveis, com o nome certo no rótulo. **Regressão** = qualquer caixa em JP onde havia PT,
texto cortado, caixa vazia, travamento, ou diferença em `comparar_resdat_d2.py` fora de scripts/imagens.

Limitação conhecida: no Disco 2 o oráculo de posição por índice só vale nas 3 primeiras narrações; o roteiro
`teste_cena.py --novo-jogo` pode marcar INCONCLUSIVO depois disso. Use as capturas (`escolher_record.py`) e a sonda
por texto (`sondar_texto.py`, ver STATUS) e confira visualmente.

---

## F. Como reconstruir a ISO de teste

### F.1 Pré-requisitos

* ISOs originais na raiz do projeto (não são alteradas); arquivos extraídos em `build/extraido/disco2_jp/` e
  `build/extraido/disco2_en/`; fonte aprovada `build/fonte/fonte_aprovada.pgf` (FTT-NewRodin Pro DB);
  `build/venv` (OpenCV/scipy, para as imagens).
* ~1,5 GB livres por ISO (`df -h .`). Apague a ISO de teste anterior quando a nova for validada (são reprodutíveis).

### F.2 Entradas

* cenas: `traducao/disco2/cenas/*.txt` (só o que tem `PT:` entra; o resto fica em japonês);
* interface: `traducao/disco2/sistema/envpsp.tsv` (+ `envpsp_numeros.tsv`), álbum `album.tsv`;
* imagens: `ferramentas/disco2_imagens.py` (gera `build/imagens/disco2/pt_ui/`) + as idênticas do Disco 1.

**Nada de `revisao_humana/` entra na ISO.** Só o que foi importado para os arquivos de cena.

### F.3 Construir

```bash
python3 ferramentas/construir.py --disco 2 --base-jp --dir-saida build/saida_d2 \
    --saida build/iso_teste/Oreimo_Disco2_PTBR_TESTE_05.iso > build/d2_teste05.log 2>&1
grep -E "imagens PT|envpsp.dat|ISO:" build/d2_teste05.log
md5sum build/iso_teste/Oreimo_Disco2_PTBR_TESTE_05.iso
```

`construir.py` **recusa** gravar em `entrega/`: a ISO definitiva do Disco 1 (`entrega/Oreimo_Disco1_PTBR.iso`, md5
`53eab2987b900657fc51d702f92518aa`) não pode ser sobrescrita. Use sempre `build/iso_teste/`.

### F.4 Conferir

```bash
python3 testes/verificar_iso_final.py build/iso_teste/Oreimo_Disco2_PTBR_TESTE_05.iso --dir-saida build/saida_d2 --base-jp --disco 2
python3 testes/comparar_resdat_d2.py
md5sum entrega/Oreimo_Disco1_PTBR.iso      # tem de continuar 53eab2987b900657fc51d702f92518aa
```

### F.5 Testar no PPSSPP

Como em E.1. Para o Mike conferir à mão: abrir a ISO de teste no PPSSPP, **Novo jogo** (はじめから), e ir até a cena
(ou usar a ISO de inspeção).

### F.6 Recuperar um estado anterior

* Cenas: `cp -a backups/disco2/cenas_<data>/. traducao/disco2/cenas/` (a cópia do passo D.0). Cada unidade importada
  também tem `NT: tradução humana (importada em …)`, o que permite achá-las com `grep -l "importada em 2026-11-" …`.
* Planilhas: as linhas não mudam ao importar; `humana_disco2.py revisao <CENA>` regera a planilha a partir da cena.
* Saves do PPSSPP isolado: `build/checkpoints/` (o backup do cartão antes do teste de transferência está em
  `build/checkpoints/SAVEDATA_backup_antes_transferencia_d2/`).
* ISO: reconstruir com o mesmo comando (o build é determinístico).

---

## G. Como saber se terminou

```bash
python3 ferramentas/humana_disco2.py situacao
#   arquivos de cena: {'com PT na cena': N, 'sem PT na cena': 0}   ← todas as unidades traduzíveis com PT
#   revisao_humana: {}                                             ← nenhuma provisória pendurada
python3 ferramentas/progresso_disco2.py                           # 18986/18986 unidades
python3 ferramentas/verificar.py --disco 2                         # Problemas: 0 (códigos e nomes)
python3 ferramentas/auditar_caixas.py --disco 2                    # CURTA/PREP/EXPR = 0
python3 ferramentas/humana_disco2.py validar todas                 # nenhuma APROVADA com erro
python3 testes/teste_humana_disco2.py                              # 12/12
```

E também:

* nenhuma provisória integrada sem aprovação: toda unidade importada tem `NT: tradução humana (importada em …)` e veio de
  uma linha `APROVADA`; as do Claude antes de 04/11 são as 28 cenas `rev1` registradas no STATUS;
* identificadores: o importador recusa JP alterado ou unidade inexistente; `verificar.py` compara com o script JP;
* imagens: `traducao/disco2/sistema/imagens_qa.tsv` sem `PENDENTE` e sem `EM REVISÃO`;
* interface: `traducao/disco2/sistema/envpsp.tsv` sem texto visível em JP;
* ISO construída, `verificar_iso_final` 11/11, `comparar_resdat_d2` sem diferença de áudio, capturas conferidas.

Só então a ISO está **pronta para a conferência manual do Mike** (áudio, sincronia de voz e animações são teste manual
dele). A ISO final só vai para `entrega/` com a aprovação dele.
