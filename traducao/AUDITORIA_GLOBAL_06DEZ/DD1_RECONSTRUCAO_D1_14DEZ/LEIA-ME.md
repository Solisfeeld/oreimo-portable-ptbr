# D-D1 — reconstrução do Disco 1 com E5 + AG21 + v6, como ISO de teste (14/12/2026, 22h46–22h56)

Pedido: `../PROMPT_MIKE_14DEZ_DD1_RECONSTRUCAO_D1.md` (texto integral).

**Estado: ISO DE TESTE. Ela não substitui a entrega. A promoção espera a aprovação do Mike.**

| item | valor |
|---|---|
| ISO de teste | `build/iso_teste/Oreimo_D1_TESTE_DD1_E5_AG21_v6_14dez.iso` |
| md5 / sha256 | **1ea0b2ba2f9c3f636a0a50b812b26380** / `9b67a1f8851ae2fad5532aaabd50a267b5bdb985a25896ae2dd7c09dd7a25871` |
| tamanho | 1.696.772.096 bytes |
| recuperação (A3) | `build/iso_teste/Oreimo_D1_TESTE_DD1_E5_AG21_v6_14dez_recuperacao/` |
| entrega anterior | `entrega/Oreimo_Disco1_PTBR.iso`: md5 53eab298…, sha256 `7cfecbde…4d89`, mtime 01/11. Intocada: conferida antes (`ANTES_BUILD.txt`) e depois (`DEPOIS_ENTREGA.txt`) |

## 1. Composição: só as versões já documentadas, nada a mais

A composição é a mesma, já documentada, da ISO EXP do D1 de 07/12 (`../ISO_EXP_D1_07DEZ/LEIA-ME.md` §1–§2).

**Construtor do D1:**
- cenas oficiais do D1, sem alteração;
- `OREIMO_ANEL_LEGADO=1`, ou seja, **sem** as 119 correções do anel (AG14).
- A correção M7 do construtor (janela de Record 1301, 17/11) é o **AG21**. Ela muda só os OBJ de BKIR_0107A, CKUR_0178A, EMAN_0015A
  e EMAN_0041A. Só o BKIR_0107A muda o destino.

**A3 oficial** (sha256 0dbbeab7…, `PADRAO` = 22NOV_ap), pelo wrapper `a3_exp_07dez.py`:
- manifesto `CANDIDATAS_D1_07DEZ/MANIFESTO_EXP_E5_D1_07DEZ.tsv` (sha256 c36f6494…) = 22NOV_ap (sha256 293772fa…, intacto) + as **84
  correções E5**;
- `--hud`;
- a **v6** do ESCOLHER/USAR? é a linha 347 do 22NOV_ap ("ESCOLHIDA 17/11", com o USOU!! v4 da sua edição), com a correção E5, que
  troca só o RGB dos 10.346 texels de alfa 0.

**Itens já aprovados que a ISO também traz, e que a entrega de 01/11 não tinha** (a validação abaixo os classifica um a um):
- as texturas do 22NOV_ap aprovadas depois da entrega (526 folhas: lote "Pegou!" de 30/11, bd_pmenu v3 etc.);
- o patch `--hud` ("CUIDADO!"/vidas do quebra-blocos; 2 bytes no envpsp.dat);
- ICON0/ICON1/PIC1 do save e da ISO;
- o glifo Á da FONTE.PGF.

**Não entram:**
- AG14 (119 anéis);
- CAND3 N1/N2/N4;
- P11;
- Dicas AG06;
- AG20 (bd_pmenu "ersonagen". No D1 o minijogo não está no Extras, igual ao JP, então não aparece no jogo normal);
- os 11 A1;
- nenhuma proposta editorial (ED 2, 3, 4b);
- nenhuma candidata pendente.

## 2. Reconstrução do zero e identidade

Entradas conferidas antes (`ANTES_BUILD.txt`): **nenhuma entrada do build mudou depois do build de 07/12** (cenas/sistema do D1,
ferramentas fora `ppsspp/`, A3, manifestos, extração JP).

```
OREIMO_ANEL_LEGADO=1 python3 ferramentas/construir.py --disco 1 --base-jp --dir-saida build/saida_d1_dd1_14dez \
    --saida build/iso_teste/Oreimo_D1_DD1_base_14dez.iso                                   # 22:49:23–22:51:05
python3 traducao/AUDITORIA_GLOBAL_06DEZ/scripts/a3_exp_07dez.py \
    EXP_E5_D1_07DEZ=traducao/AUDITORIA_GLOBAL_06DEZ/CANDIDATAS_D1_07DEZ/MANIFESTO_EXP_E5_D1_07DEZ.tsv --disco 1 --hud \
    --iso-base build/iso_teste/Oreimo_D1_DD1_base_14dez.iso --aplicar \
    --saida build/iso_teste/Oreimo_D1_TESTE_DD1_E5_AG21_v6_14dez.iso --relatorio <esta pasta>/a3_aplicacao   # até 22:51:57, OK
```

