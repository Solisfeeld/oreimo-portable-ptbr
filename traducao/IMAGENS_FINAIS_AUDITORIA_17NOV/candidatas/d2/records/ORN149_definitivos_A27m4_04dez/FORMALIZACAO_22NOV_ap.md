# ORN149 PODRE — formalização da A27m4 no manifesto 22NOV_ap (04/12)

## 1. Aprovação e autorização do Mike (04/12)

- A27m4 **aprovada definitivamente** nos três formatos; **cut-in A** (B só experimental); trabalho gráfico do ORN149 **encerrado**.
  Registro completo: `APROVACAO_DEFINITIVA_04DEZ.md`.
- Formalização **autorizada** pelo Mike depois da documentação de repasse (feita antes: `PROMPT_RETOMADA_04DEZ.md`,
  `PF/REPASSE_COMPLETO_PROJETO_04DEZ.md`, `PF/CHECKPOINT_04DEZ.md`).

| formato | arquivo | sha256 | md5 |
|---|---|---|---|
| ícone 128×128 | `ORN149_ornament.png` | 4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6 | cf1c4e668e03bc4a5ce8369c4915a6d1 |
| pequeno 64×48 | `ORN149_main.png` | 9a4d6f6756f7f441b8b6368cb78dd744ebe8e02136a6fa1ad7e1b9982d8edda3 | eaed456c47452b35974f5909804d2f78 |
| cut-in A 128×128 | `CUT_ORN149.png` | cdf09385d945aa3767557d158a3f22ea74e57389fe0ee7af1a7f7a8d74155e9d | 6673d48b1ed5edb743ca553751499d0f |

Os três PNGs não foram tocados nesta etapa (conferidos contra `SHA256SUMS`/`MD5SUMS` pelo script do manifesto).

## 2. Manifesto 22NOV_ap (criado; o 22NOV_ao fica intocado)

| | |
|---|---|
| novo | `IF/MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv`, sha256 **293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b**, 0444, 578 linhas (`wc -l` = 577, sem quebra final) |
| anterior | `IF/MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv`, sha256 fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d (conferido depois: inalterado) |
| script | `IF/scripts/manifesto_ORN149_22nov_ap.py` (confere o sha do ao, não sobrescreve, confere md5/sha256 e as somas da consolidação, recusa texto pendente da A3) |
| comparação | `IF/COMPARACAO_MANIFESTOS_22NOV_ao_x_ap.md` e `.tsv` (`IF/scripts/comparar_manifestos_22nov_ao_ap.py`) |

- **Linhas alteradas: só 482, 550 e 551**, em 18 células (6 por linha). As outras 575 são idênticas byte a byte.
- Mudam `candidata_escolhida`, `caminho_completo`, `md5`, `sha256`, `aprovacao_visual` e `observacao` (que guarda caminho, md5, aprovação e
  ppsspp da J e registra a K3.2 como aprovada e superada). `disco`, `recurso`, `grupo`, `original_jp`, `destino_integracao` e `ppsspp`
  ("não testado no jogo (só textura)") não mudam.
- Linhas com texto pendente da A3 no D2: 5 no ao, 5 no ap (ORN120 main + CUT, ORN126 ×3). O número de linhas aplicáveis do D2 não aumentou.

## 3. A3

- `sobrepor_manifesto.py`: `MANIFESTOS["22NOV_ap"]` com o sha256 acima e **`PADRAO = "22NOV_ap"`**. `PENDENTES_LISTA` sem mudança.
- Backup: `PF/ferramenta_a3/execucoes/sobrepor_manifesto_ANTES_22NOV_ap.py.txt` (0444). O diff tem só essas duas mudanças.

## 4. Testes — esperado × obtido (todos executados em 04/12)

| teste | esperado | obtido | log / pasta (em `PF/ferramenta_a3/execucoes/`) |
|---|---|---|---|
| `testes_a3.py` | 32/32 | **32/32**, saída 0 | `testes_a3_22NOV_ap.log` |
| teste_anel_continuo | OK | **OK** (91 balões, 0 escurecidos) | `teste_anel_continuo_22NOV_ap.log` |
| teste_faixa_branca | OK | **OK** (0 com faixa) | `teste_faixa_branca_22NOV_ap.log` |
| teste_fundo_bordas | OK | **OK** (0 com fio no miolo) | `teste_fundo_bordas_22NOV_ap.log` |
| teste_residuo_verde | OK | **OK** (0 com resíduo) | `teste_residuo_verde_22NOV_ap.log` |
| teste_acabamento_contorno | OK | **OK** (0 das 91 com defeito) | `teste_acabamento_contorno_22NOV_ap.log` |
| simulação ORN149 isolada (F14, só leitura) | 3 / 0 / 4, sem divergências | **3 / 0 / 4**, divergências [], OK | `04dez_D2_ORN149_22NOV_ap_simulacao/` |
| simulação D2 completa `--hud` (F14, só leitura) | 232 / 5 / 371 / 4 | **237 linhas, 232 entram, 5 fora, 371 RES.DAT, 4 first.dat**, divergências [], OK | `04dez_D2_completo_hud_22NOV_ap_simulacao/` |
| comparação das simulações ao × ap | só o ORN149 muda | **OK**: contagens e `fora_por_estado` idênticos; só as linhas 482/550/551 e as 4 entradas do ORN149 mudam | `04dez_comparacao_simulacoes_22NOV_ao_x_ap.md/.json` (`IF/scripts/comparar_simulacoes_ORN149_22nov_ao_ap.py`) |

