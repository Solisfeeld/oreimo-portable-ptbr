# T-8 — Diagnóstico pelo depurador do PPSSPP e estratégia de implementação (16/12/2026, noite)

Pedido: `AG/PROMPT_MIKE_16DEZ_T8_APROVACAO_2LINHAS_INVESTIGACAO_DEPURADOR.md`. Diagramação **aprovada visualmente** pelo Mike
(`proposta_titulo_2linhas_16dez/`) e **não reaberta** aqui. O trabalho foi só na RAM do PPSSPP isolado, com a ISO entregue do D1
(md5 1ea0b2ba, só leitura). Não houve mudança permanente no EBOOT nem nova ISO. Toda escrita na RAM foi restaurada e conferida byte a byte. O
cartão voltou ao estado de antes (`build/checkpoints/T8_CARTAO_ANTES_TESTE_MEMORIA_16dez`, 12/12 SUCESSO), e nenhum PPSSPP ficou aberto.

Os endereços abaixo são do ELF decifrado. Na RAM, o módulo começa em 0x08804000. O D1 usa o EBOOT EN (`build/eboot/EBOOT_en_dec.elf`),
que tem as mesmas instruções do JP nesses pontos. Ferramenta: `AG/scripts/t8_depurador_16dez.py`, com os modos novos `leitores` e `exec`.

## 1. O que desenha a página de Dicas

| Elemento | Rotina | Chamada | Como recebe posição/escala |
|---|---|---|---|
| Título (Dicas) | 0x6aba8 (renderizador da Lista O.R.E./Dicas, pilha 2624 B) | **0x6b9f8** `jal 0x80494` | x [0x170AC] = 55, y [0x170B0] = 42, escala [0x170B4] = 0,82, cores &0x170B8/&0x170BC; a1 = objeto da string-mestre da palavra-chave |
| Descrição (Dicas) | 0x6aba8 | laço 0x6bac8–0x6bb38, **0x6bb10** `jal 0x80494` | a string é dividida em `_` antes do laço; linha i: x [0x170C0] = 56, **y = [0x170C4] (80) + i × [0x170D4] (24)** (carga em 0x6bae8), escala [0x170C8] = 0,7 |
| Linhas da Lista O.R.E. | 0x6aba8 | **0x6afa4** `jal 0x78c04` (direto) | outra chamada |
| Barra do Record (janela "USAR?") | **0x6d90c** (outra função) | **0x6dc98** `jal 0x80494` | outra chamada |

* 0x80494 desenha uma linha só: chama 0x78c04 duas vezes, primeiro a sombra em (x+1, y+1) e depois o texto. 0x78c04 percorre os
  caracteres pelo comprimento (fim − início)/2 e procura cada glifo. O **U+000A não tem glifo e fica com largura zero**: não quebra a
  linha e não ocupa espaço.
* Os números de layout (envpsp 2799–2813 no D1, 2854–2868 no D2) são variáveis globais. A cópia na RAM fica em 0x08A9C3F4, e o y da
  descrição em 0x08A9C41C. Só 0x6aba8 e o inicializador 0x1d32f8–0x1d3574 os referenciam.

### 1.1 Provas no jogo (pontos de parada de execução, sessão s08)

Cada tela foi observada por 5 s com um ponto de parada de execução em **0x6b9f8**. Os controles positivos usaram o ponto que desenha
aquela tela. Resultado completo em `testes/visuais/T8_16dez/s08_ponto_titulo_sw1x/dep/exec_pontos.txt`; os estados conferidos estão
na folha `folha_estados_ponto_titulo_1x.png`.

| Tela | 0x6b9f8 executa? | Controle positivo |
|---|---|---|
| Jogo com a barra do Record visível | **não** | 0x6dc98 parou (pilha 0x6d90c) |
| Página de Dicas "Tratar como estranho" (No. 21) | **sim** | 0x6bb10 (descrição) parou |
| Lista O.R.E. | **não** | 0x6afa4 parou |
| Página de Dicas No. 22 (outra entrada) | **sim** | — |
| De volta ao jogo, com a barra | **não** | — |

**Conclusão:** o ponto 0x6b9f8 é exclusivo do título da página de Dicas. Um desvio nesse ponto não atinge a Lista O.R.E. nem a barra
do Record. Também não atinge as outras 55 chamadas de 0x80494 nem as 14 outras chamadas de 0x78c04 no EBOOT.

