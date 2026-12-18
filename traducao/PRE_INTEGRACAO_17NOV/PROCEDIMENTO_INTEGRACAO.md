# Procedimento de integração (proposto — NADA executado)

Cada passo marcado **[A…]** só com a autorização correspondente (lista no fim). Antes de cada passo e no fim de cada disco:
`python3 traducao/PRE_INTEGRACAO_17NOV/scripts/verificar_pre_integracao.py` (e `--completo` no início e no fim).
Toda ISO sai em `build/iso_teste/` (o `construir.py` já recusa `entrega/`). Um teste do PPSSPP por vez, perfil e SAVEDATA
descartáveis (`testes/inspecao_grafica/executar.sh`); SAVEDATA do projeto conferido por hash depois de cada execução.

## Proibições durante toda a integração

* **Não rodar** `humana_disco2.py reservadas` nem `humana_disco2.py integrar` no projeto: os dois regravam `reservadas.tsv`
  (ensaio de 17/11: o `contexto` de 2.544 linhas é regenerado e 47 EN + 5 ES são reescritos; na estratégia A, a coluna
  `motivo` some). `exportar`, `revisao`, `validar` e `importar` não tocam no `reservadas.tsv` (conferido).
* Não rodar `exportar` antes do passo D2-1. Depois da importação, `exportar` deixa `pendentes.tsv` com 0 linhas (esperado);
  os motivos ficam no arquivo do passo D2-1.
* Não usar `--sobrescrever`, não reimportar consolidados antigos (REVISAO_FINAL, TRABALHO_07NOV etc.), não regenerar imagens.

## Comum aos dois discos

* **C-0** Backup: `tar` de `traducao/`, `ferramentas/` e `testes/` com sha256 (fora de `entrega/`); `verificar_pre_integracao.py --completo`.
* **C-1 [A2]** Patch dos Records: `ferramentas/oreimo_script.py` ← `build/d1retomada/raiz/ferramentas/oreimo_script.py`
  (sha256 d6850aa5…, idêntico nas raízes F11/F13/F14). Atualização autorizada das linhas de base que usam a regra antiga do
  1301 (`verificar_recursos_finais` C1 e M1).

## Disco 1

1. **D1-1 [A1]** Decidir as 11 correções de texto (`traducao/RETOMADA_13NOV/CORRECOES_DISCO1.tsv`; todas, parte ou nenhuma).
2. **D1-2** = C-1.
3. **D1-3** Copiar as cenas aprovadas de `build/d1retomada/raiz/traducao/disco1/cenas/` (11 arquivos); conferir que só as linhas
   `PT:` das unidades listadas mudam.
4. **D1-4** Build de teste (`construir.py --base-jp …` como na entrega) e comparação com `D1_candidata_retomada.iso`
   (md5 9158d9c2…): **tem de ser idêntica** se as 11 forem aceitas (prova de reprodutibilidade); `estrutura_d1.py` 0 divergências;
   `teste_roundtrip_disco1.py`, `teste_quebra.py`, `verificar.py`.
5. **D1-5 [A3]** Imagens escolhidas (linhas `disco` 1 e "1 e 2" do `MANIFESTO_IMAGENS_ESCOLHIDAS.tsv`) + patches binários
   (`PATCHES_BINARIOS.tsv`: `envpsp.dat` do HUD, `FONTE.PGF`) por sobreposição na ISO do D1-4, com uma ferramenta de sobreposição
   versionada (generalização de `iso_teste_texturas.py` + `iso_teste_envpsp.py`; o ensaio de 17/11 codificou as 502 texturas
   com 0 px de diferença). Saída: nova ISO de teste.
6. **D1-6** Testes da `MATRIZ_TESTES.tsv` (disco 1).
7. **D1-7 [A4]** Só então: a ISO aprovada vira a nova entrega **com outro nome** (a de 01/11, md5 53eab298…, nunca é sobrescrita).