Nenhuma divergência. Nas 3 linhas: md5/sha256 ok, dimensões = JP, GIM formato 5 (P8), ciclo codifica→decodifica **0 px visíveis**, PRONTO.

| entrada RES.DAT | sha256 depois (GIM gz), 22NOV_ap |
|---|---|
| `image_ornament/ORN149.gim` | 8a2f3004756f64eefbb1bfff9a0b95727b0acceda314265606606ceb6db69e6a |
| `image_main/ORN149.gim` | 4046b8d703fd5af3a56481bc9ba1c1726485a3d64609d52c0f326a17f9001b3e |
| `image_cutin/CUT_ORN149.gim` e `script/_GSEN_0011A/000/002image_cutin/CUT_ORN149.gim` | 068fc502d67e6aa1bb464ff5187905a49cc59d9a7f597c1498de093d0035302c |

**Nenhum outro Record mudou** (ORN102, ORN103, ORN120, ORN126 e demais idênticos ao 22NOV_ao).

## 5. `VALIDACAO_TECNICA.tsv` e registros

- 3 linhas **acrescentadas** (`IF/scripts/validacao_tecnica_ORN149_22nov_ap.py`; backup `IF/_historico_validacao/VALIDACAO_TECNICA_ANTES_22NOV_ap.tsv`);
  as linhas da J ficam.

| | tamanho = JP | alfa | cores | GIM | ciclo | px ≠ JP | isolados | verdes | técnico |
|---|---|---|---|---|---|---|---|---|---|
| ícone | sim | 0–255 | 255 | 5 | 0 | 10159 | 2 | 0 | OK |
| pequeno | sim | 0–255 | 238 | 5 | 0 | 3020 | 0 | 0 | OK |
| cut-in A | sim | 0–255 | 256 | 5 | 0 | 15111 | 3 | 0 | OK |

  Os isolados são os mesmos ruídos de paleta invisíveis já examinados na J/A27m3 (`RELATORIO_TECNICO.md` §2).
- Registros (`PF/scripts_pacote/registros_aprovacao_ORN149_22nov_ap.py`, backups `PF/_HISTORICO/*_ANTES_22NOV_ap.*`): REGISTRO_APROVACOES
  (+3), HANDOFF_COMPLETO_22NOV (seção no topo, tabela de manifestos, progresso), STATUS, DECISOES_MIKE (+2), INDICE_PAINEL_29NOV, LEIA-ME
  da A3. `IF/DECISOES_IMAGENS.tsv` +1 (backup em `IF/_historico_validacao/`).
- Progresso (sem mudança: o ORN149 já contava como resolvido com a J): D1 99,7 % / 99,7 %; D2 97,6 % / 98,4 %; total 98,8 % / 99,2 % (feito / pronto).

## 6. PPSSPP — NÃO REALIZADO

`PROCEDIMENTO_PPSSPP_ORN149.md` (atualizado): caminho prólogo → Record nº 10 → rota da Sena → `_GSEN_0011A`; bloco 143 = cut-in, bloco
144 = concessão, bloco 172 = janela da Réplica/Record; separação entre o confirmado por leitura do script e o não verificado no jogo.
**Nenhuma ISO foi gerada; o teste no jogo não foi feito.**

## 7. Não alterado nesta etapa

Os 3 PNGs aprovados e a variante B; o manifesto 22NOV_ao e os anteriores; as consolidações J, K3.2, A27m2, A27m3 e anteriores; o ORN120,
o ORN126 e os demais Records; o D1; ISOs e builds. Nenhum método foi aplicado retroativamente. Documentos desta pasta alterados nesta
etapa: versão anterior em `historico/ANTES_formalizacao_22NOV_ap/`.

## 8. Próximos passos (cada um com autorização própria)

1. ISO de teste do D2 pela A3 (`--disco 2 --hud --aplicar` sobre a F14) → `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` +
   `testes/verificar_recursos_finais.py`.
2. Teste do ORN149 no PPSSPP pelo Mike (`PROCEDIMENTO_PPSSPP_ORN149.md`); o resultado vai para a coluna `ppsspp` no próximo manifesto (22NOV_aq).
3. Pendências gráficas do D2: pequeno + cut-in do ORN120 (formalização), ORN126, bd_thelp01, 14 candidatas de degraus pontuais nos balões.
