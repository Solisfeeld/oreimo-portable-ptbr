# T-8 — Correção completa das Dicas O.R.E. (D1 + D2) — 17/12/2026

> **17/12 (tarde) — atualização.** A v2 foi APROVADA VISUALMENTE pelo Mike (`AG/PROMPT_MIKE_17DEZ_T8_APROVACAO_V2_ENCERRAMENTO.md`) e está
> protegida em `AG/T8_APROVADO_V2_17DEZ/`. As duas verificações que faltavam foram feitas:
> * barra do Record com as 5 palavras-chave: `barra_record_17dez/LEIA-ME.md`, 0 px × entrega;
> * OpenGL 2× das 9 páginas de título longo: `AG/T8_REVISAO_LINGUISTICA_17DEZ/gl2x_titulos_longos_D1/`.
> Antes do encerramento, o Mike pediu uma revisão linguística das 165 páginas. A candidata **v3** está em `AG/T8_REVISAO_LINGUISTICA_17DEZ/`.
> O T-8 continua PENDENTE.

Pedidos: `AG/PROMPT_MIKE_17DEZ_T8_CORRECAO_COMPLETA_DICAS_D1_D2.md` (00h28) e
`AG/PROMPT_MIKE_17DEZ_T8_EXECUCAO_IMEDIATA_SEM_HORARIO.md` (execução imediata, sem restrição de horário).
(AG = `traducao/AUDITORIA_GLOBAL_06DEZ`.)

**Estado: CORREÇÃO APLICADA SÓ EM ISOs DE TESTE. T-8 continua PENDENTE da conferência e da aprovação visual do Mike.**
- Nada foi promovido.
- A entrega do D1 continua `entrega/Oreimo_Disco1_PTBR.iso` (md5 1ea0b2ba…), conferida depois dos testes.
- Os `envpsp.tsv` oficiais (D1 31/10, D2 06/12) não foram alterados.
- Nenhum manifesto nem a A3 foram tocados.

> **Atualização 17/12 (tarde), pedido `AG/PROMPT_MIKE_17DEZ_T8_CINCO_PAGINAS_REDACAO.md`:**
> - O Mike considerou a diagramação DEPOIS visualmente satisfatória.
> - As 5 páginas de redação compactada foram revisadas contra o JP, o EN e o PT vigente:
>   - 4 receberam redação nova: D1 2533; D2 2610, 2611, 2614;
>   - a 2700 ficou com a compactada, que só reordena a 1ª frase.
> - **ISOs v2:** `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez_v2.iso` (b676d4c6…) e `…D2_TESTE_T8_DICAS_17dez_v2.iso` (0c2d0a56…).
>   As outras 161 páginas são idênticas.
> - Textos completos, análise e capturas (sw 1× + OpenGL 2×): `cinco_paginas_17dez/LEIA-ME.md`.
> - O §2.1 abaixo descreve a v1 (histórico).

## 1. ISOs de teste (para abrir no PPSSPP)

| Disco | ISO de teste | md5 | Base (inalterada) | O que muda |
|---|---|---|---|---|
| D1 | `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez.iso` | 0a2dfc09… | entrega 1ea0b2ba… | `envpsp.dat` (sha256 31c69584…) + `EBOOT.BIN` (sha256 47b3286a…) |
| D2 | `build/iso_teste/Oreimo_D2_TESTE_T8_DICAS_17dez.iso` | f3275816… | `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso` 0f8c3adc… | só `envpsp.dat` (sha256 f12cb2f2…) |

**Como as ISOs foram montadas** (`AG/scripts/t8_iso_teste_17dez.py`):
- Antes de trocar, o script provou que o `envpsp.tsv` oficial, com o mesmo ajuste `--hud` da A3, reproduz byte a byte o `envpsp.dat` da base.
- Depois da troca: os arquivos trocados são lidos de volta, os outros 26 arquivos são idênticos e o md5 da base não muda.
- Relatórios: `ISO_TESTE_D1.json` e `ISO_TESTE_D2.json`.

**Regressão do D1** (`testes/verificar_recursos_finais.py` na ISO de teste): 14/17, as mesmas 3 falhas da entrega/EXP já explicadas em
`AG/VERIFICADOR_14_17_D1_07DEZ/LEIA-ME.md` (G1, G3, M1). No M1, as diferenças novas são o `EBOOT.BIN` e o `envpsp.dat`, que são justamente
as mudanças do T-8. C1 (cenas, ids de voz e saltos) e áudio: OK.

