# CLAUDE.md — Projeto Oreimo PT-BR (PSP, 2 discos)

Tradução brasileira nova de *Ore no Imouto ga Konna ni Kawaii Wake ga Nai
Portable ga Tsuzuku Wake ga Nai*, **a partir do japonês**. Leia antes de agir:
`STATUS.md` (onde paramos), `FORMATOS.md` (formatos), `GLOSSARIO.md` (estilo).

## Estado vigente e retomada (atualizado em 01/12/2026)

* **Começar por:** `PROMPT_RETOMADA_01DEZ.md` (raiz) → `traducao/PREPARACAO_FINAL_21NOV/REPASSE_IA_01DEZ.md` →
  `traducao/PREPARACAO_FINAL_21NOV/INDICE_PENDENCIAS_01DEZ.md`. Esses documentos prevalecem sobre os antigos (HANDOFF/REPASSE de 22/11 e
  índices de 29–30/11 = histórico).
* **Manifesto gráfico vigente:** `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_aj.tsv` (sha256 31658ea3…). A3 em
  `traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/` (`PADRAO = "22NOV_aj"`, testes 32/32 + `testes/teste_anel_continuo.py`, `teste_faixa_branca.py`,
  `teste_fundo_bordas.py`). Cada aprovação gera um manifesto novo (próximo: 22NOV_ak). 01/12: glifo Á e acentos; CKUR_0016TA/TB/TC, CKUR_0020TB/TC, FAYA_0005TC, GSEN_0001TC;
  correções sistêmicas no D2: anel contínuo (9), faixa branca (81), degradê do fundo (56).
* **Próximo item:** GSEN_0005TA v3 (`candidatas/d2/retoque_01dez/GSEN_0005TA_v3.png`, 2 px esverdeados corrigidos; folhas
  `folhas/GSEN_0005TA_JP_EN_PT_1x_3x_6x_01dez_v3.png` e `GSEN_0005TA_residuo_12x_24x_01dez.png`). **Não aprovado.** Esperar a decisão do Mike.
  Resíduo verde: 20 aprovados D2 documentados em `IF/auditoria_residuo_verde_01dez/` (sem alteração; decisão do Mike). Depois: KIFK_0030TA.
  Testes: `teste_anel_continuo.py`, `teste_faixa_branca.py`, `teste_fundo_bordas.py`, `teste_residuo_verde.py`.
  Atenção: `fundo_bordas_baloes_01dez.base_de()` não inclui `fundo_bordas_01dez/` nem `retoque_01dez/`; conferir a candidata mais recente à mão.
* **Risco:** `ferramentas/tukkomi.py` corrige o contorno dos balões por padrão desde 30/11. Um build do Disco 1 precisa de
  `OREIMO_ANEL_LEGADO=1` enquanto as 119 correções do D1 não forem autorizadas.

## Regras permanentes

1. **Nunca** modificar, mover ou sobrescrever os originais: as 4 ISOs, os CSVs
   da raiz, `extrair_oreimo_gpda.py`, os .zip, `oreimo-es-main/`. Tudo que é
   gerado vai para `build/`, `traducao/`, `testes/` (e `entrega/` para as ISOs finais).
2. Pedir autorização antes de operações destrutivas ou fora do diretório do
   projeto (ex.: configuração do PPSSPP do usuário).
3. Não declarar nada "validado" sem o teste correspondente. Testes visuais
   são feitos pelo Mike no PPSSPP: dizer exatamente qual ISO abrir e qual cena olhar.
4. **Disco 2 autorizado pelo Mike em 03/11/2026.** O Disco 1 fica intocado (`entrega/Oreimo_Disco1_PTBR.iso`, md5 53eab298…):
   inconsistências dele só são registradas. Disco 2 só em ISOs de teste até a aprovação; nada público (site, README, Release, Archive) sem nova autorização.
