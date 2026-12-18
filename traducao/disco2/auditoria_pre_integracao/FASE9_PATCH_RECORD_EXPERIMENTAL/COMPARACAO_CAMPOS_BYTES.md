# Fase 9: campos e bytes que a correção mudaria (OBJ experimental × OBJ emitido hoje)

Gerado por `testes/teste_records_1301_exp.py` (R5); a tabela completa está em `resultados/campos_alterados.tsv`.

* **Emitido hoje:** Disco 1 = `entrega/Oreimo_Disco1_PTBR.iso`; Disco 2 = `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso`.
  O construtor oficial reproduz esses OBJ byte a byte a partir das cenas oficiais.
* **Experimental:** as mesmas cenas, construídas com `patch/oreimo_script_exp.py`.
* **Formato do bloco 1301:** opção k ocupa +10+12k (Record), +14+12k (destino) e +18+12k (contagem). Cada campo é u32
  *little-endian* sem alinhamento.

| Disco | Cena | Bloco JP → emitido | Opção | Campo | Offset no bloco | Offset no OBJ | Valor hoje → novo | Bytes hoje → novos | Bytes que mudam |
|---|---|---|---|---|---|---|---|---|---|
| 2 | `_GSEN_0024A` | 184 → 185 | 2 (Record 54) | destino | +26 | 18122 | 250 → **251** | `fa000000` → `fb000000` | 1 |
| 1 | `BKIR_0107A` | 217 → 217 | 2 (Record 28, contagem 4) | destino | +26 | 13146 | 465 → **466** | `d1010000` → `d2010000` | 1 |
| 1 | `CKUR_0178A` | 33 → 33 | 1 (Record 30) | contagem | +18 | 2466 | 4 → **3** | `04000000` → `03000000` | 1 |
| 1 | `EMAN_0015A` | 161 → 161 | 1 (Record 50) | contagem | +18 | 8834 | 5 → **6** | `05000000` → `06000000` | 1 |
| 1 | `EMAN_0041A` | 94 → 94 | 1 (Record 53) | contagem | +18 | 5810 | 6 → **7** | `06000000` → `07000000` | 1 |

**Resultado:** batem exatamente com a simulação da Fase 8. Nenhuma alteração adicional; todas as outras 268 cenas do
Disco 2 e 296 do Disco 1 ficam byte a byte iguais. Em cada caso, o campo inteiro de 4 bytes foi conferido. Só o byte menos
significativo muda porque os valores, antigos e novos, são menores que 256. A correção, porém, grava o campo u32 inteiro.

Explicação de cada caso, com a JP como referência:

| Caso | JP | O que a tradução fez | Hoje | Correção |
|---|---|---|---|---|
| `_GSEN_0024A`@184 op2 | destino 250 | continuação em V4@151, antes do destino | destino não remapeado (o construtor só via a opção 1); o ramo é pulado (confirmado no PPSSPP) | 251; ramo completo (confirmado no PPSSPP, Fase 8) |
| `BKIR_0107A`@217 op2 | as duas entradas são o Record 28, com destino 465 e contagens 0 e 4 | continuação antes do destino | entrada 2 aponta para o 465, que na entrega é um 703 (troca de cena) | 466 (o EN também usa 466) |
| `CKUR_0178A`@33 | janela de 3 falas | continuação **dentro do ramo**, não na janela | 4: a regra antiga mede a partir do destino | 3 (janela intacta) |
| `EMAN_0015A`@161 | janela de 5 falas | continuação **dentro da janela** | 5: a janela fecha antes da última fala | 6 (o EN também usa 6) |
| `EMAN_0041A`@94 | janela de 6 falas | continuação **dentro da janela** | 6: a janela fecha antes da última fala | 7 |
