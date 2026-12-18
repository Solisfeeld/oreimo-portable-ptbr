# Verificador do D1: explicação individual das falhas do "14/17" (07/12/2026)

Pedido do Mike (continuidade pós-ISO EXP do D1, item 5). O verificador histórico, as expectativas e o manifesto de referência
(`traducao/disco1/sistema/manifesto_aprovado.tsv`) **não foram alterados**. Nenhuma expectativa foi mudada para chegar a 17/17.

## 1. Execuções

O verificador histórico é `testes/verificar_recursos_finais.py` e não foi alterado.

| ISO | invocação | resultado | log |
|---|---|---|---|
| entrega `entrega/Oreimo_Disco1_PTBR.iso` (53eab298…) | sem `--base-jp` | 14/17: G1, C1, M1 | `ISO_EXP_D1_07DEZ/testes/vrf_entrega_d1.log` |
| ISO EXP `build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso` (1ea0b2ba…) | sem `--base-jp` | 14/17: G1, G3, M1 | `ISO_EXP_D1_07DEZ/testes/vrf_iso_exp_d1.log` |
| entrega | `--base-jp` | **16/17: só C1** | `vrf_entrega_base_jp.log` |
| ISO EXP | `--base-jp` | **15/17: G3, M1** | `vrf_exp_base_jp.log` |

O `--base-jp` é a invocação correta para as duas ISOs. Ela já existe no verificador, e não é expectativa nova. As duas ISOs foram
construídas sobre a ISO japonesa (`construir.py --base-jp`): a árvore de referência é a do JP, e a voicepack e o EBOOT mudam de propósito.

O M1 histórico só mostra as 3 primeiras diferenças. A lista completa sai do script complementar
`AG/scripts/m1_lista_completa_07dez.py`. Ele só lê, não muda nada e usa a mesma lógica e as mesmas isenções do M1:
- `M1_LISTA_COMPLETA_entrega.tsv` e `M1_LISTA_COMPLETA_exp.tsv`;
- `M1_EXP_CLASSIFICADO.tsv`: cada diferença cruzada com `ISO_EXP_D1_07DEZ/VALIDACAO_ISO_EXP_D1.tsv`.

## 2. Falha por falha

### G1 "mesma árvore de arquivos internos da ISO base" (entrega e EXP, só sem `--base-jp`)
- **Esperado:** a árvore interna do RES.DAT igual à da ISO base. Sem `--base-jp`, a base é a EN.
- **Entrega:** ERR sem `--base-jp`; **OK com `--base-jp`** (5.987 arquivos).
- **EXP:** igual à entrega (ERR sem; OK com).
- **Referência histórica:** a entrega foi construída com `--base-jp`. O `--base-jp` do verificador existe para isso.
- **Causa comprovada:** invocação desatualizada (base EN × base JP). Não é defeito.

### G3 "mesmas dimensões e formato do JP" (só EXP)
- **Esperado:** toda textura com as dimensões e o formato do JP, salvo o `FORMATO_DOCUMENTADO` (sg_hint_*).
- **Entrega:** OK.
- **EXP:** ERR, `/image_block/game_sharing/bd_zano.gim`: JP 16×120 × PT 32×120.
- **Referência histórica:** bd_zano é o contador de vidas do minijogo (HUD), versão "vidas v14", ESCOLHIDA no encerramento de 17/11.
  - O PT precisa de 32 px de largura. O `construir.py --hud` faz o patch de 2 bytes no envpsp.dat para o jogo ler a largura nova.
  - É a mesma exceção documentada no D2 (`ISO_EXP_D2_07DEZ/LEIA-ME.md`).
  - A entrega não tem o HUD V13/v14 porque foi construída antes dessa aprovação.
- **Causa comprovada:** correção aprovada que muda a dimensão de propósito. Não é defeito. O verificador não conhece essa exceção, e ela
  **não** foi acrescentada para não mexer nas expectativas.
- **Separação pedida:** HUD/bd_zano.

### C1 "cenas: blocos, ids de voz e saltos iguais aos do JP" (só entrega) — **defeito real = AG21**
- **Esperado:** em cada cena, os saltos (incluindo os destinos das opções da janela de Record 1301) apontam para o bloco
  correspondente ao do JP.
- **Entrega:** ERR, `BKIR_0107A: bloco 217 1301: destino da opção @+26 aponta para outro bloco (465 → 465)`.
- **EXP:** OK.
- **Prova (lida dos OBJ das três ISOs em 07/12):**

| | opção 1 | opção 2 |
|---|---|---|
| JP | 465 = tipo 601 (segue a cena; depois, 466 = fala 「それが今の……新しい自分とやらの本音なのか？」) | 465 = o mesmo 601 |
| entrega | 466 = 601 (certo: o PT tem 1 bloco a mais antes) | **465 = tipo 703 (salto para outra cena, índice 94 da scriptname = BKIR_0109E)**, que no JP é o bloco 464 |
| EXP | 466 = 601 | 466 = 601 (certo) |

