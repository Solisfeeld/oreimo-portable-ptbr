# CHECKPOINT — etapa E (06/12/2026, continuação pós-auditoria)

Pedido do Mike: `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_06DEZ_CONTINUIDADE_POS_AUDITORIA.txt` (16 itens) + complemento
`AG/PROMPT_MIKE_06DEZ_COMPLEMENTO_HISTORICO_AG11.txt` (as 2.567 NÃO são traduções faltantes: importação A6 adiada; não retraduzir).
Etapa anterior (D0–D6, concluída): `PF/CHECKPOINT_06DEZ.md`. AG = `traducao/AUDITORIA_GLOBAL_06DEZ/`; PF = `traducao/PREPARACAO_FINAL_21NOV/`.

**Restrições vigentes:** nada formalizado. Nenhuma ISO, manifesto (22NOV_ap), A3, EBOOT/executável, script de cena ou arquivo
vigente (D1 ou D2, inclusive `traducao/disco2/cenas/`) substituído. Experimentos em cópias isoladas dentro de AG/ ou `build/`.
Nova ISO só com autorização. Espaço livre no início: 3,5 GB.

| passo | item do Mike | estado | onde |
|---|---|---|---|
| E0 | registro do pedido + este checkpoint | CONCLUÍDO | AG/PROMPT_MIKE_06DEZ_CONTINUIDADE_POS_AUDITORIA.txt |
| E1 | AG11/A6: 2.567 unidades, F13/F14, construir.py, importação experimental em cópia, build independente | CONCLUÍDO (ensaio; integração oficial depende do Mike) | AG/AG11_A6_reprodutibilidade/RELATORIO_AG11_A6.md: ensaio (patch 7 + 17 trocas F13 + 2.567 + envpsp + álbum) em `build/ag11_a6_ensaio_06dez/raiz` → 269/269 OBJs = F14 = 22NOV_ap, envpsp.dat = F14; oficial de hoje → 2.567 em JP (modo --base-jp), 138 OBJs ≠; AG12 (7 truncadas no oficial), AG13 (aspas do consolidado; rótulo do importador); conjuntos 232/303/438/1.122/1.628 cruzados |
| E2 | blocos 104 e tipos ignorados pelo extrator (D1+D2), extrator experimental, regressão | CONCLUÍDO exceto PPSSPP dos ramos A/C (A viável com cartão isolado sem NPJH50568; C exige save legítimo do 1º jogo completo) | AG/P07_falas_tipo104/extrator_experimental/LEIA-ME.md: único texto jogável não extraído = 18 falas 104 do _AKYO_0000A (resto = depuração AASTARTPOINT ou falso positivo); 18 traduções revisadas (sem tradução histórica PT); extrator experimental R1–R5 OK; AG14 (D1: Records + A1, já conhecidos) |
| E3 | Sim/Não no EBOOT (cópia isolada) + datas | CONCLUÍDO (cópias experimentais; teste no jogo da cópia depende de ISO); datas: falta localizar a rotina no depurador | AG/P04_sim_nao/DIAGNOSTICO_P04.md §6: 8 strings JP por EBOOT (1 exibida = はい＿いいえ; 2 a investigar no jogo: を入手しました, ありえんｗ; 5 de erro/depuração); `build/e3_eboot/D{1,2}_EBOOT_SimNao_EXPERIMENTAL.BIN` (12 bytes; md5 no JSON); data montada por código (sem string de formato) |
| E4 | AG06: revisão das 80+77 páginas | NÃO INICIADO | AG/AG06_dicas_sobre_icone/ |
| E5 | transparências: classificação das 90+ texturas | NÃO INICIADO | AG/P05_P09_P10_bordas_transparentes/ |
| E6 | riscos P01/P06: candidata segura | NÃO INICIADO | AG/P01_P06_borda_inferior/ |
| E7 | USOU!! grande/pequeno: lettering parelhado | NÃO INICIADO | AG/P05_P09_P10_bordas_transparentes/ ou pasta nova |
| E8 | P11 + P08 (Histórico D2) | NÃO INICIADO | AG/P11_modo_pular/, AG/P08_faixa_historico/ |
| E9 | folhas comparativas completas N1/N2/N4 + círculos do JP | NÃO INICIADO | AG/P03_P02_lettering_os_icon/ |
| E10 | evidências do ORN149 para o Mike | NÃO INICIADO | AG/ORN149_PPSSPP_06dez/ |
| E11 | cobertura ampliada (PPSSPP + estrutural), matriz com 8 níveis | NÃO INICIADO | AG/COBERTURA_JOGO_D1_D2.tsv |
| E12 | pendências antigas (ORN120, ORN126, bd_thelp01, 14 degraus) | NÃO INICIADO | — |
| E13 | D1: candidatas e plano | NÃO INICIADO | — |

**Próximo passo seguro:** E4 (AG06: revisão das 80+77 páginas das Dicas).
