# T-4 — "Disc 2" e o nome do 『データ連動特典』 no aviso 3214 (D1) / 3254 (D2) — apresentação (17/12/2026)

Pedido: `AG/PROMPT_MIKE_17DEZ_T3_APROVACAO_A_T4.md`. Nada foi alterado. Aguarda a escolha do Mike.

## 1. Inventário completo (envpsp.tsv oficiais dos dois discos)

O `ED` §4 (12/12) citava só o D1 3214. O mesmo aviso existe no **D2 3254**, com o mesmo JP e o mesmo PT.

**『データ連動特典』 aparece em 14 tokens:**

| Nome em PT | Tokens |
|---|---|
| **"Bônus de Integração"** | D1 3214 e D2 3254 (os únicos diferentes) |
| "Bônus de conexão de dados" | D1 4706, 4707, 4714, 4715, 4716, 4717; D2 4757, 4758, 4765, 4766, 4767, 4768 |

- **『データ連動』:** é "Conexão de dados" / "conectar dados" em todos os tokens (3214/3254, 4703/4754, 4705/4756, 4706/4757…).
- **Ｄｉｓｃ１／Ｄｉｓｃ２:** o JP usa a palavra latina em todos os 20 tokens dos dois discos, e o PT usa "Disc 1" / "Disc 2" em todos:
  - nomes e descrições dos dados salvos e de instalação (8, 10, 4540/4591, 4542/4593);
  - a tela de Conexão de dados ("Disc 1 / Jogo anterior / Voltar", 4709/4760);
  - "Lendo dados salvos do Disc 1" (4712/4730, 4763/4781);
  - 4715/4766;
  - o 3214/3254.

## 2. Contexto

- **D1 3214.** É o 2º aviso ao abrir o Álbum com as CGs de evento completas: vem depois do 3213 (T-3) e antes do 3215 (T-2).
  - Foi visto no jogo na s97 (EXP do D1, igual à entrega nesse texto): `capturas/D1_3214_album_s97_EXP_1x.png`.
- **D2 3254.** Mesmo aviso no Álbum do D2. Não foi visto no jogo.
- **A Conexão de dados se faz no Disc 2.** O D2 lê os dados salvos do Disc 1 ou do jogo anterior e libera o bônus. Foi vista na s99:
  `capturas/D2_4765_conexao_s99_EXP_1x.png`.

| | Texto |
|---|---|
| JP | イベントＣＧを鑑賞中に、□ボタンで再生できます。＿※この状態で、Ｄｉｓｃ２で『データ連動』すると_『データ連動特典』が開放されます。 |
| Literal | Durante a visualização da CG de evento, pode-se reproduzir com o botão □. ※ Neste estado, fazendo a 『conexão de dados』 **no** Disc 2, o 『bônus de conexão de dados』 é liberado. |
| EN (D1) | Press square while viewing Event CG to replay._In this situation, if you simultaneously use Disk2 data,_then you will get the special privilege. |
| EN (D2) | When viewing CG, press □ button to play commentary.＿※In this situation, if you perform Data Import in Disc 2, _you will unlock Data Import Special. |
| PT atual | Ao ver uma CG de evento, aperte □ para reproduzir.＿※Fazendo a "Conexão de dados" com o Disc 2_neste estado, o "Bônus de Integração" é liberado. |

**Problemas do PT atual:**
1. **"Bônus de Integração"** é o único nome diferente dos outros 12 tokens do mesmo bônus.
2. **"com o Disc 2"**: o JP diz Ｄｉｓｃ２**で**, isto é, a conexão é feita **no** Disc 2. "com o Disc 2" pode ser lido como se o Disc 2 fosse o
   dado a conectar, e é o contrário: o D2 lê o save do D1. O EN do D2 diz "in Disc 2".
3. **Ordem:** o JP abre com この状態で ("neste estado"). O PT põe "neste estado" no meio, depois da quebra.

## 3. Alternativas (mesma mudança no D1 3214 e no D2 3254; a 1ª linha só muda na C)

As linhas são fixas (`_` / `＿` no TSV). O construtor não requebra o envpsp. A largura foi estimada pela captura s97, onde a linha mais
longa hoje ocupa 292 px. As estimativas abaixo têm erro de ±3 %. Todas cabem com folga na faixa de 480 px.

| | Linhas 2–3 | Largura estimada |
|---|---|---|
| **A (mínima)** | ※Fazendo a "Conexão de dados" com o Disc 2 / neste estado, o "**Bônus de conexão de dados**" é liberado. | 260 / 315 px |
| **B (recomendada)** | ※Neste estado, fazendo a "Conexão de dados" **no** Disc 2, / o "**Bônus de conexão de dados**" é liberado. | 318 / 241 px |
| **C** | igual à B; a 1ª linha passa a "Ao ver uma CG de evento, reproduza com o botão □." (como o 4714/4765) | 299 / 318 / 241 px |

- **A** corrige só o nome do bônus e mantém o "com o Disc 2".
- **B** corrige o nome e a preposição e segue a ordem do JP (この状態で → Ｄｉｓｃ２で → 特典). A quebra cai no mesmo ponto do JP
  (depois de すると).
- **C** acrescenta uma mudança de estilo que não é necessária: "aperte □ para reproduzir" está correto. Só a apresento porque o
  4714/4765 diz a mesma coisa com outra redação.

**"Disc 2" × "Disco 2" — recomendação: manter "Disc 2"** (nenhuma mudança).
- O JP usa Ｄｉｓｃ em todos os 20 tokens, e o PT já é uniforme ("Disc 1"/"Disc 2").
- Trocar por "Disco" exigiria mudar os 20 tokens, inclusive os nomes dos dados salvos e de instalação e a tela de Conexão.

## 4. Se for aprovada

- **Aplicação:** o `pt` (+ NT) do D1 3214 e do D2 3254 seria alterado nos `envpsp.tsv` oficiais, com backup.
- **Registros:** `APROVACOES_EDITORIAIS_D1.tsv` e `APROVACOES_EDITORIAIS_D2_INTERFACE.tsv`.
- **Verificações:**
  - envpsp.dat em memória: só os 2 tokens mudam.
  - Sem conflito com T-2, T-3 e T-8: nenhum desses tokens está nas Dicas.
- **Proteção:** cópia protegida e linha na reserva do 22NOV_aq.
- **Build:** o D1 só muda num build novo. Nenhuma ISO seria construída.
