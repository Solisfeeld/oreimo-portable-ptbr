# Adendo (17/12/2026, depois da confirmação do Mike) — reversão do teste e da ferramenta históricos

O LEIA-ME desta pasta (somente leitura) diz, no item 44, que `ferramentas/auditoria_pre_integracao_d2.py` e
`testes/teste_auditoria_d2.py` receberam a regra do T-5. **Essa alteração foi desfeita.**

- Os dois são o teste e a ferramenta históricos, preservados por hash desde a decisão de 07/12
  (`AG/TESTE_AUDITORIA_D2_DIAG_07DEZ/SHA256_TESTE_HISTORICO_PRESERVADO_07dez.txt`). Mudá-los contrariava essa decisão.
- Foram restaurados byte a byte a partir de `PF/_HISTORICO/*_antes_T5_17dez.py`: `sha256sum -c` 6/6 corretos (teste
  527a7c98…, ferramenta fb5ebfa0…). As versões alteradas ficam em `PF/_HISTORICO/*_versao_T5_REVERTIDA_17dez.py`, só como registro.
- A regra do T-5 continua verificada por:
  - `testes/teste_dialogos_escala_100.py` (permanente; cópia nesta pasta);
  - `testes/teste_estado_d2_pos_A6.py` (TUDO OK em 17/12);
  - `ferramentas/verificar.py` (D1 0 / D2 0 problemas).

  Nenhuma verificação foi enfraquecida ou desativada.
- A execução correta do teste histórico continua a ser pelo `AG/scripts/diag_teste_auditoria_d2_07dez.py`. O diagnóstico
  depois do T-5 está em `AG/TESTE_AUDITORIA_D2_DIAG_07DEZ/pos_T5_17dez/LEIA-ME.md`: todas as diferenças em relação a 07/12
  vêm do T-5.

Os arquivos protegidos desta pasta não foram alterados (`SHA256SUMS.txt` continua valendo para os 6 listados).