- **Referência histórica:** `traducao/CORRECOES_MECANISMOS_17NOV/RELATORIO.md`, linha M7.
  - Esse relatório diz: "o bloco 1301 só tinha a 1ª opção remapeada" e "Records com destino/contagem errados quando havia caixas de
    continuação (BKIR_0107A, CKUR_0178A, EMAN_0015A, EMAN_0041A no D1)".
  - Na tabela de testes do mesmo relatório, o C1 da candidata D1 antes da correção aparece como "erro falso".
  - A leitura acima mostra que o erro é real **na entrega**: a opção 2 leva a um salto de cena, e não à continuação. O "falso" só
    se aplica se a expressão quis dizer "falha que o construtor corrigido elimina".
  - Nas outras 3 cenas da M7, a correção mexe na contagem e nos destinos sem gerar falha no C1 da entrega. Elas estão em
    OBJ_M7_CONHECIDO na validação da EXP.
- **Causa comprovada:** mecanismo M7 do construtor antigo, usado na entrega.
- **Classificação:** **defeito real da entrega** (AG21 em `AG/OCORRENCIAS_06DEZ.tsv`; severidade ALTA pela prova estática).
  - Efeito no jogo: escolher a 2ª opção na janela de Record dessa cena pularia o resto da cena.
  - **Não confirmado no jogo:** exige chegar a esse ponto da rota Kirino com o Record correspondente. Não foi feito, e não se fabricou
    save para isso.
  - A entrega fica intocada (regra 4); a correção já está na ISO EXP.
- **Separação pedida:** Record do BKIR_0107A.

### M1 "recursos aprovados idênticos ao manifesto" (entrega sem `--base-jp`; EXP nas duas)
- **Esperado:** os arquivos que mudam em relação ao EN, e também EBOOT, envpsp e OIP_GEB*, com o sha256 gravado em
  `manifesto_aprovado.tsv`.
  - Esse manifesto é o retrato da entrega, e não o manifesto gráfico 22NOV_ap.
  - Com `--base-jp`, ficam isentos: voicepacks, EBOOT, TKD0080E e AKYO_0010A (ajuste posterior registrado no próprio verificador).
- **Entrega:** 99 diferenças, todas isentas com `--base-jp` (voicepacks e EBOOT) → **OK com `--base-jp`**.
  - Sem `--base-jp` aparecem EBOOT, voicepack do AKYO_0000A e OBJ do AKYO_0010A (as 3 primeiras de 99).
  - É invocação desatualizada, e não defeito.
- **EXP:** 857 diferenças; com as isenções do `--base-jp` sobram 757. A classificação é individual (`M1_EXP_CLASSIFICADO.tsv`):

| classe (de `VALIDACAO_ISO_EXP_D1.tsv`) | qtd | o que é |
|---|---|---|
| GIM_MANIFESTO_APROVADO | 524 | recursos do manifesto gráfico vigente 22NOV_ap, aprovados depois do retrato da entrega (bd_blno v18, bd_gbg v16, bd_zano v14, os bd_m*, os CUT_ORN etc.) |
| GIM_E5_OK | 228 | correção E5 (só o RGB dos texels com alfa 0); alfa e RGB visível idênticos ao PNG aprovado |
| OBJ_M7_CONHECIDO | 4 | BKIR_0107A, CKUR_0178A, EMAN_0015A, EMAN_0041A (correção M7) |
| envpsp.dat (fora do RES.DAT) | 1 | patch de 2 bytes do `--hud` (largura do bd_zano); o envpsp do construtor é idêntico ao da entrega |
| sem explicação | **0** | — |

- **Causa comprovada:** o manifesto de referência é o retrato da entrega. A EXP leva de propósito as correções aprovadas depois dela
  (22NOV_ap), mais as experimentais E5 e M7. O M1 só vai passar na EXP se o retrato for regravado (`--gravar-manifesto`). Isso
  **não** foi feito: mudaria a expectativa histórica e depende da sua decisão de promover a EXP.
- **Separação pedida:** "outros" = M1 e G1.

## 3. Resumo
- **Defeito real:** 1, o C1 da entrega = AG21 (BKIR_0107A, Record, opção 2). Corrigido na ISO EXP.
- **Expectativa desatualizada:** G1 (as duas ISOs) e M1 da entrega, pela invocação sem `--base-jp`, e M1 da EXP, pelo retrato da
  entrega × correções aprovadas e experimentais.
- **Exceção documentada:** G3 da EXP (HUD bd_zano 32×120).
- Nenhuma verificação nova foi criada no verificador histórico. O script complementar só lista, e não decide aprovação.