## Disco 2

1. **D2-0** Backup de `traducao/disco2/` (com `humana/`) + sha256.
2. **D2-1 [A5]** Proteção das 2.610: copiar `PRE_INTEGRACAO_17NOV/ensaio_2610/motivos_reservas_2610.tsv` para
   `traducao/disco2/humana/` (estratégia B; `reservadas.tsv` intacto) e conferir o sha256. (A estratégia A da Fase 11 falhou no
   ensaio: o comando `reservadas` apaga a coluna recriada.)
3. **D2-2** = C-1 (se ainda não feito).
4. **D2-3** Patch das 7 falas (`PATCH_RESTAURACAO_7_09NOV/aplicar_patch7.py`), conferido por `SHA256_CENAS_ANTES_DEPOIS.tsv`.
5. **D2-4 [A6]** Importação das 2.567 (`FASE11…/IMPORTACAO_SEGURA_2567.tsv`) com `importar` (só chaves vazias, sem
   `--sobrescrever`), pelo critério de aprovação que o Mike definir; as 43 da V4 e as 7 protegidas por `PROTECAO_43_E_7.tsv`.
   Ensaiar antes numa cópia (verificadores da Fase 11).
6. **D2-5** Trocas editoriais da F13 (16 condicionadas; as 13 do consolidado já vêm na importação) e a fala @100 de
   `_DSAO_0003T` ("Era só vir como Bajeena, ué.", preferência do Mike, `PROPOSTAS_TEXTO/`). `_FAYA_0014A @32` entra pela
   importação — **[A7]** confirmar o texto.
7. **D2-6** `sincronizar_envpsp.py --disco 2` (sem `--atualizar`) → tem de reproduzir `CANDIDATA_RECURSOS/envpsp.tsv`.
8. **D2-7** `album.tsv` ← `CANDIDATA_RECURSOS/album.tsv` (conferir antes que o oficial = base do MANIFESTO da F14).
9. **D2-8** Conferência: as 269 cenas oficiais = `build/fase14/raiz/traducao/disco2/cenas/` exceto `_DSAO_0003T` (só @100);
   motivos 2.610/2.610 (verificador); `teste_humana_disco2` / `teste_auditoria_d2` com linhas de base atualizadas **[A2]**.
10. **D2-9 [A8]** Fluxograma: `fluxograma.tabela()` passa a ler `RETOMADA_TRADUCAO_17NOV/lote01_fluxograma_d2/fluxograma_extra.tsv`
    (mudança de ferramenta) **ou** sobreposição do `map_lote01.dat`; resultado = `map_lote01.dat` (md5 6353fa57…).
11. **D2-10** Build de teste e comparação com `F14_candidata_recursos.iso`: só `_DSAO_0003T` e `map.dat` podem diferir (antes das
    imagens); oráculo de saltos/Records (`verificar_iso_f14.py` adaptado).
12. **D2-11 [A3][A9]** Imagens escolhidas (disco 2 e "1 e 2") + `envpsp.dat` do HUD + `FONTE.PGF`, por sobreposição. Antes,
    decidir a propagação do "Pegou!" v12 **[A9]** e as 9 candidatas provisórias **[A10]**.
13. **D2-12** Testes da `MATRIZ_TESTES.tsv` (disco 2).
14. **D2-13 [A4]** A ISO aprovada vira `entrega/Oreimo_Disco2_PTBR.iso`.

## Ordem mais segura

1. Decisões pendentes (A1, A5, A7, A9, A10).
2. C-1 + Disco 1 texto (D1-1…D1-4): o Disco 1 está completo e tem ISO de referência — prova o patch dos Records.
3. Disco 2 texto (D2-0…D2-10), motivos primeiro.
4. Imagens dos dois discos por sobreposição (D1-5, D2-11), depois de A9/A10.
5. Testes (D1-6, D2-12) e só então entrega (A4).
