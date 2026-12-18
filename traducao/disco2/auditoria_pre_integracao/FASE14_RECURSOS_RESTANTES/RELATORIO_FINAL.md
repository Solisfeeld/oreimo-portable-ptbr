# Fase 14: conclusão dos recursos ainda sem PT (relatório final)

Data: 10/11/2026.

**Quem fez a revisão e o que não foi aplicado:**
* Todas as traduções, decisões e conferências aqui são do **Claude (IA)**. Nenhuma é revisão humana, e nada foi marcado como APROVADO.
* Nada foi aplicado ao projeto oficial; a integridade está na §8.
* A candidata da Fase 13 não foi alterada: esta fase trabalhou numa cópia nova (`build/fase14/raiz`).

## Resumo

| Recurso | Total | Em PT na candidata | Pendentes | Tabela |
|---|---:|---:|---:|---|
| Balões de réplica | 91 | **82** | 9 | `BALOES_91.tsv` |
| Títulos do Álbum | 71 | **58** (57 novos) | 13 | `ALBUM_71.tsv` |
| Títulos de cena do envpsp | 232 | **232** (231 sincronizados agora) | 0 | `ENVPSP_SINCRONIZACAO.tsv` |
| Metadados do envpsp | 584 | — | não traduzíveis | idem |
| Imagens com texto (fila de 22 + selo + itens fora do inventário) | 25 linhas | 17 (5 recursos novos, 13 arquivos) | 6 | `IMAGENS_TEXTO.tsv` |
| Fluxograma | 251 strings | 250 | 1 | `PERMANECE_EM_JAPONES.tsv` |

**A candidata está tecnicamente pronta para integração futura?**
* **Sim, para o que ela contém.** A ISO foi construída e conferida contra a da Fase 13, e só mudam os recursos previstos (§5). O teste no PPSSPP está na §6.
* **O Disco 2 não fica 100 % em PT.** Restam 9 balões, 13 títulos do Álbum, 6 grupos de imagens e 1 string do Fluxograma (`PERMANECE_EM_JAPONES.tsv`).
* **Revisão humana:** continuam pendentes as 982 unidades sem revisão semântica e as decisões de conteúdo reservado.

**Correção do que eu disse no início desta fase:** o Disco 2 é construído com `--base-jp` (`SEM_INGLES`). Nada da ISO inglesa entra na imagem. Imagens, títulos e strings sem PT aparecem **em japonês**, não em inglês. O inventário e as tabelas usam essa base.

## 1. Base e isolamento

* **Raiz isolada:** `build/fase14/raiz` é a cópia da raiz da Fase 13 sem a ISO. As 269 cenas são idênticas às da `CANDIDATA_EDITORIAL` da Fase 13, e o construtor, com o patch dos Records, é idêntico ao da raiz da Fase 13.
* **O que segue preservado:** as 7 restaurações, as decisões editoriais da Fase 13 e o "lolicon" (L1–L3).
* **O que a Fase 14 muda nessa raiz:**
  * `traducao/disco2/sistema/album.tsv`;
  * `traducao/disco2/sistema/envpsp.tsv`, só com as linhas vazias preenchidas;
  * os PNGs de `build/imagens/disco2/pt_ui/`.
* **Critério de conteúdo:** o do projeto (RELATORIO_GERAL §4, refinado na Fase 13). Romance é lido. Conteúdo sexual ou sugestivo envolvendo menores não é revisado semanticamente pelo Claude.
  * Um recurso que depende de uma fala ou cena dessas fica com o JP.
  * Ele é registrado como pendente real.

## 2. Balões de réplica (`BALOES_91.tsv`, `CANDIDATA_RECURSOS/baloes/`)

### Investigação

* **Ligação janela–balão:** cada bloco 1400 tem em +6 o id global do balão, que é a posição na lista ordenada de `image_tukkomi` (FORMATOS §8). O mapa das 103 janelas está em `_trabalho/mapa_baloes.txt`.
* **Cópias:** os 91 balões globais têm a cópia por cena com o mesmo conteúdo.
* **Aplicação no build:** o `imagens_pt` aplica cada PNG `NOME.gim.png` de `build/imagens/disco2/pt_ui/` à global e à cópia.
* **`tukkomi.py`:** serve como está, mas lê o TSV, os PNGs e os moldes do Disco 1 por caminho fixo. Usei a cópia da raiz isolada, apontada por fora para os originais do Disco 2 (`scripts/gerar_baloes.py`), sem alterar a ferramenta.

