# Auditoria gráfica completa dos dois discos (21–22/11)

Escrito para o Mike.

A auditoria é só diagnóstica:
- nenhuma imagem foi refeita;
- nenhum recurso aprovado foi alterado;
- nenhuma ISO foi criada;
- a entrega do D1 continua intacta (md5 53eab298).

Únicas mudanças: o manifesto de 22/11 (correção autorizada dos destinos do ICON0 e do PIC1) e os registros pedidos.

## 1. Escopo efetivamente examinado

### Enumeração

Feita direto dos arquivos dos jogos (`scripts/enumerar.py`, `enumerar_pt.py`, `agrupar.py`):

| | Disco 1 | Disco 2 |
|---|---|---|
| Texturas GIM no RES.DAT (JP) | 13.649 ocorrências | 13.803 |
| GIM no first.dat | 14 | 14 |
| PNG no first.dat (ícones/fundo dos **dados salvos**: save/ICON0, ICON1, PIC1) | 3 | 3 |
| PNG da raiz da ISO (ICON0 e PIC1, raiz e INSDIR) | 4 | 4 |
| Vídeos .pmf (quadros a cada 2 s) | 4 | 3 |
| **Recursos** (textura global + cópias por cena = 1 recurso) | **1.751** | **2.790** |
| **Ocorrências** nos arquivos | **13.676** | **13.829** |
| Conteúdos visuais distintos (JP ∪ EN, 2 discos) | 3.703 no total | |

### Lacunas encontradas no levantamento

- **Leitor GPDA:** o leitor estrito e o levantamento de 17/11 pulavam os 906 (D1) e 941 (D2) contêineres de `image_charactor`, que têm a tabela de nomes ilegível. A auditoria de 17/11 contou 2.072/1.810 texturas, contra 13.649/13.803 reais. Os sprites estavam fora; agora entraram.
- **PNG dentro do first.dat:** os ícones dos dados salvos nunca tinham entrado em inventário.
- **Outras folhas:** as que não são GIM foram identificadas uma a uma. São coordenadas de sprites, `.vol`, `.hca` (áudio), `.mtn`/`.moc` (Live2D), listas de texto e o seekmap. Nenhuma é imagem (`dados/outras_folhas.tsv`).

### Conferência visual

- 48 folhas de contato cobrem os 3.068 conteúdos que não são balões de réplica com PT medido (`folhas/contato/`).
- Ampliações 1:1 e 3× dos letreiros (`folhas/ampliacoes/`).
- Folhas dos vídeos (`folhas/videos/`).
- Os 635 balões com PT têm o estado medido pixel a pixel contra os builds.

**Recursos não examinados: 0.**

A igualdade JP × EN não foi usada para excluir nada. Recurso sem cobertura e sem anotação = visto na folha e sem texto.

## 2. Números por disco

**Recurso** = imagem única por chave; **ocorrência** = cada cópia no arquivo.

