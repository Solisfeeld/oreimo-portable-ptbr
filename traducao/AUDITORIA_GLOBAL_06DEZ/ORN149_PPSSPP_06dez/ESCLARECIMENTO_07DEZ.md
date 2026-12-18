# ORN149 — o que já foi testado e o que falta (esclarecimento, 07/12/2026)

Pergunta do Mike (07/12): um relatório dizia que a A27m4 foi vista no PPSSPP em software 1× e OpenGL 2×, e outro dizia "teste do ORN149
não feito". As duas frases tratam de coisas diferentes. A segunda foi escrita de forma imprecisa e está corrigida nos documentos.

## Já comprovado (não repetir)

| o quê | condição | resultado | evidência |
|---|---|---|---|
| cut-in "Pegou!" (`_GSEN_0011A`, bloco 143) | PPSSPP isolado, software 1×, captura exata | = A27m4 (diferença máx. 1, mistura com o fundo), posição (176,52) 1:1 | `RELATORIO_ORN149_PPSSPP.md`, `FOLHA_ORN149_cutin_jogo_x_A27m4.png` |
| pequeno 64×48 (janela de Record do bloco 172: normal, selecionado/USAR?, USOU!!) | software 1× | o motor o desenha em escala ≈0,79×; a comparação é por simulação de escala (rotulada); nenhuma anomalia | `FOLHA_ORN149_pequeno_jogo_x_A27m4.png` |
| ícone 128 (Lista O.R.E. › No. 50 › Dicas) | software 1× | = A27m4 (diferença máx. 3), posição (296,40) 1:1 | `FOLHA_ORN149_icone128_jogo_x_A27m4.png` |
| cut-in e pequeno | OpenGL 2× (a config do Mike), gravação de vídeo (s13) | cut-in limpo; pequeno correto nos 3 estados | `opengl2x_video/` (sem comparação de pixel: filtragem e compressão mudam os valores) |

Percurso real, sem cheats; checkpoints `build/checkpoints/D2_22NOV_ap_slot01…04`.

## O que falta

* **Nenhum teste técnico novo**, nenhuma outra variante (B do cut-in é só experimental e não está no manifesto) e nenhuma condição
  adicional.
* **Só a sua avaliação visual**: o aspecto no jogo, inclusive o ícone 128 em OpenGL 2×, que nos vídeos de s13 não aparece em tela
  própria. Mais a animação e o áudio do cut-in, que pela regra do projeto são conferência manual sua.
* O registro formal na coluna `ppsspp` das linhas 482/550/551 (manifesto 22NOV_aq) depende do seu resultado.

Atalho: carregar o checkpoint slot 03 (antes do cut-in) no PPSSPP. Esse checkpoint fica no cartão isolado; usá-lo na sua instalação
exige copiá-lo com a sua autorização. Ou seguir o roteiro do `PROCEDIMENTO_PPSSPP_ORN149.md` §2.
