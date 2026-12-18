# Conferência do Mike — complemento N3 (07/12/2026, noite 3)

O pacote `CONFERENCIA_MIKE_07DEZ_v2.zip` (md5 7652a6a3…) continua como **referência fixa** e não foi alterado. Esta pasta reúne só as
evidências novas, numeradas pelos itens do `CONFERENCIA_MIKE_07DEZ/INDICE.md`.

Os itens antigos continuam valendo: ORN120, ORN126, bd_thelp01, 14 degraus, ORN149, ESCOLHER/USAR?, indicadores de modo, Extras,
Dicas, P08, títulos do Álbum etc. Nenhuma candidata foi aprovada por estar preparada.

| item | o que há de novo | decisão sua | pasta |
|---|---|---|---|
| 1 | **Transparências D1 no jogo.** Pegou! (ORN01), Início da Conversa a Dois (PCUT03) e balão de réplica (TKA0020A); JP × entrega × EXP; sw1x e OpenGL 2×. A EXP tira a franja escura da entrega (Pegou!: 1,81 % → 0,51 %, JP 0,27 %; PCUT03: 0 px mais escuros) e não cria halo claro novo. Geometria e posição preservadas | aprovar as correções E5 do D1 (o build do D1 depende de você) | `01_transparencias_D1_cutins/` |
| 12 | **Ramo C do tipo 104:** o que ele consulta (Tsuzuku D1 NPJH50568, provado; quase certamente o Portable 2011 ULJS00358), o que é "completo" e por que está bloqueado (sem save real nos ambientes autorizados; nada fabricado). Ver §8 | se quiser o teste, indicar um save legítimo | `12_ramo_C_tipo104/` |
| 17 | **AG19b:** 3 de 4 linhas vistas no jogo sem contato. `_GSEN_0024A`@329 termina em x≈412 (inspeção com a pasta inteira + uso do O.R.E. 55); o "Bad execution access" era da inspeção que trocava só o OBJ. `_GSEN_0003A`@72 continua inconclusiva (ramo de Record com O.R.E. de outra cena). Falas não alteradas | nenhuma (as falas cabem) | `17_AG19b/` |
| 18 | **Verificador 14/17** explicado falha por falha; **E11:** saltos e opções = JP em todas as cenas das duas EXPs, finais alcançáveis (30/30 e 17/17); Cenários extras (`_JDAI`) bloqueados por save; matriz de cobertura v3; lista da próxima construção do D2 | — (informativo) | `18_verificador_E11_proxima_construcao/` |
| 19 | **AG20:** no D1 o minijogo não está no Extras, igual ao JP; coerência D1×D2 conferida; ISO de teste preservada | aprovar ou não a candidata (§4) | `19_AG20_D1/` |
| **20 (novo)** | **AG21 (ALTA): na ISO ENTREGUE do D1, a 2ª opção da janela de Record do BKIR_0107A salta para outra cena.** Está correto na EXP. Não foi visto no jogo | se e quando o D1 será reconstruído | `20_AG21_Record_BKIR_0107A/` |
| **21 (novo)** | **AG22: texto ampliado ｛N：｝ que passa do pé da caixa (D2).** `_GSEN_0025A` bloco 20 com a 3ª linha **cortada no jogo**; `_GSEN_0027E` "FIM!!" rente ao pé. Mais 5 por medida (o JP chega a 330 em 3 linhas; o PT tem 7 caixas acima). Nada alterado | escolher a forma de correção (LEIA-ME §4) | `21_AG22_texto_ampliado/` |

## Acréscimo N4 (07/12/2026, noite 4) — mesma pasta, mesmos itens; o ZIP v2 continua intocado (md5 7652a6a3…)

| item | o que há de novo | decisão sua | arquivos |
|---|---|---|---|
| 1 | **Janela de Record do D1 no jogo** (`AKYO_0030A` bloco 118; JP × entrega × EXP; sw1x e OpenGL 2×): selecionar ("USAR?"; no JP "SET?") e usar ("USOU!!"; no JP "SET!!") funcionam nas três. O ícone do Record é idêntico. A diferença de letreiro entre entrega e EXP é o `os_icon` **v6** que você escolheu em 17/11, e não o E5. Não há franja nem halo (pixels escuros no rótulo: entrega 35/215 × EXP 35/213) | (a mesma do item 1: aprovar o E5 do D1) | `01_…/FOLHA_janela_USAR_…`, `FOLHA_janela_USOU_…`, `FOLHA_janela118_sw1x.png`, `ZOOM_icones_sw1x_x4.png`, `ESCUROS_rotulo_os_icon.tsv`, `LEIA-ME_D1_CUTINS.md` §5 |
| 12 | **Ramo C esclarecido no código** (depuração só de leitura, nada escrito): a 1ª consulta é o `SYSTEM.DAT` do **Portable de 2011 (ULJS00358)**; a 2ª, o do **D1 do Tsuzuku (NPJH50568)**. O valor 2 ("completo") vem do elemento 166 ∈ {1,2} (2011) ou do byte 8 ≠ 0 (D1), e basta **um** dos dois. Pelos textos do jogo, "completo" = **CGs de evento completas**, a mesma condição do Bônus de conexão de dados que libera os Cenários extras (`_JDAI`). O bloqueio continua | indicar um save legítimo completo (2011 ou D1), se quiser o teste | `12_…/DIAGNOSTICO_P07_completo.md` §9 |
| 17 | **AG19b fechado 4/4:** `_GSEN_0003A`@72 vista no jogo (série `_GSEN_0000A` → `_GSEN_0003A`, O.R.E. 47 obtido no caminho e usado na janela 62): termina em x≈415, antes da decoração (x≈429). Nenhuma fala alterada. As evidências do **AG19 aplicado** (3 quebras) estão no ZIP v2, item 17 (`N2_FOLHA_AG19_3_UNIDADES_OFICIAIS_jogo_sw1x.png`, `N2_DIFF_ANTES_DEPOIS.txt`) | nenhuma | `17_AG19b/AG19b_GSEN0003A_72_EXP_sw1x_x2.png`, `FOLHA_GSEN0003A_record47_…`, `LEIA-ME_AG19.md` §11 |
| 18 | **E11 em jogo:** escolha de rota no D2 em **execução normal** (janela 915 → Record "Convidar Kirino" → vídeo de abertura → `_BKIR_0000A`); encadeamento `_GSEN_0000A`→`0001T` (Conversa a Dois)→`0002A`→`0003A`; **Instalar do D2** em PT de ponta a ponta (dados instalados = arquivos da EXP; jogo carrega com ON). **Vídeo e HCA do D2: 10/10 iguais ao JP** (lacuna estática fechada). Matriz v3 com a coluna N4 | — (informativo) | `18_…/jogo_N4/`, `E11_AUDIO_VIDEO_D2_EXP.txt`, `E11_LEIA-ME.md`, `COBERTURA_JOGO_D1_D2_v3_07dez.tsv` |
| 20 | **AG21:** a janela tem duas entradas para o mesmo O.R.E. 28 (campo +18 = 0 e 4). A da entrega errada é a 2ª, e a condição que a ativa não foi identificada. Continua confirmado no OBJ e não visto no jogo | a mesma | `20_…/AG21.md` (acréscimo) |

**Observação de texto (nada alterado):** na tela Instalar, a mensagem 4623 「切り替えが完了しました。」 (o D1 tem a mesma, token 4572) aparece
como "Troca concluída." Quer dizer que a opção foi trocada, mas "Alteração concluída." talvez soe mais natural. Fica para a sua
conferência textual.