### Texto

Para cada balão, conferi:
* o JP lido na própria imagem (`capturas/baloes/jp_*.png`);
* o EN lido na imagem inglesa;
* a fala de réplica e o trecho anterior, que traz a pergunta (`scripts/contexto_baloes.py`);
* o precedente aprovado do Disco 1;
* a proposta de 09/11.

| Origem | Resultado |
|---|---|
| Propostas de 09/11 | 53 mantidas; **6 ajustadas** para casar com o diálogo |
| "RESERVADO" de 09/11 | 19 traduzidos: a fala de referência é romance ou neutra, escopo já lido na Fase 13. O "Lolicon" segue só o termo decidido na Fase 13 |
| "DECISÃO HUMANA" de 09/11 | 4 resolvidos pelo contexto |
| Pendentes | **9**: a fala de referência é de conteúdo reservado (escopo OBJETIVA): CKUR_0016TA/B/C, CKUR_0020TB/C, FAYA_0005TC, GSEN_0001TC, GSEN_0005TA, KIFK_0030TA. Ficam com o balão JP |

**Os 6 ajustes:**
* BKIR_0004TB: "Não é isso!" → "Tá errado!" (a fala é "Só o final tá errado!!");
* CKUR_0009TA: "Sim" → "Quero" (a pergunta é "quer tirar foto comigo?");
* DSAO_0003TA: "Por que fugiu?" → "Por que você fugiu?";
* DSAO_0025TA: "Vocês" → "Em vocês" (a pergunta é "em quem vai se meter?");
* GSEN_0005TB: "deve ter" → "pode ter" (かも);
* GSEN_0009TC: "A vida tá zerada" → "Tá com a vida zerada".

**As 4 decisões resolvidas:**
* EMAN_0015TC "Outra parte......": na cena, os personagens já são universitários, e o balão mantém a mesma ambiguidade do JP;
* FAYA_0009TA "Claro que gosto";
* GSEN_0013TA "Ah, chega, para com isso!!";
* GSEN_0013TB "Gosta de alguém?".

**Pontuação:** a do JP, como no Disco 1. Quando o JP é uma pergunta com か sem ？, acrescentei o "?".

### Desenho

* **Método:** o aprovado no Disco 1 (`tukkomi.limpar` + `desenhar_linha`): 25 px, sempre em 1 linha, centro no □, linha de base fixa e anel verde quando a letra sai do balão.
* **Largura:** a maior tinta tem 409 px (CKUR_0005TB, "Vamos numa loja de eletrônicos?"); o maior balão do Disco 1 tem 404 px.
* **Arte preservada:** nenhum pixel muda fora da faixa do texto, além das pontas dos espinhos que o próprio método refaz.

## 3. Títulos do Álbum (`ALBUM_71.tsv`, `CANDIDATA_RECURSOS/album.tsv`)

* **Ligação título–cena:** cada título foi ligado às suas CGs (índices do `AlbumList.txt` em `image_event`) e às cenas onde elas aparecem, pela cópia da CG na pasta da cena e pelo bloco 212 do OBJ. A terminologia vem dessas cenas.
* **Novos títulos com PT:** 57. Os 41 "RESERVADO" de 09/11 foram reavaliados pela cena de cada CG.
* **Pendentes (13), por texto ou CG de conteúdo sugestivo ou sexual com menores:**
  * maiôs: 12, 18, 25, 33, 55;
  * cena do afrodisíaco: 27, 28;
  * fantasia de Thanatos: 51;
  * noite na pousada: 56;
  * Sena: 59, 61, 66;
  * Tamaki: 69.
* **A rota Manami do Disco 2 é de universitários** (`_EMAN_0001A` @127/@175). Por isso os títulos 43, 45 e 48, de banho e maiô, foram traduzidos.
* **Decididos pelo contexto (eram "DECISÃO HUMANA"):**
  * 6 "Palavras de despedida para a aluna": a CG está em `_KIFK_0038E`, onde a Manami, "Mestra", fala à Kanako;
  * 13: CG nas cenas em que as amigas dão nota à foto do Kyousuke;
  * 26: purikura de lembrança;
  * 37 "A bênção das amigas queridas": cena "Amigas";
  * 38 "A minha 'arqui-inimiga' de toda a vida": cena "Briga de irmãs".
