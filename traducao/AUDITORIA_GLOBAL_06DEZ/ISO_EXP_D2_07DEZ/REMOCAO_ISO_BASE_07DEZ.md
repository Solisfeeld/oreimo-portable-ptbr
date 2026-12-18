# Remoção da ISO base intermediária (07/12/2026) — autorizada pelo Mike (item 10, "exclusivamente essa remoção específica")

| arquivo | tamanho | md5 | situação |
|---|---|---|---|
| build/iso_teste/Oreimo_D2_posA6_base_07dez.iso | 1499793408 bytes | e43a9faf97d9f11a656fea3e0a0690ee | REMOVIDA |
| build/iso_teste/Oreimo_D2_posA6_base_REPRO_07dez.iso (cópia criada só para provar a reprodutibilidade) | 1499793408 bytes | e43a9faf97d9f11a656fea3e0a0690ee | REMOVIDA |

Condições comprovadas antes de remover:
1. **Reprodutível:** `python3 ferramentas/construir.py --disco 2 --base-jp --dir-saida <dir> --saida <iso>` sobre os mesmos arquivos
   oficiais (sha256 das cenas 5b377475…, envpsp cbe52fdf…, album 06ace7ff… — iguais aos de ANTES_BUILD.txt) gerou um arquivo com o
   **mesmo md5** (log construir_base_REPRO.log). Também pode ser reconstruída a partir da ISO experimental pela A3:
   `sobrepor_manifesto.py --restaurar build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez_recuperacao --iso <ISO EXP> --saida <nova>`.
2. **Sem conteúdo único:** idêntica byte a byte à reconstrução.
3. **Sem teste em andamento:** nenhum processo do PPSSPP, construir ou A3 rodando.
4. **Sem referência de ferramenta:** nenhuma ocorrência em ferramentas/, testes/ ou na A3. O `indice.json` da recuperação só registra o caminho de origem.
5. **ISO experimental íntegra:** md5 0f8c3adc4e7ff492e291af7c7ecb47aa (= o registrado no build).

Espaço livre: 10805551104 → 13805150208 bytes. Mantidos: as pastas de saída do construir (build/saida_d2_posA6_exp07dez, build/saida_d2_posA6_repro07dez),
a pasta de recuperação da A3 e todas as outras ISOs.