### 1.2 Quem lê a palavra-chave (pontos de parada de leitura, sessão s07)

Foi posto um ponto de parada de leitura no texto da string-mestre "Tratar como estranho". Ele só registrou leituras feitas pelas
próprias rotinas de desenho, por um `memmove` dentro de 0x7857c chamado de 0x78c04:

* barra do Record: 0x6d90c → 0x80494 → 0x78c04, a cada quadro;
* Lista O.R.E.: 0x6aba8@0x6afa4 → 0x78c04;
* Dicas: 0x6aba8@0x6b9f8 → 0x80494 → 0x78c04.

Pilhas completas em `testes/visuais/T8_16dez/s07_janela_record_lf_sw1x/dep/bp_master_{barra,lista,dicas}*.json`. **Todas as telas
observadas desenham a palavra-chave pelo mesmo renderizador 0x78c04**, em que o U+000A tem largura zero.

## 2. U+000A nas telas que reutilizam a palavra-chave (medido)

A sonda foi a palavra-chave com um U+000A logo **depois** do espaço da quebra aprovada ("…chance \nde vencer…"). Ela foi gravada na
RAM antes de a tela aparecer, porque a barra copia a palavra-chave quando surge.

| Tela | Resultado com U+000A | Controle positivo (`_` no 1º espaço, mesmo comprimento) |
|---|---|---|
| Página de Dicas No. 08 e No. 64 (sem patch) | **0 px** de diferença (s06) | `_` visível (teste de 16/12) |
| Lista O.R.E. No. 64; linha No. 08 | **0 px**; tinta 283 = 283 px (s06); cópias novas da lista com o LF achadas na RAM | — |
| Barra do Record ("Tratar como estranho", BKIR_0058A bloco 81) | **0 px** na área do texto (s07). A cópia da barra, em 0x8cc76a0, contém o LF | **660 px**: "Tratar_como" visível (`folha_barra_record_orig_lf_controle_3x.png`) |
| Depois de USAR (ícone USOU!! e diálogo seguinte, 14 quadros) | a palavra-chave não é desenhada em nenhum outro lugar. As diferenças entre as duas partidas vêm só do tempo (piscar, avanço do texto); a área do texto da barra tem 0 px | com `_`, o traço também só aparece na barra |

* A barra do Record usada na prova é a de "Tratar como estranho" (No. 21), a palavra-chave que aparece no checkpoint disponível.
  Nas 5 palavras-chave afetadas, o caminho do código é o mesmo (0x6d90c → 0x80494 → 0x78c04). A barra com os 5 títulos reais entra
  no teste da ISO (§4, passo 5).
* A aquisição da palavra-chave usa a imagem `CUT_ORNk` ("Get!"; FORMATOS §8), e não texto.
* **Risco residual registrado:** só as telas visitadas foram observadas. Uma tela que desenhe a palavra-chave por outro renderizador
  não foi vista. Mitigação: na ISO de teste, manter o ponto de leitura só registrando (sem parar) durante a varredura (§4, passo 5).

## 3. Margem inferior dos Nº 08 e Nº 64 (medida no jogo, s06)

As descrições foram postas com as quebras aprovadas e o y da descrição em 80 → **108** (+28 px, o deslocamento de um título em 2 linhas).

| Página | Linhas da descrição (y da tinta) | Última tinta | Rodapé começa | Folga | Área do ícone | Rodapé |
|---|---|---|---|---|---|---|
| Nº 08 | 109–121, 133–145, 157–169, 181–193, 205–217, 229–241 | **241** | 244 | **2 px** (linhas 242–243) | 0 px | 0 px |
| Nº 64 | 109–120, 133–145, 157–169, 181–193, (linha em branco), 229–241 | **241** | 244 | **2 px** | 0 px | 0 px |

Medidas: `testes/visuais/T8_16dez/s06_depurador_sw1x/dep/margem_medidas.json`; capturas `margem_no08`/`margem_no64`. A folga de 2 px
é real, mas não sobra **nenhuma** linha: um título de 3 linhas ou uma linha a mais de descrição nessas duas páginas passaria do rodapé.
O construtor precisa recusar esse caso (§4, passo 3).

## 4. Estratégia de implementação proposta (nada executado; depende da autorização do Mike)

**Princípio:** um único desvio no ponto 0x6b9f8. Uma string sem U+000A segue exatamente o caminho original, e só os 5 títulos com
U+000A mudam.

