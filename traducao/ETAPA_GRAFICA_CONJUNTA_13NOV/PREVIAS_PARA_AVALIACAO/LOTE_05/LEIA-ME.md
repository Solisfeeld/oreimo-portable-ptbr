# Lote 5 — `bd_smenu.gim` dos dois discos e abas auto/pular do Disco 2 no PPSSPP

Propostas em cópia isolada. Nada integrado, nenhuma ISO oficial alterada, nenhuma imagem aprovada.

## `bd_smenu.gim` do Disco 2

| Arquivo | O que mostra |
|---|---|
| `F1_bd_smenu_D2_JP_anterior_propostas.png` | JP, candidata F14 (ainda em japonês), proposta A e proposta B, a 4× |
| `F2_bd_smenu_D2_zoom_letras_e_contorno.png` | Letras, contorno branco e brilho rosa a 10× (Kirino, Kuroneko, Ayase, Sena) |
| `F3_bd_smenu_D2_zoom_arabescos_e_asas.png` | Arabescos e asas a 16×, na faixa mais larga e na mais curta |

- **Ponto de partida:** só a arte japonesa do Disco 2. O rascunho antigo em texto simples não foi usado, nem nada do
  Disco 1. Não existia versão portuguesa: o arquivo da candidata F14 é idêntico ao JP.
- **Arabescos e asas:** cada faixa mantém os próprios pixels japoneses fora da área do nome. Onde o nome japonês
  escondia o desenho e o nome português não esconde, entra o mesmo arabesco visto nas outras faixas.
- **Nomes:** Kirino, Kuroneko, Saori, Manami, Ayase, Kanako e Sena, na mesma ordem e com a cor de cada nome japonês.
  A sétima faixa do Disco 2 é 瀬菜 (Sena); no Disco 1 é インデックス (Index). "???" fica idêntico ao JP.
- **Contorno e brilho:** contorno branco de ~2 px e brilho rosa de ~2 px, com cor e transparência medidas no JP.
- **Fonte:** serifada em negrito, de alto contraste, mesmo corpo nos sete nomes. A arte japonesa usa um letreiro
  decorativo sem equivalente latino; esta é a aproximação.
- **Proposta A (corpo 19):** deixa mais arabesco à mostra. "Sena" e "Saori" têm um pouco mais de espaço entre as letras
  (1,7 e 0,4 px) para cobrir a mesma largura dos nomes japoneses de dois kanji.
- **Proposta B (corpo 21):** nomes maiores; "Kuroneko" cobre mais do arabesco e tem as letras 0,6 px mais juntas.
- **Limites:** os nomes latinos têm cerca de 13–15 px de altura, contra 24 px dos kanji, que ocupam a faixa inteira.
  O miolo atrás dos nomes de dois kanji não é visível em nenhuma faixa do JP; ficou transparente.
- **Não testado no PPSSPP:** o recurso é da seleção de personagem do minijogo, que os roteiros não alcançam.
  A codificação P8 sem perda foi conferida.

## `bd_smenu.gim` do Disco 1

| Arquivo | O que mostra |
|---|---|
| `F4_bd_smenu_D1_conferencia.png` | JP, PT atual e a correção separada, com a divisa Ayase/Kanako a 10× |

- O JP do Disco 1 não tem arabescos; o PT segue o mesmo estilo, com as cores idênticas às do JP nas oito faixas.
- **Único defeito:** 4 pixels do "y" de Ayase caem na primeira linha da faixa de Kanako.
- **Correção separada (v1):** só esses 4 pixels ficam transparentes. A ISO de entrega do Disco 1 não foi tocada.

## Abas "modo pular", "modo auto" e "pular e auto" do Disco 2

| Arquivo | O que mostra |
|---|---|
| `G1_abas_D2_PPSSPP_modo_pular.png` | Captura real, antes × depois, cena normal com o modo pular ligado |
| `G2_abas_D2_PPSSPP_conversa_a_dois.png` | Captura real, antes × depois, numa Conversa a Dois |

- **Traço escuro:** sumiu. Era a segunda linha da aba, que estava transparente.
- **Linha branca:** contínua; a repetição uma linha abaixo sumiu.
- **Curva e bordas:** são as do JP do Disco 2, sem alteração.

## Arquivos

- `RECURSOS_CORRIGIDOS/imagens/d2_bd_smenu_v1A.png`, `d2_bd_smenu_v1B.png`, `d1_bd_smenu_v1.png`, `d2_sg_auto_skip_v1.png`.
- Cópias organizadas desta sessão: `RETOMADA_GRAFICA_NOVA_SESSAO/LOTE_05/` (originais, PT anterior, propostas,
  comparações, capturas) e `RETOMADA_GRAFICA_NOVA_SESSAO/ESTADO_RECUPERADO.md`.
- Geradores: `scripts/refazer_smenu_d2.py`, `scripts/recompor_auto_skip_d2.py`.