**Onde olhar no jogo:**
1. Na partida, L abre a Lista O.R.E. e ○ abre a página de Dicas.
2. Direcional → vai para a próxima página, R para a próxima palavra-chave, L para a anterior.
3. Com a barra do Record na tela, L abre direto as Dicas daquela palavra.

## 2. Padrão aplicado (o aprovado em 16/12)

- **Título:** escala 0,82 em y 42.
  - Só os 5 títulos longos do D1 vão em 2 linhas, com passo de 28 px: No. 06, 08, 18, 46 e 64.
  - O No. 22 cabe em 1 linha (x 290) e ficou em 1 linha.
- **Descrição:** escala 0,7 e passo de 24 px.
  - Com título de 1 linha, a descrição começa em y 80.
  - Com título de 2 linhas, começa em y 108. Isso dá uma única linha em branco entre o título e a descrição.
- **Larguras:**
  - as 4 primeiras linhas da descrição vão até 360 u, que termina em x ≤ 294; a figura começa em x 296;
  - as linhas abaixo da figura vão até 580 u;
  - o máximo é de 7 linhas. Com título de 2 linhas, são 3 + 3.
- **Quebras:** naturais, sem preposição, artigo ou nome solto no fim da linha.
  - Usam o mesmo algoritmo e a mesma fonte calibrada do E4 (`e4_revisao_dicas`).
  - A ※ fica na última linha, com linha em branco antes, como no JP.
- Gerador: `AG/scripts/t8_dicas_layout_17dez.py`.
- Saídas:
  - tabela página a página: `DIAGRAMACAO_DICAS_D1_D2.tsv`, com o PT vigente, o PT do T-8, as larguras e a origem de cada página;
  - `envpsp_D1_T8.tsv` e `envpsp_D2_T8.tsv`: só o campo pt muda; foram conferidos por ida e volta.

| | D1 | D2 |
|---|---|---|
| páginas das Dicas | 87 | 78 |
| rediagramadas, mesmo texto (só quebras) | 76 | 74 |
| aprovadas em 16/12 (título em 2 linhas) | 9 | — |
| já corretas, mantidas sem mudança | 1 (No. 03 p1) | 0 |
| **texto reformulado (redação E4): AGUARDA DECISÃO EDITORIAL DO MIKE** | 1 | 4 |

**Universo real.** Além das 156 páginas da lista anterior, outras 8 também invadiam a figura e foram corrigidas:
- D1: 2518, 2519, 2527, 2536, 2537, 2565 e 2572;
- D2: 2586.

Elas tinham ficado fora do levantamento do E4 por causa do filtro antigo (2 ou mais `_` no JP; o D1 começava em 2520). As medidas
reais do ANTES estão no §4.

### 2.1 Conflito com "traduções integralmente preservadas": 5 páginas

O texto atual destas 5 páginas não cabe em 7 linhas dentro da área permitida:
- uma 8ª linha cairia no rodapé (y 248 > 244);
- linhas mais largas chegariam a x 470–484, sobre a moldura.

Por isso, a ISO de teste usa nelas a **redação compacta do E4**, que é texto alterado. Ela não está aprovada e é decisão sua.

