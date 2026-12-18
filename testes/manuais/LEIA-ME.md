# Testes manuais do Disco 1 — JP × PT-BR (27/10)

> Para a conferência final, comece por `CONFERENCIA_FINAL.md`. Este guia traz os detalhes das comparações JP × PT.

Tudo aqui roda num PPSSPP **isolado**: a sua configuração e os seus saves (`~/.var/app/org.ppsspp.PPSSPP`) não são
lidos nem alterados — o lançador confere isso e aborta se algo mudar.

## Como abrir

```bash
cd ~/Documentos/Oreimo
# PT-BR (ISO de entrega)
ferramentas/ppsspp/abrir_manual.sh entrega/Oreimo_Disco1_PTBR.iso PT
# JP original
ferramentas/ppsspp/abrir_manual.sh "Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso" JP
```

* Cada versão tem o seu ambiente: `build/ppsspp_manual/PT/` e `build/ppsspp_manual/JP/` (configuração + memory stick).
* Na 1ª abertura, o memory stick recebe uma cópia dos saves preparados (`testes/manuais/saves/NPJH50568`).
* Teclas: as padrão do PPSSPP. Para mudar, use Configurações → Controles dentro dessa janela (fica só no ambiente isolado).
* Para voltar ao ponto de partida: feche o PPSSPP e apague `build/ppsspp_manual/PT` (ou `JP`).
* Não abra junto com um teste automático (o lançador avisa e não abre).

## Save preparado

**Slot 1 = fim de AKYO_0010A.** Carregar → a próxima cena é a Conversa a Dois **AKYO_0020T** (Kirino, no quarto),
com janelas de réplica (balão com □) nos blocos 46, 96 e 144. É o caminho mais curto para ver uma Conversa a Dois.
São saves do próprio jogo (não save states): o **mesmo save carrega nas duas ISOs** (conferido 26–27/10: o save feito na
PT carregou na JP, mesma cena e mesmo bloco).

## 1. Balões de réplica (o que foi mexido nesta rodada)

PT: Carregar → slot 1 → avance; quando a Kirino gritar "Que tanto vocês tão cochichando aí?! Seu pervertido! Morre!",
aperte **□** enquanto o balão estiver na tela → balão **"É um mal-entendido"** (1 linha, 25 px, centralizado no □). O balão entra pela direita e desliza para a esquerda, como no JP.
JP: o mesmo caminho mostra 「誤解なんだ」.

## 2. BOA!! / RUIM! (Dicas da Conversa a Dois) — NÃO reproduzido automaticamente

O que se sabe (fonte: Dengeki Online, versão refinada do jogo): com a opção de dicas ligada, **depois** da decisão numa
Conversa a Dois (replicar com □ ou deixar passar) aparece **Good!!** se a decisão foi a certa e **BAD!** se foi a errada,
com som de quiz (ピンポン / ブブー). A opção **não existe no começo do jogo** ("como os Comentários").

O que foi testado (JP original e PT, mesmo procedimento):
* Sem progresso, o item "Dicas da Conversa a Dois" / 「ツーショットヒント」 **não aparece** nas Opções (11 itens).
* Forçando flags de progresso na RAM, o item aparece e pode ser posto em Sim — mas **nenhum ícone** aparece em ~7.300
  quadros (AKYO_0020T e BKIR_0103T, com e sem réplica), **nem na JP** → não é problema da tradução.
* Busca do código que lê a opção (breakpoint de memória): o único byte que acompanha a opção fica na memória dinâmica e
  só foi lido por uma cópia genérica; a função real não foi localizada.

Conclusão: o liberar "de verdade" deve depender de progresso real (provavelmente **terminar uma rota**). Caminho
manual sugerido (longo — só se você quiser ver):
1. Abra a PT, jogue uma rota até um final e salve (num slot que não seja o 1).
2. START → Opções → último item: se aparecer **"Dicas da Conversa a Dois"**, ponha **Sim**.
3. Carregar → **slot 1** → na Conversa a Dois, aperte □ num balão e veja se aparece **BOA!!** / **RUIM!** (com som).
4. Para a JP: feche o PPSSPP e copie `build/ppsspp_manual/PT/config/ppsspp/PSP/SAVEDATA/NPJH50568` para o mesmo caminho em
   `build/ppsspp_manual/JP/...`; abra a JP e repita 2–3 (deve aparecer **GOOD!!** / **BAD!**).

As imagens BOA!!/RUIM! estão aprovadas; isto é só para ver o uso no jogo.

## 3. Minijogo e carimbos — inacessíveis no Disco 1

* **Minijogo (bd_*, 「着せ替えブロック崩し」)**: nenhum script das 299 cenas, nenhum menu, Extra ou texto o chama; é o
  minijogo do *Toradora Portable!* (mesmo motor), que veio junto nos arquivos. Sem caminho de acesso.
* **Carimbos amarelos do Kyousuke (s2_t001–007)**: nenhuma cena, o EBOOT, o first.dat e o envpsp os referenciam (só
  existem no pacote de imagens); as 7 frases não aparecem em nenhuma fala do Disco 1; não apareceram em 43.542 quadros
  capturados. Traduzidos e revisados só em imagem.
* O Disco 2 não foi examinado (só com a sua autorização).

## 4. Já conferidos no PPSSPP (não precisam de teste manual)

CUIDADO! (HUD da Fuga), "USOU!!" pequeno e grande, estrela do "Fim da Conversa a Dois", cut-in "Pegou!",
"É um mal-entendido", "Não me chama de desvantagem!", "Não precisa se pressionar tanto", Histórico, Álbum com acentos.
