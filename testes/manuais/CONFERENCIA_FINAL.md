# Conferência manual final do Disco 1

Tempo estimado: 40 a 60 minutos. Marque cada item; anote o que achar com a cena e a frase ou o que aparece na tela.
Não muda seus saves nem sua configuração do PPSSPP: tudo roda em `build/ppsspp_manual/PT/`.

## Abrir

```bash
cd ~/Documentos/Oreimo
ferramentas/ppsspp/abrir_manual.sh entrega/Oreimo_Disco1_PTBR.iso PT
```

Se precisar comparar com o original, feche o PPSSPP e abra:

```bash
ferramentas/ppsspp/abrir_manual.sh "Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso" JP
```

* Teclas padrão do PPSSPP: X = ○, Z = ×, A = □, S = △, Q = L, Espaço = START. Para conferir ou mudar: Configurações → Controles.
* Para voltar ao início: feche o PPSSPP e apague a pasta `build/ppsspp_manual/PT`.
* Não abra durante um teste automático: o lançador avisa e não abre.

## 1. Tela de título e menus (5 min)

- [ ] O título abre; com save, aparece a tela de "push start button" traduzida.
- [ ] Menu: Continuar, Novo jogo, Instalar, Extras, Opções, Conexão de dados, com o destaque mudando ao mover o cursor.
- [ ] Opções: textos, acentos e rodapé; volumes de voz, música e efeitos mudam o som.
- [ ] Extras: fundo com `_Extras` ao lado do nome do jogo, em japonês.

## 1b. Últimas correções: Extras (5 min)

Título → Extras. Mova o cursor por **ÁLBUM, MÚSICAS, CENAS, FLUXOGRAMA e LISTA O.R.E.**

- [ ] Cada rótulo fica centralizado no bloco amarelo da sua opção.
- [ ] O texto não pula de lugar ao mover o cursor.
- [ ] Com CENAS e com LISTA O.R.E. selecionados, a borda do bloco não toca em FLUXOGRAMA.
- [ ] Com FLUXOGRAMA selecionado, a palavra fica inteira dentro do bloco.
- [ ] Os cinco têm o mesmo tamanho; ÁLBUM e MÚSICAS mostram o acento inteiro.
- [ ] Entre em cada opção e volte: abre, navega e retorna.
- [ ] Álbum: em todas as miniaturas, `NOVO` fica centralizado no círculo vermelho, com margem. Mova o cursor até a etiqueta encostar na borda da tela.
- [ ] Álbum (títulos com acento) e Fluxograma (painel "Informações").

## 2. Novo jogo: diálogos, vozes, música e transições (10 min)

- [ ] Vídeo de abertura com som; START pula.
- [ ] O aviso de ficção, quando aparecer, está em português e centralizado.
- [ ] Prólogo (AKYO_0000A): nomes, acentos, 3 linhas por caixa, nada encostando nas estrelas.
- [ ] A voz acompanha cada fala e a música segue durante as trocas de cena.
- [ ] Na fala do pai dividida em 2 caixas (limitação conhecida): avançar antes de a voz acabar corta a voz; esperar deixa tocar inteira.
- [ ] AKYO_0010A começa com o vídeo legendado: legenda em português e áudio em sincronia.

## 2b. Últimas correções: quebras de linha (3 min)

- [ ] Carregar → slot 1: `Preciso dar um jeito de acalmar a minha irmã furiosa—` em uma linha só, sem tocar nas estrelas da caixa.
- [ ] △ Histórico: a mesma fala em uma linha, inteira.
- [ ] Ao longo do jogo: nenhuma fala com uma palavrinha sobrando na última linha, como `de si!`.

## 3. Conversa a Dois e balões brancos (10 min)

Carregar → slot 1 (fim de AKYO_0010A). A próxima cena é a Conversa a Dois AKYO_0020T.

- [ ] Cut-in "Início da Conversa a Dois": o texto parte do miolo da estrela, com letras mais finas, sem corte na entrada nem na saída.
- [ ] Falas avançam sozinhas, com voz.
- [ ] Em "Que tanto vocês tão cochichando aí?! Seu pervertido! Morre!", aperte □ com o balão na tela: "É um mal-entendido", em 1 linha.
- [ ] Balões seguintes: letra dentro do balão sem verde; parte fora do balão com branco e verde; □ livre.
- [ ] Teste uma réplica dada e uma janela deixada passar: a cena segue nos dois casos.
- [ ] Cut-in "Fim da Conversa a Dois" no final, com o mesmo padrão.

## 4. Interface durante o jogo (5 min)

Em qualquer fala:

- [ ] △ Histórico: nenhuma palavra cortada; role para cima e para baixo; ○ repete a voz; × volta.
- [ ] L Lista O.R.E.: palavras-chave, dicas, número de página.
- [ ] START menu de sistema: título da cena, cenário e música; Salvar, Carregar, Salvar rápido, Carregar rápido.
- [ ] Salve num slot livre (não o 1), volte ao título, carregue: a mesma fala volta.
- [ ] Se aparecer algum aviso de autossalvamento (`Autossalvar`), confira se está em português e sem corte. Não consegui fazê-lo aparecer nos testes automáticos.

## 5. Escolhas, palavras-chave e Fuga (15 min)

Continue do slot 1 até AKYO_0030A e depois até AKYO_0039A.

- [ ] AKYO_0030A: escolhas legíveis e cut-in "Pegou!" ao obter a palavra-chave.
- [ ] AKYO_0039A: cut-in "Fuga de emergência!?", ícone CUIDADO!, "USAR?" e, depois de □, "USOU!!".
- [ ] Escolher uma opção leva à cena esperada, sem travar nem pular fala.

## 6. Só por imagem (não há como ver jogando)

- [ ] Balões amarelos: não aparecem em nenhuma cena. Veja `testes/visuais/comparacao_rodada_final/baloes_amarelos_JP_antes_depois.png`.
- [ ] Minijogo (missões, botões, nomes): veja `testes/visuais/comparacao_rodada_final/ajustes_finais/`.
- [ ] Autossalvar/Pular/Auto: veja `testes/visuais/comparacao_rodada_final/contorno_avisos/`.
- [ ] BOA♥ e RUIM!: dependem de uma opção que só aparece com progresso. Veja a mesma pasta; o caminho longo, opcional, está em `testes/manuais/LEIA-ME.md`, seção 2.

## O que já foi conferido sem você

Integridade da ISO, scripts, quebras, reconstrução, texturas, áudio em bytes e testes automáticos no PPSSPP estão em
`testes/relatorios/encerramento_disco1/LEIA-ME.md`. Nada disso substitui ouvir as vozes e ver o jogo: esses itens dependem desta conferência.
