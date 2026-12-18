# Teste histórico `testes/teste_auditoria_d2.py` depois do T-5 (17/12/2026) — e a pasta "AS 232 FALAS/"

## Por que o teste aborta na raiz do projeto

* A pasta `AS 232 FALAS/` (as 232 traduções externas de 07/11: `TRADUCAO_FINAL_COM_FRESCURA_ptbr.tsv`, a planilha `.xlsx` e um
  notebook) **nunca existiu na raiz do projeto**. Ela só existe, como pasta real, nas raízes de fase `build/fase10`, `fase11`, `fase13`
  e `fase14/raiz/`.
* A ferramenta testada (`ferramentas/auditoria_pre_integracao_d2.py`, linhas 65–66) procura `ROOT/"AS 232 FALAS"/…`. Por isso, rodada
  na raiz, ela aborta com `FileNotFoundError` antes das verificações de estado.
* Isso já constava do diagnóstico de 07/12 (`../LEIA-ME.md`, decisão do Mike). O teste é **histórico**: mede a ferramenta de
  auditoria PRÉ-integração. O texto dele e a linha de base de 07/11 são preservados por hash
  (`../SHA256_TESTE_HISTORICO_PRESERVADO_07dez.txt`).
* **Forma correta de executá-lo** (sem enfraquecer nada):
  `python3 AG/scripts/diag_teste_auditoria_d2_07dez.py <saída.json> traducao <rótulo>`. O script monta uma raiz temporária com a
  cópia de `AS 232 FALAS` da F14 e roda a auditoria como o teste, comparando campo a campo com a base de 07/11.
* **Não foi criado link na raiz** (seria uma dependência frágil entre pastas).

## Correção de 17/12 (noite): versões alteradas no T-5 revertidas

* Na aplicação do T-5 (17/12, ≈21h20), o teste histórico e a ferramenta pré-integração receberam a regra nova ("PT sem escala"). Isso
  contrariava a preservação de 07/12.
* **Os dois foram restaurados** byte a byte a partir dos backups:
  * `testes/teste_auditoria_d2.py` voltou ao sha256 527a7c98…; as 6 entradas de `SHA256_TESTE_HISTORICO_PRESERVADO_07dez.txt` conferem;
  * `ferramentas/auditoria_pre_integracao_d2.py` voltou ao sha256 fb5ebfa0….
* As versões revertidas ficam em `PF/_HISTORICO/*_versao_T5_REVERTIDA_17dez.py`.
* **A regra do T-5 continua protegida** pelas verificações do estado vigente:
  * `testes/teste_dialogos_escala_100.py`;
  * `testes/teste_estado_d2_pos_A6.py`;
  * `ferramentas/verificar.py`.

## Resultado do teste histórico depois do T-5 (`DIAG_oficial_17dez_pos_T5.json`)

São as mesmas 5 verificações em falha de 07/12. F2, F4 e F5 são idênticas; F1 e F3 mudam só pelo T-5:

* **F1:** ocorrências 2.821 → 2.834.
  * Mais 6 "pt_atual da planilha ≠ PT do arquivo de cena" e mais 8 de escala ("conjunto de escalas N difere do JP" ×6; "texto fora dos
    blocos" ×2): são as falas do T-5 que estão nas planilhas 232/438, e a ferramenta pré-integração ainda espera as escalas do JP.
  * Menos 1 "linha passa da área segura (484)": `_GSEN_0024A`@329, resolvida pelo T-5.
* **F3:** as mesmas 6 falas do T-5 na lista 438 (ex.: `_CKUR_0010A`@107) e a `_GSEN_0024A`@329 sem o aviso de área segura.
* Nenhuma diferença sem causa registrada.