**Resultado:**
- base 24ca10d7…;
- ISO 1ea0b2ba…;
- **bit a bit idêntica (`cmp`) à ISO EXP do D1 de 07/12** (`build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso`) e à base mantida.

Esta é a 3ª reprodução idêntica: duas em 07/12 e esta.

Consequência: **todas as validações feitas na EXP do D1 valem para esta ISO sem repetição**, porque os bytes são os mesmos.

Logs: `build.txt`, `construir_base.log`, `a3_aplicacao.log`, `a3_aplicacao/`.

Limpeza: a base duplicada e a saída do construtor foram apagadas (G16dez, `ESPACO_06DEZ/EXECUCAO_11DEZ/REGISTRO.tsv`). A base de
07/12, que é igual, fica.

## 3. Integridade e regressão

| teste | resultado | situação |
|---|---|---|
| validação folha a folha × entrega (`validar_iso_exp_d1_07dez.py`; o script mudou depois de 07/12) | GIM_MANIFESTO_APROVADO 526, GIM_E5_OK 228 (84 recursos), OBJ_M7_CONHECIDO 4, OUTRA_DIFERENTE 4 (first.dat: ícones aprovados + seekmap); **OBJ_INESPERADO 0, GIM_E5_FALHA 0**; TSV idêntico ao de 07/12 | **rodado hoje** (`validacao/`) |
| área segura das caixas (`teste_area_segura_caixas.py`; teste e exceções mudaram depois de 07/12) | ISO: 300 cenas, **0 linhas acima de 484 u**; 37.167/37.167 OK; 6 avisos = exceções registradas (AG19b do D2 e 2 de depuração do D1) | **rodado hoje** (`testes/teste_area_segura.log`) |
| A3 `testes_a3.py` | 32/32 | 07/12, com as mesmas entradas e o mesmo código (`../ISO_EXP_D1_07DEZ/testes/testes_a3.log`) |
| 5 regressões gráficas | 5/5 | 07/12, idem |
| roundtrip do D1 | 35/35 | 07/12, idem |
| quebra | OK | 07/12, idem |
| `verificar_recursos_finais.py` | 14/17, os 3 explicados (G1 = igual à entrega; G3 = exceção do HUD; M1 = compara com o manifesto da entrega) | 07/12 (`../VERIFICADOR_14_17_D1_07DEZ/LEIA-ME.md`) |
| reprodutibilidade | 3 builds idênticos | acima |

Os testes que não foram repetidos são determinísticos e tiveram as mesmas entradas e o mesmo código. A ISO resultante é a mesma, bit a
bit (regra de 11/12: não repetir teste determinístico sem mudança nas entradas).

## 4. No jogo (na EXP do D1, mesmos bytes)

- **AG21 correto em jogo normal:** s90r5 (08/12), O.R.E. 28 no `BKIR_0107A`; na entrega o salto errado foi reproduzido na s110
  (`../AG21_BKIR_0107A_08DEZ/LEIA-ME.md`). Falas alcançáveis do BKIR_0107A: entrega 136/167, EXP 167/167.
- **Finais 34/34 em jogo normal** (`../ROTAS_08DEZ/FINAIS_GUIAS_x_GRAFO.tsv`).
- Álbum 100 % ("Completo").
- **Cobertura por fala 18.472/18.475** pela repetição validada pelo traço; as 3 restantes ficam abaixo do limite
  (`../ROTAS_08DEZ/COBERTURA_FALAS_12DEZ/CLASSIFICACAO_LACUNAS_13DEZ.md` §7.2).
- **E5 no jogo:**
  - cut-in "Pegou!" e balões, JP × entrega × EXP, em software 1× e OpenGL 2×: franja da entrega 1,81 % → 0,51 % (JP 0,27 %), sem halo
    novo (`../D1_CUTINS_JOGO_07DEZ/LEIA-ME.md`);
  - título, Extras, Álbum e selo NOVO em OpenGL 2× (`../ISO_EXP_D1_07DEZ/jogo_hw2x/`);
  - janela de Record (AKYO_0030A@118) JP/entrega/EXP, em software 1× e GL 2×, sem franja nem halo (N4).
- **os_icon v6 no jogo normal:** "USAR?" com a janela aberta e "USOU!!" depois do uso, por exemplo
  `testes/visuais/etapaE_08dez/s127c_d1cob3r2/capturas/AKYO_0037A_75_record_{2usar,3usou}_a.png`.