* **Limites:**
  * cada título tem no máximo 44 caracteres, o maior do Disco 1 (aqui o maior tem 43);
  * todos são codificáveis em cp932 com os acentos remapeados do EBOOT;
  * as aspas são “ ”, porque o `"` delimita a string no arquivo.

## 4. envpsp (`ENVPSP_SINCRONIZACAO.tsv`, `CANDIDATA_RECURSOS/envpsp.tsv`)

* **Sincronização:** rodei `sincronizar_envpsp.py --disco 2` na raiz isolada, sem `--atualizar`. Ele preencheu **231 linhas vazias**, sem nenhum conflito de mesmo JP com PT diferente. A comparação antes e depois mostra que nenhuma linha que já tinha PT mudou: 2619 e 6109, as decisões de "lolicon" da Fase 13, ficaram como estavam.
* **De onde vêm os 231:**
  * 198 de cenas oficiais;
  * 19 de unidades das 2.610 de escopo lido;
  * **14 de unidades de escopo OBJETIVA.** São o mesmo texto já exibido como título dessas cenas na candidata, sem revisão semântica do Claude. Estão marcados na tabela.
* **Largura:** o maior título novo tem 595 u; os do Disco 1, já exibidos, chegam a 693 u.
* **Nomes de interface ou resumos fora do inventário:**
  * nenhuma string com texto japonês ficou sem PT no envpsp;
  * sobram em JP 584 metadados não traduzíveis, os mesmos do Disco 1: nomes de arquivo e de cena, códigos de imagem, números, nomes de música em inglês, ON/OFF e "Ｎｏ．";
  * fora do envpsp, achei **1 string do Fluxograma** (`彼方のマンション。`) que não está em nenhuma cena nem no envpsp, as duas fontes que o `fluxograma.py` lê. Colocar PT nela exige mudar a ferramenta; a proposta é "O apartamento da Kanata.".

## 5. Imagens com texto (`IMAGENS_TEXTO.tsv`, `CANDIDATA_RECURSOS/imagens/`)

O inventário considera:
* a fila do `imagens_qa`;
* as 150 imagens que o patch inglês alterou, ou seja, as que têm texto;
* o uso de cada CG nas cenas (blocos 212).

**Situação de cada item:**

* **Selo do Record (D12):** é o ícone pequeno do Record 54 (`image_main/ORN154`, "ぼうぎょ"). Os ícones de Record ficam com a arte JP por decisão sua no Disco 1 (25/10), e o nome aparece em PT na barra de título.
* **Já em PT antes desta fase (13 itens, gerados pelo construtor desde a Fase 11):** continuam como estavam. A revisão visual segue suspensa desde 04/11.
  * `bd_thelp01` estava como pendente no `imagens_qa`, mas já é a versão aprovada do Disco 1, cuja arte é idêntica.
* **Novos na Fase 14, em cópia isolada, todos na paleta JP (só os pixels editados mudam):**
  * **9 cartões de troca de ponto de vista** (CG302A–305A e 307A–311A), que aparecem em 26 inícios de cena:
    * "Mudança de perspectiva";
    * "Visão do/da <nome>";
    * "História alternativa" (Another Story if route);
    * "um interlúdio" (an intermission).

    O inglês do próprio JP também é traduzido, como o "Get!" → "Pegou!" do Disco 1.
    * Método: a letra branca e a sombra preta deslocada (+1, +1) foram medidas no JP e removidas por interpolação na faixa.
    * Texto: Noto Sans JP Medium com a mesma sombra.
    * Descartados nos testes: o inpaint do OpenCV (deixava manchas) e a interpolação só vertical (deixava riscos).
    * Resíduo: 0 px fora das faixas.
  * **CG201C:** ギャー → "AAAI~". É o grito da Kanako quando a Ayase queima a cabeça dela com a lupa.
    * Letra arredondada pesada, com o degradê laranja→amarelo medido em cada letra do JP.
    * Fundo refeito com a mediana local do branco do balão de pensamento.
  * **`et_bg2`:** cabeçalho dos Extras feito com o método do `et_bg`, no deslocamento (−55, 0), achado por correlação.
  * **Cópias `image_title/fl_info*.gim.gz`:** são as usadas nos Extras e têm o mesmo GIM das de `image_main`. Usam a mesma imagem PT.
