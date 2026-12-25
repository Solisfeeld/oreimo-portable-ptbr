# G-12: menu de pausa do minijogo (`bd_pmenu.gim`, D1 e D2), aprovado pelo Mike em 25/12/2026

| Disco | Arquivo | PNG md5 | GIM (formato 5, 72.912 bytes) md5 |
|---|---|---|---|
| D1 | `D1_bd_pmenu_APROVADO_G12.png` | `6de9f66fcd252dd310893490ca2221cc` | `7c4156876791b8c2228daa10609064ef` |
| D2 | `D2_bd_pmenu_APROVADO_G12.png` | `ccdcfc70d6326a29e1348e149e5f8ed2` | `b358038935c8c5912bdd892c488e9ac8` |

- **Fundo:** uma única mancha mestre de 88 px, reconstruída do original JP e idêntica nos 5 botões
  (Continuar, Personagens, Título, Próximo, Repetir). No D2 selecionado, mancha preta com a sombra cinza do JP.
- **Letras:** as do próprio JP, sem fonte aproximada (a Anton não é mais usada aqui).
  - De `bd_pmenu`: C T R a e i l n o r s t u. De `bd_tmenu`: `p` ("Help") e o trecho "xi" ("Exit").
  - De texturas maiores com a mesma fonte, reduzidas pela medida da letra vizinha: `g` ("Backlog", `bg_bg`) e `m` ("Album", `al_bg`).
  - Construídas: `P` (do `R`, sem a perna) e os acentos de `í` e `ó`.
- **Dois desenhos de letra, como no JP:** um para o D1 (dois estados) e o D2 normal, outro para o D2 selecionado.
- **"Personagens"** passa da mancha (97 px no D1 e no D2 normal, 95 px no D2 selecionado). No estado normal, as pontas são
  cortadas pela mancha, como em "Chara select" no JP. Aceito pelo Mike.
- **Validação:** PNG → GIM → PNG idêntico pixel a pixel, 256 cores, texels transparentes em branco (regra E5).
- **Falta:** ver no PPSSPP, na ISO de teste consolidada (pausa e tela de vitória com "Próximo").
- **Reserva:** 2 linhas no `DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv` (linhas 349 e 353 do 22NOV_ap). Substituem a v3 de 16/11 e as
  versões E5 do `bd_pmenu` incluídas no G-1.