| Página | Texto vigente | Texto na ISO de teste |
|---|---|---|
| D1 No. 05 p1 (2533) | Atividade de estudo fora da escola, um dos encerramentos dos três anos do colegial: quatro dias e três noites percorrendo Kyoto. Que eu tinha esquecido completamente, vocês sabem, né? O evento principal da viagem, mais do que o contato com a região e a história do lugar, é falar de quem a gente gosta com os amigos depois do toque de recolher. | Excursão de estudos, um dos eventos finais dos três anos do colegial: quatro dias e três noites por Kyoto. Que eu tinha esquecido por completo, vocês sabem, né? O evento principal da viagem, além do contato com a região e da história do lugar, é falar de quem a gente gosta com os amigos depois do toque de recolher. |
| D2 No. 08 p1 (2610) | Convidar Manami, a amiga de infância com quem comecei a namorar há pouco. Este ano nós dois somos vestibulandos... bom, eu estou na faixa de aprovação, e a Manami também parece tranquila. O último verão do ensino médio, que só acontece uma vez—não é má ideia criar uma lembrança agora. Mas convidar assim, de propósito, dá uma vergonha... | Convidar a Manami, amiga de infância e namorada há pouco tempo. Este ano somos os dois vestibulandos... bom, eu estou na faixa de aprovação, e a Manami também parece tranquila. Último verão do colegial, que é um só—não é má ideia criar agora uma lembrança de verão. Mas convidar assim, todo formal, dá vergonha... |
| D2 No. 08 p2 (2611) | Depois de finalmente entrarmos na faculdade, graças à gentileza do avô da Manami fomos viajar para Kyoto. Eu, aflito com a nossa relação que não avançava, topei sem pensar duas vezes... —quem diria que estava tudo na palma da mão do vovô. Bom, graças a isso confirmamos o que sentimos um pelo outro... então ao menos um obrigado eu vou dar. | Enfim universitários, graças à gentileza do avô da Manami fomos viajar para Kyoto. Eu, bem aflito com a nossa relação que não avançava, topei sem pensar duas vezes... —quem diria que o vovô tinha tudo na palma da mão. Bom, graças a isso cada um confirmou o que sente pelo outro... então ao menos um obrigado eu dou. |
| D2 No. 09 p1 (2614) | Convidar a minha namorada, a Lovely My Angel Ayase-tan. ......Ei, você aí, não vem dizer que é nojento. No outono, em plena temporada de vestibular, vamos ter menos tempo pra nos ver, então a ideia é juntar um monte de lembranças neste verão. Chegou um e-mail dizendo que o trabalho dela acaba logo, então vou buscá-la e, de quebra, convidar como quem não quer nada. | Convidar a minha namorada, Lovely My Angel Ayase-tan. ......Ei, você aí, nada de "nojento". No outono, em pleno vestibular, vamos nos ver menos, então o plano é encher este verão de lembranças. Ela avisou por e-mail que o trabalho já vai acabar: vou buscá-la e aproveito pra convidar como quem não quer nada. |
| D2 No. 34 p2 (2700) | Pelo visto, os carimbos deste cartão a própria Manami se dá ao trabalho de carimbar à mão toda vez que fica feliz. Bom, do meu ponto de vista é praticamente automático, mesmo... Aliás, já começou com carimbo demais. Assim os pontos enchem rapidinho e... não, melhor não pensar mais nisso. Não vou conseguir olhar a Manami na cara. | Pelo visto, a própria Manami se dá ao trabalho de carimbar este cartão à mão toda vez que fica feliz. Bom, do meu ponto de vista é praticamente automático, mesmo... Aliás, já começou com carimbo demais. Assim os pontos enchem rapidinho e... não, melhor não pensar mais nisso. Não vou conseguir olhar a Manami na cara. |

A D2 No. 34 p2 só reordena a 1ª frase; o resto é igual. Sem a sua aprovação, estas 5 páginas não entram em nenhum build definitivo.

### 2.2 Ajuste de diagramação no D1 2720 (No. 61 p1)

A regra da ※ deixa a nota na última linha disponível. Isso reduz as linhas em branco antes dela de 3 para 2, como no JP; o texto é o mesmo.

## 3. EBOOT do D1: título em 2 linhas (alteração localizada)

- Ferramenta: `ferramentas/eboot_dicas_titulo.py`. Ela não está ligada ao `construir.py`; só o script da ISO de teste a usa.
- Diagnóstico de base: `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/DIAGNOSTICO_DEPURADOR_16DEZ.md`.

**Ponto de entrada**
- A única mudança no código original é em 0x6b9f8, a chamada exclusiva do título das Dicas (provada no jogo em 16/12).
- Ali, `jal 0x80494` passa a ser `jal 0x21b150`. A relocação R_MIPS_26 que já existe continua somando a base.

**Código novo** (79 instruções, 316 B, em 0x21b150–0x21b28c)
- Sem U+000A no título, grava o y da descrição = y base (80) e salta para a rotina original com os registradores intactos. Essas palavras-chave ficam exatamente como antes.
- Com U+000A:
  1. desenha a 1ª linha em y e a 2ª em y + 28, com a mesma escala, cor, sombra e argumentos;
  2. muda só início/fim do objeto da string durante cada desenho e devolve os valores originais;
  3. grava o y da descrição = 108.
- O laço da descrição relê esse valor a cada linha. O único leitor é 0x6bae8, alcançável só depois do título.

**Área usada: 0x21b148–0x21b7b8 (1.648 B)**
- O conteúdo original são strings de código de erro do middleware CRI ("E2010022303"…). O sha256 começa por 4d0ac46b19ef6fa2, igual no EN decifrado e no EBOOT da entrega; a ferramenta recusa aplicar se o sha256 ou o `jal` original forem diferentes.
- **Prova estática** (`AG/scripts/t8_area_eboot_17dez.py` → `area_eboot_candidatas.json`): nenhuma das 111.483 relocações aponta para a faixa (nem `jal`, nem par HI16/LO16, nem R_MIPS_32), e nenhuma relocação está dentro dela.
  - A análise de alcançabilidade do código deu 0 funções mortas: todo o código é alcançável. Por isso a área escolhida é de dados.