* **Pendentes (6):**
  * CG312A: título da rota do Daisuke, a pincel;
  * CG226B: 大好き escrito à mão sobre a foto;
  * `os01–07`: nomes em kanji sobre a ilustração das personagens;
  * `bd_smenu`: nomes sobre ornamentos;
  * `et_icon`/`et_icon2`: o 1º rótulo, "QUEBRA-BLOCOS", tem 58 px no tamanho comum do Disco 1 e só cabem cerca de 47 px. Decidir entre corpo menor e forma mais curta;
  * `bd_gbg`/`bd_sbg`: "block / 残".

  Cada um tem o motivo e uma proposta de texto na tabela.
* **Não exibidas no jogo:** CG301A e CG306A, que nenhum bloco usa.

## 6. Verificação e testes

### 6.1 Validação técnica (`evidencias/verificacao_iso_f14.txt`): OK

* **ISO** `build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso`: 1.499.793.408 bytes, SHA-256 `a23657c5…a7e3`.
* **Arquivos internos:** em relação à ISO da Fase 13, só mudam RES.DAT, first.dat e envpsp.dat.
* **Cenas:** os 269 OBJ são **idênticos** aos da Fase 13. Esta fase não toca em falas, então saltos, Records e réplicas ficam como verificados na Fase 13.
* **Imagens:**
  * 177 entradas do RES.DAT mudam, **todas previstas**: 82 balões com as cópias de cena, os cartões, CG201C, `et_bg2`, `fl_info2.gim.gz` e o `AlbumList.txt`;
  * `fl_info.gim.gz` já era PT;
  * os 176 GIM trocados mantêm o formato P8 do JP e as dimensões;
  * erro médio de quantização de até 1,37 nos balões; nos CGs, 0 fora da área editada.
* **Álbum:** o `AlbumList.txt` tem 58 títulos iguais ao `album.tsv` e o resto do arquivo é byte a byte.
* **envpsp:** os tokens diferentes são exatamente os 231 sincronizados, com o mesmo texto do TSV.
* **Imagens com texto na candidata:** 212 entradas em PT e 57 em JP. As 57 estão todas listadas em `PERMANECE_EM_JAPONES.tsv` e `IMAGENS_TEXTO.tsv`.
* **Build:** álbum 58/71, envpsp PT=2865 e JP=584 (só metadados), Fluxograma 250 de 251.

### 6.2 Teste visual automatizado no PPSSPP

(ver `TESTES_PPSSPP_F14.tsv`, `capturas/testes/` e o resumo abaixo)

**Como foi feito:**
* 13 execuções, **só dos recursos novos**: cenas inalteradas não foram retestadas.
* Perfil descartável `build/ppsspp_f14`, com o SAVEDATA restaurado antes de cada execução.
* 11 ISOs de inspeção: cada uma conferida (o OBJ é idêntico ao da base) e apagada.
* O SAVEDATA do projeto ficou inalterado nas 13.
* Roteiros: cópias do roteiro da Fase 13, mais `rajada_f14.py` (cartões) e `extras_album_f14.py` (Álbum).

| Recurso | Resultado |
|---|---|
| Balões: 13 réplicas em 5 Conversas a Dois (oval e espinhos, o mais largo, "Lolicon", "(risos)", "Outra parte......", as 4 ex-decisões) | **13/13 com o balão PT na tela** e o ramo da réplica confirmado na trilha do oráculo. Em 12, a correlação mostra PT > JP; em 1 (BKIR_0004TB) a confirmação é visual, porque o cenário colorido baixou a correlação |
| Cartões CG303A, CG307A, CG310A (rajada de quadros no início da cena) | **PT na tela** (correlação 1,0 com o PNG PT) |
| CG201C "AAAI~" | **PT na tela** |
| Extras: cabeçalho `et_bg2` | "…_Extras" visto |
| Extras: rótulos dos ícones | JP (pendente, esperado) |
| Álbum | **Inconclusivo.** Sem CG liberada no save descartável, cada entrada mostra "-----". Os títulos foram conferidos só na ISO (§6.1) |

**Observação à parte:** o cabeçalho "Álbum" (envpsp 3262, PT desde antes desta fase) aparece com o acento inclinado, parecendo "À". É o glifo da fonte, a investigar, e não foi mexido.

**Não testados no jogo** (conferidos só na ISO e em comparação 1:1/3×):
* os outros 69 balões;
* os cartões CG302A, 304A, 305A, 308A, 309A e 311A;
* `fl_info2.gim.gz`.

### 6.3 Revisão linguística feita

Feita pelo Claude, contra o JP, com o contexto da cena:
* os 82 balões;
* os 58 títulos do Álbum;
* os textos das 13 imagens novas.

