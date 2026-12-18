# Guias externos — cópia local (09/12/2026)

`game-kouryaku/`: 21 páginas de https://game-kouryaku.info/oreimo_tuduku/ (guia do Tsuzuku 2012, D1 = "旧作", D2 = "新作"), baixadas
com curl em 09/12 e convertidas de CP932 para UTF-8 (`*.html`) + texto puro (`*.txt`, 2.364 linhas). Conteúdo de terceiros, só para
consulta interna; não publicar. Páginas: índice, `disc{1,2}_kyoutuu` (rota comum), uma por heroína (D1: kirino, kuroneko, saori,
manami, ayase, sonota = outras/if; D2: + kanako, sena), `_album`, `_scene` (lista de cenas), `_ore` (lista O.R.E.).
Ainda não consultados: https://w.atwiki.jp/psp_oreimop2/ (páginas 38 e 17) e https://latilen.wordpress.com/2014/05/16/oreimo/.

## Achados iniciais (só leitura rápida; conferir com o grafo antes de usar)
- `disc1_album.txt` l.19–20: completar **todas as CGs do D1** muda os comentários das imagens e **habilita a "データ連動" na tela de título
  do D2**. `disc2_album.txt` l.20–21: com o Álbum do D1 completo + "データ連動", o D2 ganha os comentários alternativos e
  **「おまけシナリオ」 no menu Extras** (= `_JDAI`). Confirma `AG/P07_falas_tipo104/DIAGNOSTICO_P07.md` §9 e `ROTAS_08DEZ/LEIA-ME.md` §4.
- Álbum do D1 no guia: 87 entradas (mapa interno: 86 entradas com cena + 1 prêmio sem cena → conferir a correspondência).
- `disc1_scene.txt` l.19–20: seguir as páginas de rota "de cima para baixo" completa cenas, Álbum, O.R.E. e Fluxograma.
- Finais marcados nas páginas: D1 — BEST por heroína (kirino, kuroneko, saori, manami, ayase), Ayase NORMAL/BAD/HAPPY, "if・極悪桐乃編"
  com vários BAD (`disc1_sonota.txt` l.149–161); D2 — BEST por heroína (kirino, kuroneko, saori, manami, ayase, kanako, sena).
  Conciliação com os blocos 705 (D1 34, D2 23) e com os "47" do Mike: **a fazer** (tabela `ROTAS_08DEZ/FINAIS_GUIAS_x_GRAFO.tsv`).