1. **Área para o código novo (cerca de 90 instruções, 360 B, mais 1 palavra de dados) — ainda NÃO localizada.** Fatos levantados:
   * o EBOOT é um PRX relocável com 111.483 entradas de relocação;
   * nenhuma função grande ficou sem referência (vtables C++);
   * a área não pode conter posição relocada (o carregador somaria a base ao código novo), a menos que as entradas sejam
     neutralizadas.

   Opções, a provar antes de escrever código:
   * (a) texto ou dados comprovadamente sem uso, como o precedente `TEXTO_LIVRE` do `eboot_pt.py`;
   * (b) uma rotina sem uso, com as relocações internas trocadas por R_MIPS_NONE;
   * (c) ampliar o segmento 1 no fim do BSS.

   Prova exigida: estática (nenhum alvo nem posição de relocação na faixa, nenhuma referência) e no jogo (ponto de leitura e de
   execução sobre a faixa durante a varredura do passo 5).
2. **Código novo** (no `ferramentas/eboot_pt.py`, só no disco 1, com verificação da assinatura dos bytes originais antes de gravar):
   * 0x6b9f8: `jal 0x80494` → `jal ÁREA`. A entrada de relocação R_MIPS_26 desse ponto já existe e continua válida. Os argumentos ficam
     iguais.
   * ÁREA: procura U+000A entre início e fim (obj+12/obj+16).
     * **Sem LF:** grava y_desc = y_base e salta para 0x80494 com os registradores intactos (os outros 59 títulos do D1 e as linhas
       continuam idênticos).
     * **Com LF:** monta na pilha dois objetos temporários (cópia dos 24 B, com início/fim de cada trecho). Chama 0x80494 duas vezes com
       os mesmos argumentos (escala 0,82, cores, sombra, 0(sp) = 0): linha 1 em y e **linha 2 em y + 28**. Depois grava a global do y da
       descrição em 0x08A9C41C = y_base + 28 × nº de LF.
   * y_base é guardado da própria global na 1ª chamada, e não fixado em 80.
   * Endereços absolutos com base 0x08804000, mesma premissa já usada pelo `eboot_pt.py`. O laço da descrição (0x6bac8) não muda: ele
     já relê a global a cada linha, e o título é desenhado antes do laço no mesmo quadro.
   * O D2 não muda, porque nenhum título passa do limite.
3. **Texto:** o envpsp do D1 recebe "espaço + U+000A" só nas 5 palavras-chave, nas quebras aprovadas: 2534, 2542, 2578, 2670 e 2728,
   incluindo a do Nº 06 ("Cachoeira casamenteira / do Kiyomizu-dera"). Para isso:
   * uma representação explícita no `envpsp.tsv` (proposta: `\n` literal, convertido pelo construtor);
   * uma regra no construtor: só palavra-chave com patch pode ter U+000A, no máximo 1 por título, e a página tem de caber até a
     linha 241 (recusar o build se não couber);
   * as descrições com as quebras aprovadas (`medidas_proposta_2linhas.json`).
4. **Prova na RAM antes do arquivo** (proposta): escrever o código na RAM pelo depurador numa sessão isolada e comparar as 9 páginas
   com a simulação aprovada. Ainda não foi feito.
5. **ISO de teste do D1** (só com autorização; ≈ 1,4 GiB):
   * as 9 páginas das 5 entradas, medidas: tinta, 0 px na área do ícone, folga do rodapé ≥ 2 px, quebras iguais às aprovadas;
   * amostra dos outros 59 títulos e das páginas, idênticos byte a byte à entrega nas capturas;
   * Lista O.R.E. e barra do Record com as 5 palavras-chave reais;
   * varredura com o ponto de leitura só registrando, para descobrir outras telas;
   * regressões: `teste_roundtrip_disco1.py`, `verificar_recursos_finais.py`, área segura;
   * conferência visual do Mike em sw 1× e OpenGL 2×.

**Riscos:**
* (i) a área do código ainda não está escolhida;
* (ii) 0x7857c faz `memmove` a partir do início da string, e a cópia de um trecho que não termina no fim do buffer precisa ser provada
  na RAM (passo 4);
* (iii) a folga é de só 2 px nos Nº 08/64;
* (iv) o EBOOT passa a ter uma terceira alteração de código (as outras duas são a fonte e a largura automática).