- **Verificação complementar** (`AG/scripts/t8_area_ancora_17dez.py` → `area_eboot_ancora.txt`):
  - 0 acessos por âncora + deslocamento caem na faixa;
  - as strings vizinhas, referenciadas, são passadas uma a uma às rotinas de erro 0xc69d8/0xc685c;
  - os "INDEXADO" do filtro bruto são movimentos de registrador em funções seguintes (conferidos no desassembly).
- **Prova no jogo** (s09, ISO da entrega; memcheck só de registro na faixa inteira, RAM 0x08A1F148, 0x670 B): ao longo da tela-título, do carregamento do save, de diálogo, da Lista O.R.E. e das 87 páginas das Dicas, os únicos acessos vieram do carregador (Memset/MemInitU/ELFLoad, nos 2 resets). O jogo não leu nem escreveu nada na faixa.
  - Na s16 houve 0 acessos, mas sem reset, ou seja, sem o controle positivo do carregador. A prova válida é a da s09.

**Testes na ISO de teste do D1** (s10)
- **Código e dado novos na RAM:** o código está em 0x08A1F150, sem alteração do carregador; o y global é 80.
- **Acessos à faixa:** o memcheck sem o dado não registrou nenhum acesso do jogo.
- **Taxa de uso do dado em 5 s** (cerca de 1 por quadro a 30 fps):

  | Tela | Acessos em 5 s |
  |---|---|
  | Dicas No. 06 (2 linhas) | 149 |
  | Dicas No. 05 (1 linha) | 150 |
  | Lista O.R.E. | 0 |
  | Diálogo | 0 |

  Não há custo fora das Dicas.
- **Alternância 1 ↔ 2 linhas:** a sequência 05 → 06 → 06 p2 → 07 → 06 → 05 → 06 deu 0 px de diferença na área da página em relação às capturas da varredura. A descrição volta a y 80 sempre que o título tem 1 linha.
- **Lista O.R.E.:** 8 telas, 64 entradas, ANTES × DEPOIS. As palavras-chave são idênticas, inclusive as que têm U+000A, que tem 0 px de largura. Só muda a marca NOVO → ★ das entradas já vistas (x 56–74).
- **Barra do Record** (s12b, checkpoint `build/checkpoints/T8_16dez_slot6_BKIR0058A_bloco81`): 0 px de diferença em relação à entrega na barra inteira. As Dicas do No. 21 abertas pela barra mostram a diagramação corrigida.
- **Estabilidade:** nenhum travamento em 4 sessões completas com as ISOs de teste (s10, s12b e s17 no D1; s14 no D2). O log do PPSSPP tem as mesmas 8 mensagens de erro/aviso da sessão com a entrega (s16: módulo 0x308, sceMp4, fonte zh_gb, sceMpeg, threads 347/385). A única a mais, na s17, é o fechamento do socket do servidor de comandos ao sair.

## 4. Medidas reais nas capturas do PPSSPP

As capturas são de software 1×, com estabilidade conferida: a tela é recapturada a cada 0,8 s até duas capturas seguidas iguais.

**Sessões**

| Sessão | Disco | Conteúdo |
|---|---|---|
| s16 | D1 | ANTES (entrega) + SEM TEXTO |
| s17 | D1 | DEPOIS |
| s15 | D2 | ANTES (EXP) + SEM TEXTO |
| s14 | D2 | DEPOIS |

As 4 sessões estão em `testes/visuais/T8_17dez/`.

**Método**
- Tinta = |captura − captura SEM TEXTO| > 48, em que a captura SEM TEXTO tem as escalas 0,82/0,7 zeradas na RAM e depois restauradas, com 0 bytes diferentes.
- Na figura, a medida cobre a caixa inteira (x 296–423, y 40–167), inclusive as áreas transparentes.
- No rodapé, verifica-se que nenhuma linha de texto chega a y ≥ 244 e que a faixa y 244–253 é idêntica entre ANTES e DEPOIS.
- Os rótulos "Anterior/Próximo/Voltar" (y 254–267) têm animação de entrada e foram excluídos.
  - Nos D1 No. 06 p2, D1 No. 54 p1 e D2 No. 55 p1, a diferença está só ali, conferida na imagem.

**Resultados**