- **Não visíveis no jogo normal do D1:** `bd_smenu`, `bd_pmenu` e o `--hud` são do minijogo, que o D1 não oferece (igual ao JP; E11 e
  AG20 §6). Neles, a validação folha a folha prova que alfa e RGB visível são iguais ao PNG aprovado; só mudam os texels de alfa 0.

Nenhuma partida foi repetida para esta ISO.

**Conferência visual sugerida para você** (opcional; a ISO é a mesma que já conferiu na EXP), em PPSSPP OpenGL 2×:
1. `AKYO_0030A`, "Pegou!" do O.R.E. 01;
2. uma janela de Record com USAR?/USOU!!;
3. `BKIR_0107A`, Record O.R.E. 28 na 2ª opção: tem de seguir na mesma cena, não pular para o BKIR_0109E.

## 5. Promoção definitiva — preparada, NÃO executada (espera a sua aprovação)

1. Preservar a entrega anterior inteira: copiar para `backups/disco1/Oreimo_Disco1_PTBR_ENTREGA_2026-11-01_md5-53eab298.iso`.
   - Conferir md5 e sha256 da cópia contra `ANTES_BUILD.txt`.
   - Atualizar `backups/disco1/LEIA-ME.txt`.
2. Copiar a ISO de teste para `entrega/Oreimo_Disco1_PTBR.iso` (cópia física, sem link) e conferir md5 1ea0b2ba / sha256 9b67a1f8.
3. Apagar a ISO de teste, que vira duplicata da entrega. A EXP de 07/12 fica, porque os registros das partidas e a cobertura apontam
   para ela.
4. Atualizar CLAUDE.md (regra 4: md5 da entrega D1), STATUS.md e o índice de pendências, e marcar D-D1 como decidido.
5. Publicação externa só com uma nova autorização (regra 5).

Espaço: a promoção ocupa +1,4 GiB (o backup da entrega anterior) e libera 1,6 GiB (a ISO de teste). Livre hoje: 28 GiB.

## 6. Promoção EXECUTADA (14/12, 23h17; autorização `../PROMPT_MIKE_14DEZ_PROMOCAO_D1.md`)

**Conferência pedida antes da promoção: verificador `verificar_recursos_finais.py`, rodado de novo na ISO de teste**
(`testes/vrf_iso_dd1.log`, `testes/vrf_iso_dd1_base_jp.log`):
- Sem `--base-jp`: **14/17**, com as mesmas falhas G1, G3 e M1. A saída é **idêntica** ao log de 07/12.
- Com `--base-jp`, que é a invocação correta para ISO construída sobre o JP: **15/17** (G3, M1). É igual ao log de 07/12, salvo a
  ordem das chaves de um dicionário, com as mesmas contagens.
- As 3 falhas continuam explicadas em `../VERIFICADOR_14_17_D1_07DEZ/LEIA-ME.md`:
  - G1: expectativa desatualizada pela invocação sem `--base-jp`;
  - G3: exceção documentada do HUD (bd_zano 32×120);
  - M1: o retrato gravado é o da entrega antiga. As diferenças são os aprovados do 22NOV_ap (bd_blno v18, bd_gbg v16…), o E5, o M7 e o
    patch `--hud`, todas classificadas.
- **Nenhuma regressão inesperada.**

**Passos** (registro completo em `PROMOCAO_14DEZ.txt`):
1. Entrega anterior copiada para `backups/disco1/Oreimo_Disco1_PTBR_ENTREGA_2026-11-01_md5-53eab298.iso`: md5 53eab298 e sha256
   7cfecbde conferidos, cmp igual, data original preservada. `backups/disco1/LEIA-ME.txt` atualizado.
2. A ISO de teste foi copiada por um nome temporário (com cmp) e trocada atomicamente: `entrega/Oreimo_Disco1_PTBR.iso` = md5
   **1ea0b2ba**, sha256 **9b67a1f8…**.
   - cmp = EXP de 07/12 (`build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso`), byte a byte.
   - cmp = ISO de teste.
3. Com a integridade comprovada, a ISO de teste e a sua pasta de recuperação foram apagadas (G17dez no REGISTRO.tsv).
   - A recuperação era igual à da EXP, salvo o campo `iso_base`.
   - Ficam a EXP e a recuperação dela, que são as referências dos registros das partidas e da cobertura.
4. Documentos atualizados: CLAUDE.md (regra 4), STATUS.md, `PROMPT_RETOMADA_06DEZ.md` (md5 esperado), índice de pendências, pacote
   de decisões e retomada.

**Fora desta autorização:**
- as demais candidatas gráficas, textuais e editoriais continuam pendentes;
- publicação não autorizada: o item do Internet Archive publicado pelo Mike continua com a 53eab298.
