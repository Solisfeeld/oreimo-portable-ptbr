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

## 6. Etapa E3 (06/12, noite) — inventário do EBOOT, cópia experimental e datas

**Inventário das strings japonesas nos EBOOTs** (`E3_eboot/STRINGS_JP_EBOOT_D1_D2.tsv`, script `scripts/e3_inventario_strings_eboot.py`).
O inventário cobre JP, EN e o EBOOT das ISOs PT. Filtro: strings com pelo menos 2 kana de largura inteira e sem katakana de meia largura,
o que descarta código de máquina lido como texto. Sobram 8 por disco, as mesmas nos dois:

| string | uso (referência no código; D2) | classificação |
|---|---|---|
| はい＿いいえ | 0x4cd48 (classe Dialog) | **exibida** (P04) → cópia experimental abaixo |
| を入手しました ("obteve…") | 0x1cb2c (função isolada, sem outras strings por perto) | **a investigar no jogo**: marca na RAM nas próximas sessões |
| ありえんｗ | 0x29634/0x2965c (perto de `ScriptCharactor.cpp`) | **a investigar no jogo**: marca na RAM |
| %sの読み込みに失敗 / NPDRMモジュールの読み込みに失敗 / 読み込み可能になるまで待機します。 | carregamento de módulo e disco | erro ou depuração do motor (não exibida em jogo normal; não visto) |
| テクスチャーの番号が… / 想定サイズを超える補間回数です %d | erros internos | depuração |

O patch inglês do D1 também não traduziu nenhuma das 8. A EN do D2 traduziu só a はい＿いいえ ("Yes＿No").

**Cópias experimentais do EBOOT** (`build/e3_eboot/`; `E3_eboot/EBOOT_SIMNAO_EXPERIMENTAL.json`). Os EBOOTs vigentes e as ISOs não
mudaram.

| disco | base | offset | o que muda | md5 antes → depois |
|---|---|---|---|---|
| D2 | EBOOT da ISO de teste 22NOV_ap (JP + fonte) | 0x209e80 | 12 bytes: 「はい＿いいえ」 → "Sim＿Não" + zeros (8 bytes + terminador; o campo tem 12 + 4 zeros antes da próxima string) | 41f4c04d… → 3114aa59… |
| D1 | EBOOT do D1 entregue (EN + fonte) | 0x20c530 | idem | 15b9e026… → de547109… |

* **Codificação:** "Sim" ASCII, ＿ = 81 51 (o separador do motor), "N" ASCII, ã = 0xB4 (tabela do `eboot_pt.MAPA`, a mesma do Álbum) e
  "o" ASCII.
* **Sem efeitos colaterais:** a string é única no arquivo (1 ocorrência) e só uma instrução a referencia. O tamanho do arquivo e o
  cabeçalho ELF não mudam, e nenhum ponteiro muda.
* **No jogo:** os bytes são os mesmos da simulação em RAM já feita. As capturas `evidencias_jogo/P04_SIMULACAO_RAM_Sim_Nao_estado_{Sim,Nao}.png`
  mostram "Sim／Não" com o "ã" correto e o destaque laranja nos dois estados.
* **Falta conferir com a cópia experimental de fato:** exige uma ISO com esse EBOOT (D-ISO). A troca definitiva deve entrar no
  `eboot_pt.py`, com autorização.

**Datas dos saves (AG08).**
* **Onde não está:** não há string de formato de data nos EBOOTs (nenhum `%02d…/…%02d`), no envpsp, no first.dat nem no RES.DAT.
* **Como é montada:** a data "AA/MM/DD" é montada por código, número a número, com a fonte do jogo.
* **Opções:**
  * **DD/MM/AA:** mesma largura (8 caracteres); exige patch de código MIPS que reordene os três números.
  * **DD/MM/AAAA:** mais 2 caracteres, que pela captura (`AG08_formato_data/VIDEO_PT_Carregar_datas_26-12-06.png`) encostariam na hora.
    Também exige patch de código.
* **Próximo passo técnico (só leitura):** localizar a rotina com o depurador do PPSSPP (busca do texto da data na RAM com a tela
  Carregar aberta, depois breakpoint de escrita) e medir se dá para reordenar os argumentos sem tocar em mais nada.
* **Recomendação provisória:** DD/MM/AA, se a rotina permitir uma troca local e segura. Depende de autorização para mexer no executável.
