# P04 — "Voltar para esta fala?" com はい / いいえ — DIAGNÓSTICO (06/12/2026)

Estado: **CAUSA COMPROVADA por leitura** dos executáveis. Correção proposta (patch de 8 bytes no EBOOT) **não aplicada**: mexe no
executável → precisa de autorização do Mike. Teste no jogo: ver §5.

## 1. Origem
- A pergunta vem do envpsp (D2 token 4194 「バックジャンプしますか？」 → "Voltar para esta fala?"; D1 token 4143), já traduzida.
- As opções **não** vêm do envpsp: nenhum token da seção do Histórico (D2 4175–4283, D1 4124–4232) contém はい/いいえ, e as 11 strings
  「はい＿いいえ」 do envpsp (menus Salvar/Carregar/Opções etc.) estão todas como "Sim＿Não" nas ISOs PT (conferido no envpsp extraído da
  ISO de teste D2 e da ISO entregue do D1).
- As opções são uma **string Shift-JIS fixa no EBOOT**: `82 cd 82 a2 81 51 82 a2 82 a2 82 a6` = 「はい＿いいえ」, ao lado de "Dialog"
  (classe de diálogo do motor). O motor separa no ＿ e desenha "／" entre as opções (não é textura: é a fonte do jogo).

| EBOOT | offset no arquivo | conteúdo |
|---|---|---|
| D2 JP decifrado (`build/eboot/disco2/EBOOT_jp_dec.elf`) | 0x209e80 | はい＿いいえ |
| D2 EN decifrado | 0x209e80 | **Yes＿No** (o patch inglês traduziu) |
| **D2 na ISO de teste** (`Oreimo_D2_teste_ORN149_22NOV_ap.iso`, 3.510.944 bytes = JP + patch de fonte) | 0x209e80 | **はい＿いいえ** |
| D1 JP / D1 EN decifrados | 0x20c530 | はい＿いいえ (o patch inglês do D1 **não** traduziu) |
| **D1 entregue** (`entrega/Oreimo_Disco1_PTBR.iso`, EBOOT EN 3.524.608 bytes) | 0x20c530 | **はい＿いいえ** |

**Alcance:** o problema existe **nos dois discos** (o D1 entregue também mostra はい／いいえ nessa janela, salvo confirmação em jogo).
Os bytes seguintes ao texto: 4 bytes zero e então outra string ("or"); espaço útil = 15 bytes + terminador.

## 2. Por que ficou assim
O `ferramentas/eboot_pt.py` aplica só: 6 constantes de largura, troca sceFontOpen → sceFontOpenUserFile, argumento da fonte e a
tabela código→Unicode (acentos 0xB1…). A string do diálogo nunca foi tratada. No D2 o projeto partiu do EBOOT **JP** (o EN tinha
"Yes＿No", mas o EBOOT JP foi a base do D2), e no D1 o EN de partida já não tinha traduzido.

## 3. Outras telas que usam a mesma string
Pela referência única no EBOOT (uma só ocorrência de 「はい＿いいえ」 em cada EBOOT), é uma string da classe "Dialog" do motor. Confirmado
por leitura apenas que é a única cópia. **Quais telas a usam** (retorno à fala no Histórico; possivelmente outras confirmações que não
venham do envpsp) só pode ser confirmado no jogo — os menus Salvar/Carregar/Opções/Título usam as strings do envpsp (já em PT).

## 4. Correção proposta (NÃO aplicada)
- Texto: **"Sim＿Não"**, mesma capitalização do envpsp ("Sim＿Não" nos 11 tokens equivalentes) e do EN ("Yes＿No"). O motor desenha a
  fonte do jogo (mesma família, peso e cor da pergunta e das opções JP; destaque laranja do próprio diálogo) — não há textura a refazer.
- Bytes: `53 69 6d 81 51 4e XX 6f 00` onde XX = byte remapeado de "ã" na tabela do `eboot_pt.py` (`MAPA['ã']`), seguido de zeros até
  o fim dos 12 bytes originais. 8 bytes de texto ≤ 12 originais; terminador preservado; nada mais muda.
- Risco a testar: se esta rotina usa o mesmo caminho de conversão SJIS → tabela que os títulos do Álbum (onde os acentos remapeados
  já funcionam). Teste seguro sem tocar na ISO: escrever os bytes na RAM emulada (API de depuração, `ppsspp_api.write`) e capturar a
  janela — resultado é **simulação em RAM**, não integração. Integração real: `eboot_pt.py` com a troca da string (D2 e, com
  autorização separada, D1), ISO de teste, PPSSPP nos dois estados (Sim e Não selecionados).
