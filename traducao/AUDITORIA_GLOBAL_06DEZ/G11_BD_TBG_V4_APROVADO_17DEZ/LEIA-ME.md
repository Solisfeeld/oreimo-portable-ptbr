# G-11 — `bd_tbg` V4 dos dois discos — APROVADO DEFINITIVAMENTE (17/12/2026) — SOMENTE LEITURA

Aprovação: `AG/PROMPT_MIKE_17DEZ_G11_APROVACAO_V4_G13_ALTERNATIVAS.md` (texto integral). Conferência tipográfica e folhas:
`AG/G11_BD_TBG_TIPOGRAFIA_17DEZ/`. **G-11 ENCERRADO DEFINITIVAMENTE.** As V4 substituem as V3 (D2 de 01/12 e D1 de 17/12), que ficam
preservadas como histórico. Não haverá V5, e a mudança tipográfica não se estende a nenhum outro recurso. Nenhuma ISO foi construída.

## Recursos aprovados (preservar exatamente)

| | D1 (verde) | D2 (rosa) |
|---|---|---|
| Arquivo | `D1_bd_tbg_V4_APROVADO_G11.png` | `D2_bd_tbg_V4_APROVADO_G11.png` |
| md5 | `e47f4b131836c1a4867cf913cd2793be` | `999efb952cb8d3b8246ab4dc835bd753` |
| sha256 | `93c0ce090d2d41d8c2ab378500a12ef3acc5ff0a565bc2e446fb281a17fe5744` | `90d77bd0818ab2b649790fbfeff2666e8f9fec175e48e24cfee67c0408a9989e` |
| Destino | D1 `RES.DAT` › `image_block/title/bd_tbg.gim` | D2 `RES.DAT` › `image_block/title/bd_tbg.gim` |
| GIM pela A3 (simulação em memória, 17/12; formato 5 = P8) | sha256 `31d515782c8d8dbadeebeaf5060902a93bd53914329a81d7879ea849424f60d1` | sha256 `506bfb140ebf1fa40697be0dfe74b539022b15dc55b6b18d755d71bf96e76beb` |
| Ciclo PNG→GIM→PNG | 0 px, sem quantização | 0 px, sem quantização |
| Cores | 197 (todas da paleta do JP do D1) | 245 |
| Base JP (GIM md5) | 89fd766045b575d6f67a73b6e17e64e6 | 397963038641769e8a883bff911ffa55 |
| Substitui | V3 do D1 (cb770a9c, `G11_BD_TBG_V3_D1_APROVADO_17DEZ/`) | V3 do D2 (2c4c4d14, 22NOV_ap l.352) |

O que foi aprovado e tem de ser preservado:
- o "a" de um andar (Jost `ss01`);
- o espaçamento medido no JP (avanço × 1,0151 − 0,189 px; "q" em x 229,27);
- as cores de cada disco e o antisserrilhado;
- o ■, o logotipo e o fundo, iguais ao JP pixel a pixel (0 px fora da faixa linhas 94–106 / colunas 216–353);
- o texto "quebra-blocos troca-roupa".

## Procedimento de integração ao build definitivo (22NOV_aq)

1. **D2:** na linha 352 do manifesto, trocar a candidata V3 (`IF/candidatas/d2/bd_tbg_subtitulo_v3_01dez.png`) pelo caminho completo do
   `D2_bd_tbg_V4_APROVADO_G11.png`, com o md5 e o sha256 acima.
2. **D1:** acrescentar uma linha nova (o 22NOV_ap não tem `bd_tbg` do D1; hoje a entrega usa a saída do construtor
   `ferramentas/imagens_texto.py`): disco `1`, `image_block/title/bd_tbg.gim`, caminho completo do `D1_bd_tbg_V4_APROVADO_G11.png`, md5 e sha256.
3. Na coluna de aprovação visual, usar o texto de aprovação, sem as palavras que a A3 lê como pendentes
   (CANDIDATA|aguarda|conferir|pendente|derivado).
4. A A3 tem de registrar "PRONTO" nas duas chaves: 0 px no ciclo, sem aviso de quantização e com o sha256 do GIM igual ao da tabela.
5. Depois de cada build: extrair `image_block/title/bd_tbg.gim` da ISO (`reproducao/g11_bd_tbg_extrair_17dez.py`), decodificar e comparar
   pixel a pixel com o PNG aprovado (0 px).
6. **PPSSPP:**
   - D2: título do quebra-blocos na ISO de teste consolidada (Extras → minijogo).
   - D1: sem PPSSPP. O minijogo não existe no D1, e o desbloqueio artificial é proibido.
7. O D1 só muda num build novo do D1, autorizado pelo Mike. A entrega atual (1ea0b2ba) não muda.

## Conteúdo

- `evidencias/`: folhas JP × V3 × V4 (1×, 8×, 20× por disco), medidas e ajustes (JSON).
- `reproducao/`: geração (`g11_bd_tbg_v4_17dez.py`, que reaproveita `g11_bd_tbg_v3_d1_17dez.py` e `bd_tbg_subtitulo_01dez.py`), análise
  tipográfica e extração.
- `SHA256SUMS.txt`.