| | **Disco 1** | **Disco 2** |
|---|---|---|
| Recursos gráficos existentes | 1.751 | 2.790 |
| Examinados | 1.751 | 2.790 |
| Com algum texto | 496 | 395 |
| Com inglês **no JP** | 139 | 126 |
| ↳ com inglês com JP e EN **idênticos** | 137 | 102 |
| Com texto latino/inglês **no EN** (o EN mudou ou o JP já tinha) | 390 | 270 |
| **Traduzido e integrado** (D1: a entrega já tem a versão final) | 22 | 0 (não há ISO oficial) |
| **Aprovado, ainda não integrado** | 327 (no D1: 242 balões e 63 cut-ins "Pegou!", a entrega tem versão anterior) | 194 |
| **Aguardando aprovação/escolha** | 10 | 44 |
| Mantido por **decisão documentada** | 127 | 129 |
| ↳ mantido **em inglês** por decisão | 43 (marcas-d'água, marcas, texto diegético) | 30 |
| ↳ nomes próprios, marcas e logotipos | 48 | 43 |
| **Inglês residual sem tratamento** | **2** (CG201A, "Disc 1") | **1** ("Disc 2") |
| **Japonês residual sem tratamento** | **2** (save/ICON0, save/ICON1) | **12** (INSDIR/ICON0, save/ICON0, save/ICON1 e 9 balões reservados) |
| **Casos duvidosos** (decisão sua) | 6 | 15 |
| Sem texto | 1.255 | 2.395 |
| Não examinados | 0 | 0 |

Arquivos de apoio:
- por recurso: `dados/classificacao_d1.tsv` e `classificacao_d2.tsv`;
- números: `dados/numeros_relatorio.json`;
- ocorrências por classe: no mesmo JSON.

### Quantas imagens ainda precisam de quê

Itens de `PREPARACAO_FINAL_21NOV/PENDENCIAS_GRAFICAS_22NOV.tsv`:

| Tipo | Itens | Arquivos |
|---|---|---|
| Precisam de **localização nova** (não existe PT) | 5 (N1, N2, N3, N5, N6) | 7 |
| Precisam de **decisão** (às vezes seguida de arte) | 14 | 46 |
| Precisam **só de aprovação** (candidata pronta) | 11 | 28 |
| Precisam **só de formalização** | 4 | 10 |
| Correção de registro | 1 | — |

**Definitivamente resolvidos:** 22 (D1) + 327 (D1) + 194 (D2) recursos com PT aprovado. Desses, só os 22 do D1 já estão numa ISO oficial.

## 3. Itens pedidos

### ICON0

- **Destino corrigido:** no manifesto de 22/11, `ISO:PSP_GAME/INSDIR/ICON0.PNG`. A imagem aprovada não mudou.
- **ICON0 da raiz:** só o logotipo, sem legenda, em JP, EN e PT, nos dois discos. Não há o que localizar.
- **O mesmo ícone "インストールデータ" existe também como `first.dat › save/ICON1.PNG`:**
  - no D1, idêntico byte a byte ao INSDIR (o EN traduziu os dois);
  - no D2, idêntico byte a byte ao INSDIR do D2.
- **D2 INSDIR/ICON0:** o EN escreveu, por engano, "SAVE DATA". Nunca entrou no manifesto.
- **Ícone dos dados salvos 「セーブデータ」 (save/ICON0):** nos dois discos, sem PT.
- Folhas: `folhas/SISTEMA_D1_ICON0_PIC1_save.png`, `SISTEMA_D2_…`.

### PIC1

Conferido nos dois discos:

| | D1 | D2 |
|---|---|---|
| Raiz e INSDIR | idênticos, md5 6d2508fa | idênticos, md5 5bd49e80 |
| Dimensões | 480×272 | 480×272 |
| Função | fundo no menu do PSP | idem |
| EN | trocou os dois pelo mesmo arquivo | idem |

- O manifesto agora cobre os dois destinos, com a mesma candidata, que continua **aguardando avaliação**.
- Há um 3º lugar idêntico, `first.dat › save/PIC1.PNG` (fundo dos dados salvos), que ficou fora e aguarda decisão (N7).

### Records e derivados

- **CUT_ORN102/103/120/149:** a arte de cada cut-in é a do ícone 128 aprovado (Δ médio 2,0–2,6 níveis, que é paleta P8) com o "Pegou!" final.
- **Pequenos 102/103/120:** a derivação documentada a partir do 128 aprovado os reproduz **byte a byte** (0 px de diferença). O 149 vem do script da arte do Mike.
- **Os 8 arquivos precisam só de formalização** (`FORMALIZACAO_4` e `FORMALIZACAO_5`).
- **ORN100/101 (はい/いいえ):** achado novo. O PT vem só do construtor, sem aprovação registrada; em 04/11 você não concordou.

### et_bg / et_bg2

Folha: `folhas/ET_BG_tres_ocorrencias.png`.

| Ocorrência | Tela | PT atual nos builds | Candidata do manifesto |
|---|---|---|---|
| D1 et_bg | fundo de Extras do D1 (arte Meruru) | entrega e candidata 13/11: JP + "_Extras" | romanização pixel a pixel, aprovada visualmente em 20/11 |
| D2 et_bg | fundo de Extras do D2 (arte Alpha) | F14: JP + "_Extras" | **cópia do lettering do EN, sem "_", fora do padrão aprovado** |
| D2 et_bg2 | fundo de Extras do D2, variante com Meruru e Alpha | F14: JP + "_Extras" | mesmo padrão do D1, tipografia aprovada em 20/11 |

- **Hipótese não comprovada:** o et_bg2 acompanha o et_icon2, que tem 7 ícones (mais "Cenários extras"); o et_bg acompanha o et_icon, com 6. Conferir no PPSSPP.
- Nenhum dos três contém inglês propriamente dito: o cabeçalho é o título do jogo romanizado + "omake", que o padrão aprovado mantém.
- O D2 et_bg precisa receber o lettering aprovado (D3).
- **Registro errado:** a linha do D2 et_bg no manifesto traz o texto de aprovação do D1 (R1).

### bd_thelp01

- A candidata corrigida de 20/11 é a mesma nos dois discos (md5 2349a899), porque o JP é idêntico.
- O PT atual (construtor) também é igual na entrega e na F14.
- Folha: `folhas/BD_THELP01_escolha.png`.
- Depois da sua escolha: 2 linhas no manifesto (D1 e D2), destino `RES.DAT image_block/title/bd_thelp01.gim`.

### Inglês e japonês que nenhuma lista anterior tinha

| Item | Disco | Onde | Texto |
|---|---|---|---|
| N1 | D1 | CG201A | "Changing Perspective / Another Story if route", cartão verde do D1. **Correção de 22/11: É EXIBIDA** (bloco 212 no início de 7 cenas de abertura de rota; 7 cópias nas pastas dessas cenas). A primeira verificação só olhou o bloco 213 e a listagem das cópias foi cortada |
| N2 | D1 e D2 | sg_title_disc | "Disc 1/2" |
| N3 | D1 | save/ICON0 | ícone dos dados salvos |
| N5 | D2 | INSDIR/ICON0 | ícone dos dados de instalação |
| N6 | D2 | save/ICON0 e save/ICON1 | ícones dos dados salvos |

Itens que pedem decisão:
- palco 「きりりん＆くろにゃん 劇場」 (BG90A);
- cartão de pontos 田村屋 nos cut-ins CUT_PCUT06–10;
- ORN199 「槇島沙織」 (uso não determinado; correção de 22/11: a ausência de cópia por cena não prova nada para ícones O.R.E., que são globais);
- "1up";
- START/SELECT;
- cartões de nome e créditos dos vídeos OP/ED (a auditoria de 17/11 não tinha olhado os quadros).

### Mantidos por decisão documentada

Aplicação das regras do FORMATOS.md e da lista de 13/11:
- marcas-d'água Backlog, Flowchart, Load, O.R.E.List, Option, Save, System, Album, Music, Scene e Omake Scenario;
- logotipos e copyright;
- ícones O.R.E. do D1 (25/10);
- texto diegético: placas, lojas, 「桐乃」, a tela 「しすしす」 das CG130–135, AVIO, Sof…, COMIC INUNOANA, o player com menu em inglês.

O inventário completo está em `classificacao_d*.tsv`, coluna `motivo`.

## 4. Fidelidade gráfica

Reaproveitei as auditorias anteriores e não reabri nada aprovado.

- **Transparência:**
  - fora da zona do texto, silhueta e fundo ficam em 0–10 px de borda;
  - exceções conferidas à vista: o brilho da marca-d'água aprovada de ORN102/103 e pontos de paleta;
  - mapas em `folhas/transparencia/`.
- **Cor fora do texto:** degradê aprovado e requantização P8, sem perda visível. A entrega de 01/11 tem o mesmo comportamento.
- **Versões antigas:**
  - todas as 548 linhas do manifesto de 22/11 conferem por hash;
  - nenhuma versão antiga referenciada;
  - na integração, o construtor fica sobreposto pelo manifesto. As imagens só do construtor e sem aprovação estão na lista (A5, A8, A11 e D1).
- **Defeito comprovado novo:** nenhum.