5. Não versionar nem publicar ISOs, RES.DAT ou textos do jogo (direitos autorais). Publicação pública só pela pasta separada
   montada por `ferramentas/publicacao/preparar.py` (lista explícita) e auditada por `auditar.py`; push, tag ou release só com aprovação explícita do Mike.
6. Pouco espaço em disco (~9 GB livres em 14/10/2026): cada ISO tem 1,4 GB.
   Apagar ISOs de teste antigas em `build/iso_teste/` quando forem substituídas
   (são reprodutíveis).
7. Código: Python 3 só com biblioteca padrão (Pillow/numpy disponíveis se
   necessário para imagens). Rodar Python que lê dados do jogo normalmente;
   os módulos de `oreimo-es-main` foram copiados para `ferramentas/oreimo_core/`
   (licença CC BY-NC-SA 4.0 — ver `ORIGEM.md`).

## Entrega final (decisão definitiva do Mike, 17/10/2026)

* **Produto final = ISO completa já traduzida**, não patch `.xdelta`:
  `Oreimo_Disco1_PTBR.iso` e `Oreimo_Disco2_PTBR.iso`, que abrem no PPSSPP já em PT-BR, sem
  aplicar patch nem substituir arquivos. Usar o mesmo pipeline das ISOs de teste (`construir.py`).
* A ISO só está finalizada quando não houver conteúdo traduzível pendente (diálogos, escolhas,
  menus, interface, imagens, legendas) nem problemas relevantes abertos nos testes.

## Regras de tradução

* Fonte = JP. Referências por unidade no arquivo de cena: EN, HB (HanabiWorks)
  e ES (projeto espanhol `oreimo-es-main`). Peso: JP > EN > ES > HB (ver hierarquia abaixo).
  HB e ES foram feitas a partir do EN e podem herdar os mesmos erros. Quando divergem, investigar; registrar em NT:.
* Fidelidade: não omitir nem acrescentar informação; preservar humor, ironia,
  registro, jeito de falar de cada personagem (GLOSSARIO.md §4).
* Não resolver falta de espaço cortando conteúdo: o construtor cria caixas de
  continuação automaticamente; reformular só se ficar uma palavra órfã.
* Não atribuir gênero gramatical sem base no original; registrar dúvidas com
  `ST: duvida` e `NT:` explicando.
* Toda decisão de termo recorrente vai para GLOSSARIO.md.
* **Registro (padrão definitivo do Mike, 19/10):** fiel ao JP, natural em PT-BR, coerente com cada
  personagem — nem formalidade artificial, nem memes/gírias brasileiras inventadas. Oreimo tem otakus,
  sarcasmo, humor e comentários de internet: preservar. **Nenhuma substituição global**: cada termo é
  decidido pelo JP, por quem fala, pela relação entre os personagens e pelo padrão do jogo (GLOSSARIO).
  - Risadas de internet do original (ｗ, ｗｗｗ, ｗｗｗｗ — Barrage, chats, narração/fala em tom de internet):
    "k"/"kkk"/"kkkk" são equivalentes fiéis; não trocar por "hahaha" para formalizar; não acrescentar
    risada que não exista; preservar deboche/ironia/surpresa e a intensidade.
  - "Mano", "Aniki", "waifu" etc. não são proibidos nem obrigatórios: valem quando correspondem ao JP e
    ao registro (ver GLOSSARIO §1b). Termo japonês mantido não é automaticamente mais fiel.
  - Memes brasileiros só se forem equivalentes da piada original; senão, recriar a piada em PT comum.
* **Quebra de linha (17/10; largura 480 desde 19/10):** cada linha deve levar o maior trecho natural que couber
  (limite **480 unidades** — termina antes das estrelas da caixa; o Histórico usa escala 0,75/largura 490 via
  `traducao/disco1/sistema/envpsp_numeros.tsv`, FORMATOS §6/§6b); não equilibrar linhas nem quebrar em vírgula/ponto quando ainda
  há espaço; evitar só quebras ruins (preposição/artigo no fim, expressão ou nome partido, palavra
  solta). Implementado em `quebra.py` (`Layout.lines`).