| | D1 ANTES | D1 DEPOIS | D2 ANTES | D2 DEPOIS |
|---|---|---|---|---|
| páginas com letra sobre a figura ou o rodapé | 84 de 87 | **0 de 87** | 78 de 78 | **0 de 78** |
| maior x de letra ao lado da figura | — | 294 | — | 294 |
| última linha de tinta (rodapé começa em 244) | — | y 241 | — | y 237 |
| faixa y 244–253 igual ao ANTES | — | 87/87 | — | 78/78 |

- Geometria do DEPOIS: título em y ≈ 44 e 2ª linha a +28; descrição a 81 + 28 × (linhas do título − 1); passo múltiplo de 24.
  - Os avisos "passo 28/26/22" (D1 No. 46, D2 No. 31, 42 e 54) são linhas sem letras altas, com o topo da tinta mais baixo; foram conferidos na imagem.
- Razão de tinta DEPOIS/ANTES fora de 0,9–1,1 em 8 páginas:
  - em todas elas, o ANTES tinha letra sobre a figura, onde a tinta só conta em parte;
  - a D2 No. 09 p1 tem a redação E4, que é mais curta;
  - nenhuma captura incompleta.
- Arquivos: `MEDIDAS_REAIS_D1.tsv` e `MEDIDAS_REAIS_D2.tsv`.
- Contagem de tentativas por página:
  - D1: ANTES 79 páginas estáveis na 1ª, SEM TEXTO 83, DEPOIS 85;
  - D2: ANTES 74, SEM TEXTO 77, DEPOIS 76;
  - o resto estabilizou entre a 2ª e a 4ª tentativa.
- As capturas da 1ª rodada (espera fixa) tinham páginas pegas no meio da digitação. Foram descartadas e estão guardadas em `capturas_rodada1_espera_fixa/` das sessões s09, s10, s13 e s14. Elas não são resultado.

## 5. Capturas para conferência (`conferencia/`)

- **Pares ANTES × DEPOIS 1:1:** `pares_1x/D<d>_No<NN>_p<k>_ANTES_x_DEPOIS.png`, para as 165 páginas.
  - O ANTES (vigente) fica à esquerda e o DEPOIS (ISO de teste) à direita; os destaques têm o motivo escrito no rótulo.
  - **Destaques:**
    - as 9 páginas dos títulos longos: D1 No06 p1–3, No08 p1–2, No18 p1–2, No46 p1, No64 p1;
    - D1 No21 p1 (Tratar como estranho) e No22 p1 (Irmão mais velho da Kirino, não é?);
    - D2 No50 p1 (ORN149 PODRE);
    - as 5 páginas da redação E4;
    - D1 No61 p1 (regra da ※).
- **`GERAL_D1_DEPOIS_todas_as_paginas.png`** e **`GERAL_D2_DEPOIS_todas_as_paginas.png`:** o resultado, com todas as páginas.
- **`DIAGNOSTICO_D1_ANTES_todas_as_paginas.png`** e **`DIAGNOSTICO_D2_ANTES_todas_as_paginas.png`:** o estado vigente, marcado como "DIAGNÓSTICO, NÃO é resultado".
- Gerador: `AG/scripts/t8_folhas_conferencia_17dez.py`. As capturas em PNG estão sem recompressão.

## 6. Integridade e restauração

**ISOs** (md5 conferido depois dos testes)
- entrega do D1: 1ea0b2ba…;
- EXP do D2: 0f8c3adc…;
- ISOs de teste do T-8: as do §1.

**Arquivos oficiais intocados:** `envpsp.tsv` do D1 e do D2, manifestos e A3.

**Sessões no PPSSPP**
- Cartão: igual a `build/checkpoints/T8_CARTAO_ANTES_TESTE_MEMORIA_16dez` depois de cada sessão.
- Escalas zeradas para o SEM TEXTO: restauradas com 0 diferenças, registro `t8_dep_original_RESTAURADO.json` em cada sessão.
- Configuração: só a isolada.
- Processos: nenhum PPSSPP aberto no fim.

## 7. Para promover (só com a sua aprovação)

1. Copiar os `envpsp_D*_T8.tsv` para os `envpsp.tsv` oficiais, com backup, conforme a sua decisão sobre as 5 páginas do §2.1. Se recusar a redação, é preciso decidir outra forma de caber.
2. Ligar `eboot_dicas_titulo.aplicar` ao build do D1.
3. No D2, nada de EBOOT: os títulos já cabem em 1 linha (o maior chega a x 281).
4. Gerar as ISOs consolidadas com o 22NOV_aq e as demais reservas.