Os 231 títulos sincronizados não foram revisados de novo: são o texto das cenas, já revisado nas fases anteriores, exceto os 14 de escopo OBJETIVA. **Não houve revisão humana.**

## 7. Pendências herdadas (sem mudança)

* **982 unidades sem revisão semântica individual** (`../FASE13…/PENDENCIAS_NAO_VERIFICADAS.tsv`).
* **G4:** pares de variantes reservados.
* **`_KIFK_0022A` @98:** não alcançada no PPSSPP.

Nenhuma auditoria concluída foi refeita.

## 8. Integridade

* **Arquivos protegidos:** **13.929/13.929 intactos** em relação ao início desta fase (`hashes/conferencia.txt`). Isso inclui:
  * cenas, consolidados, envpsp, `album.tsv`, `imagens_qa` e ferramentas oficiais;
  * `pendentes.tsv` e a proposta de migração (os motivos de reserva);
  * as pastas das Fases 9 a 13, com a CANDIDATA_EDITORIAL;
  * as raízes isoladas das Fases 11 e 13 e as ISOs de ensaio, V4 e de entrega.
* **Disco 1:** md5 `53eab298…`.
* **SAVEDATA do projeto:** inalterado.
* **Gravado fora desta pasta (só teste, reprodutível):**
  * `build/fase14/raiz`: 3,5 GB, mais a ISO candidata de 1,4 GB;
  * `testes/inspecao_f14/`;
  * `build/ppsspp_f14/`.

  Há 42 GB livres. Proponho manter `build/fase13` e `build/fase14` até a sua decisão.
* **Achado:** `build/iso_teste/Oreimo_D2_cand_insp_CKUR0018A.iso` é de 08/11, de uma fase anterior, e foi deixada como estava.

## 9. Integração futura (só com sua autorização, depois dos passos da Fase 13)

1. Ordem da Fase 13 (§9 dela):
   1. migração dos motivos de reserva;
   2. patch dos Records;
   3. patch das 7 falas;
   4. trocas condicionadas;
   5. importação das 2.567.
2. `sincronizar_envpsp.py --disco 2`, sem `--atualizar`. Deve reproduzir `CANDIDATA_RECURSOS/envpsp.tsv`.
3. Copiar `album.tsv`, conferindo antes que o oficial é igual à base do `MANIFESTO`.
4. Balões e imagens:
   * o construtor do Disco 2 só lê PNGs gerados em `build/imagens/disco2/pt_ui/`;
   * para ser reprodutível, convém versionar um gerador (os scripts desta pasta), o que é mudança de ferramenta e pede autorização à parte.
5. Build e `scripts/verificar_iso_f14.py`, adaptado para a ISO oficial. Teste no PPSSPP por amostragem.
6. Próxima rodada:
   * imagens pendentes: começar por `et_icon` (decidir o primeiro rótulo) e `os01–07`/`bd_smenu`, que são reconstrução de arte;
   * a string do Fluxograma;
   * revisão humana do conteúdo reservado: 9 balões, 13 títulos e as 982 unidades.

## Entregáveis

| Pedido | Arquivo |
|---|---|
| 1. Inventário completo dos recursos restantes | `INVENTARIO_RECURSOS_RESTANTES.tsv` |
| 2. Estado dos 91 balões | `BALOES_91.tsv` (+ `capturas/baloes/` JP, EN e JP×PT) |
| 3. Estado dos títulos do Álbum | `ALBUM_71.tsv` |
| 4. Sincronização do envpsp | `ENVPSP_SINCRONIZACAO.tsv` |
| 5. Inventário e resultados das imagens | `IMAGENS_TEXTO.tsv` (+ `capturas/imagens/`) |
| 6. Candidata isolada | `CANDIDATA_RECURSOS/` (balões, imagens, `album.tsv`, `envpsp.tsv`, `MANIFESTO.tsv`, LEIA-ME) |
| 7. Testes e diferenças | §6, `TESTES_PPSSPP_F14.tsv`, `evidencias/verificacao_iso_f14.txt`/`.json`, `capturas/testes/`, `evidencias/execucoes/` |
| 8. O que permanece em japonês e por quê | `PERMANECE_EM_JAPONES.tsv` |
| Reprodução | `scripts/` (decisões, geradores, verificação, roteiros do PPSSPP) e `_trabalho/` (mapas, medidas) |