### Imagens com texto — padrão de qualidade profissional (exigência do Mike, 19/10)

O resultado tem de parecer localização oficial: quem nunca viu o JP não deve perceber a troca.
* **Antes de editar**, analisar o original JP: tipografia, peso, tamanho, espaçamento, alinhamento, cores,
  contornos, sombras, transparência, perspectiva, efeitos e a relação com o resto da arte. Preservar a
  identidade visual de Oreimo; não reinventar. Base = recursos originais extraídos da ISO JP.
* **Composição (regra importantíssima)**: decidir e registrar para cada recurso se é (1) **bilíngue
  intencional** (JP e inglês como camadas distintas → trocar SÓ o inglês pelo PT, sem tocar no JP) ou
  (2) **peça gráfica única** (JP+inglês formam um só título → recriar uma única composição PT coesa, sem
  separar em dois blocos). Ex.: 「ツーショット開始 / Two shot start」 é peça única → "Início da Conversa a Dois",
  nunca "Conversa a Dois" + "início". Se o original comunica uma ideia, o PT comunica uma ideia visual.
* **Tipografia (prioridade máxima)**: fonte visualmente compatível (não só "suporta acentos"), mesmo peso,
  contornos/sombras com direção, cor e suavidade do original, kerning e entrelinha ajustados, acentos sem
  corte; sem distorcer horizontalmente nem encolher demais para caber. Fontes livres em `ferramentas/fontes/`
  (OFL; ver LEIA-ME).
* **Fundos**: remover o texto JP de forma limpa (sem restos, sem retângulos chapados sobre gradiente/padrão);
  reconstruir com técnica adequada (OpenCV inpaint em `build/venv`, perfis de gradiente, máscaras);
  preservar os pixels originais fora da região editada.
* **Tradução**: direto do JP, mesma fidelidade dos diálogos (EN > ES como auxiliares); compactar sem omitir;
  antes de reformular, tentar composição/quebra; nada de abreviações apertadas.
* **Resolução**: manter dimensões, coordenadas (atlas recortados por coordenadas fixas), alfa e formato
  (P8 do JP); avaliar em 480×272, sem borrão/serrilhado/artefato de quantização.
* **Validação**: comparação lado a lado JP × PT na mesma escala (1:1 e ampliada) + conferência no PPSSPP;
  refazer quando parecer improvisado. Registro em `traducao/disco1/sistema/imagens_qa.tsv` (origem, JP, PT,
  composição, técnica, estado PENDENTE / EM EDIÇÃO / EM REVISÃO / APROVADO / INCONCLUSIVO). Nada é APROVADO
  só por ter sido convertido: exige revisão visual real. Tudo reproduzível por script a partir dos originais.
* Não alterar ilustrações/decoração sem texto a traduzir; não usar geração automática de imagens.
* Vídeos com texto: tratados à parte (`ferramentas/video_pmf.py`), preservando imagem, áudio e sincronia.

### Pronomes, sujeitos e referências (regra permanente — prioridade máxima)

O japonês omite sujeito, objeto e pronomes com frequência. Em PT, **quem faz cada
ação, quem sente cada emoção e a quem cada fala se refere** têm de sair do original,
nunca de um palpite.

Antes de fixar sujeito/pronome numa frase ambígua, considerar, nesta ordem (hierarquia definida pelo Mike, 19/10):
1. **o japonês original — referência principal e definitiva**: o JP da unidade, as falas anteriores e posteriores,
   quem fala e com quem, o contexto da cena (incl. ramificações/Conversa a Dois) e o **áudio JP**, quando houver;
2. **o inglês** (tradução manual — maior peso entre as auxiliares, mas removeu conteúdo e mudou a estrutura de cenas);
3. **o espanhol** (`oreimo-es-main`, referência adicional; feito a partir do EN);
4. **a HanabiWorks PT-BR** (menor confiabilidade: tradução automática e dependente do EN).
Nenhuma referência é presumida correta. Duas traduções podem concordar porque uma usou a outra: concordância não
substitui a análise do JP. Tradução própria, direto do JP; não copiar expressões do EN/ES.
**Pesquisa externa (autorizada pelo Mike, 19/10)**: internet, YouTube, wikis, fóruns JP e vídeos de gameplay como fonte
**complementar** para dúvidas concretas (linguísticas e técnicas). Só vale como evidência a cena exata (mesmo jogo,
mesma ramificação); registrar link + minuto + conclusão. Ausência de resultado não confirma nada. Referência útil:
vídeo JP sem comentários da rota Kirino (1º jogo) https://www.youtube.com/watch?v=kNEFkLcRcKs (capítulos na descrição).

Atenção especial a: ele/ela, dele/dela; eu/você/nós/eles; sujeitos e objetos
omitidos; singular × plural; gênero gramatical e concordância (inclusive
adjetivos e particípios: "cansado/cansada"); relações familiares e formas de
tratamento; referências a personagens citados antes; mudança de sujeito sem aviso
(ex.: narração de Kyousuke → ação de outra pessoa na mesma frase).

Sem evidência suficiente: usar construção natural que **preserve a ambiguidade**
(sujeito oculto, voz passiva, "a pessoa", reformulação) — nunca inventar pronome nem
atribuir ação sem confirmação. Ambiguidade realmente não resolvida: `ST: duvida` +
`NT:` com as hipóteses, e seguir em frente (não paralisa o projeto).

Revisão linguística (toda cena, antes de passar de `rev1` para `ok`):
* conferir cada ele/ela/dele/dela/o/a/lhe e cada verbo com sujeito oculto contra o JP;
* conferir concordância de gênero de adjetivos/particípios com quem fala ou é descrito;
* comparar com EN e ES nas unidades em que o PT escolheu um sujeito que o JP não diz;
* `python3 ferramentas/revisar_pronomes.py --cena <CENA>` lista as unidades suspeitas.

## Fluxo de trabalho

```bash
# (uma vez) extrair arquivos das ISOs -> build/extraido/disco1_{jp,en}/
python3 ferramentas/isofs.py extrair "<ISO>" /PSP_GAME/INSDIR/RES.DAT build/extraido/disco1_en/RES.DAT
python3 ferramentas/isofs.py extrair "<ISO>" /PSP_GAME/USRDIR/first.dat build/extraido/disco1_en/first.dat
# (idem para disco1_jp; ver STATUS.md)

python3 ferramentas/alinhar.py                 # (re)gera traducao/disco1/cenas/*.txt sem perder PT
python3 ferramentas/espanhol.py                # acrescenta as referências ES:
#   -> editar as linhas PT:/NT:/ST: dos arquivos de cena
python3 ferramentas/construir.py --saida build/iso_teste/<nome>.iso   # cenas com PT + envpsp PT (padrão)
python3 testes/teste_roundtrip_disco1.py       # regressão do pipeline (35 verificações)
python3 testes/verificar_recursos_finais.py <iso>   # texturas, áudio, ids de voz, saltos e manifesto dos aprovados
```

### Testes visuais automáticos (PPSSPP isolado, sem janela, sem som)

```bash
ISO=$(realpath build/iso_teste/<iso>.iso)
ferramentas/ppsspp/rodar_ppsspp.sh $ISO ferramentas/ppsspp/cenarios/teste_cena.py \
    testes/visuais/<execução> --iso "$ISO" --cenas AKYO_0000A AKYO_0010A --novo-jogo
python3 ferramentas/ppsspp/folha_contato.py testes/visuais/<execução>/caixas 4
```
* Nunca usar a config pessoal do PPSSPP; o lançador redefine XDG_* dentro do sandbox e
  aborta (código 99) se a config pessoal mudar.
* "OK" do oráculo não dispensa revisão visual das capturas (folha de contato).
* **Checkpoints** (save do jogo no memory stick isolado, `build/checkpoints/<NOME>/`):
  `--checkpoint NOME` começa do save (sem refazer o prólogo); `--salvar-checkpoint NOME` salva ao
  terminar. Criar: `cenarios/teste_checkpoint.py --ate-caixa N`. O checkpoint guarda o md5 do OBJ da
  cena; se a tradução mudar o nº de caixas, o roteiro confere o oráculo e marca INCONCLUSIVO se não
  bater. Nunca apagar checkpoints sem verificar se ainda servem.
* Depois de cada lote: `python3 ferramentas/verificar.py` e `python3 ferramentas/sincronizar_envpsp.py`
  (copia títulos de cena e termos O.R.E. para o envpsp.tsv).
* Divisão de caixas: `python3 ferramentas/auditar_caixas.py` e `python3 testes/teste_quebra.py`
  depois de cada lote traduzido; reformular fielmente as falas `REFORMULAR?` quando possível.
* **ISO de inspeção** (só teste, nunca no patch): `construir.py --inspecao CENA --dir-saida build/saida_inspecao
  --saida build/iso_teste/Oreimo_D1_inspecao_<X>.iso` põe o OBJ de CENA no lugar de AKYO_0000A; depois
  `teste_cena.py --cenas AKYO_0000A --novo-jogo` percorre essa cena (rotas sem jogar o caminho todo).
* Rodapés/margens da interface: `cenarios/teste_rodapes.py --checkpoint NOME`.
* Áudio, sincronia de voz e animações = teste manual do Mike.
* Rodar testes longos com `run_in_background` (o shell mata processos com `&`). **Um teste do PPSSPP por vez**:
  esperar a notificação do anterior antes de lançar outro (o lançador tem trava `flock` e aborta com código 98).

### Arquivos de cena (`traducao/discoN/cenas/<CENA>.txt`)

* `@N` = índice do bloco no OBJ **japonês** (chave estável). Não editar
  cabeçalhos nem JP/EN/HB (são regenerados).
* `PT:` só o texto, **sem nome e sem 「」**. `＿` força quebra de linha;
  `¶` força nova caixa. Sem marcadores, a quebra é automática (480 unidades, 3 linhas por caixa).
* **Imagens com texto** (balões de réplica, menus, cut-ins, minigame, aviso de ficção): textos em
  `traducao/disco1/sistema/tukkomi.tsv` e `ferramentas/imagens_texto.py`; entram no build automaticamente
  (`construir.py`, `--sem-imagens` desliga). Ver FORMATOS §8.
* **Gravação de vídeo+áudio de uma cena** (conferência do Mike): `ferramentas/iso_gravacao_jp.py CENA <iso>`
  (JP original; `--base build/saida_X` para PT) + `OREIMO_GRAVAR=1 rodar_ppsspp.sh ... gravar_cena.py
  --replica-em <blocos 1400> --ate-bloco N`. Réplica da Conversa a Dois = **□**.
* `ST:` estado: `rev1` (1ª versão), `duvida`, `ok` (revisada).

## Estrutura

```
ferramentas/   isofs.py (ISO), oreimo_script.py (RES.DAT/OBJ), alinhar.py,
               tradfile.py (formato de cena), construir.py (build), oreimo_core/ (vendorizado)
traducao/      nomes.tsv, disco1/cenas/*.txt, disco1/alinhamento.csv
testes/        teste_roundtrip_disco1.py
build/         extraido/ (arquivos das ISOs), saida/, iso_teste/   (descartável)
entrega/       ISOs finais: Oreimo_Disco1_PTBR.iso, Oreimo_Disco2_PTBR.iso (nunca versionar/publicar)
docs/          material de apoio
```
