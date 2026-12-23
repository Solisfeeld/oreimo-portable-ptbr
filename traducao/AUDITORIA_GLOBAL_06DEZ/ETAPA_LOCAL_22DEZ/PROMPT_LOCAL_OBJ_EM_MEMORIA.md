# Etapa local: OBJ em memória depois dos lotes 1, 2 e 3 do L1 e dos blocos 1, 2 e 3 do L2 lotes A a I do L5 e blocos 1 e 2 do L3 (atualizado em 23/12/2026)

Rodar no computador do Mike, em `/home/mike/Documentos/Oreimo`, no ramo `arquivo-completo`. Não gera ISO e não abre o PPSSPP; a única cena alterada é a do item 3.

1. **Conferir as entradas** (`sha256sum`):

| Arquivo | SHA-256 |
|---|---|
| `build/extraido/disco2_jp/RES.DAT` | d14ca6c120bdfe546bb0ab2cf9839e593cbff7577048cc6762e95195aad04014 |
| `build/extraido/disco1_jp/RES.DAT` | 7577e395fbc493b37370eb86c916a8b109db321f53e18530ee921d544f26c624 |
| `build/extraido/disco1_en/RES.DAT` | 9ca6aea189375be145d0522da1d3c850b2a2892fd58dadf96b9e574e97336b03 |
| `build/trabalho_07dez/RES_d2_isoap.DAT` | 96b89c3475ccb1de475f6e0d552c85793d247fb6ec9966c1a201daf2da341394 |

   Se faltar algum dos três primeiros: extrair `/PSP_GAME/INSDIR/RES.DAT` da ISO original com `ferramentas/isofs.py extrair` (CLAUDE.md, "Fluxo de
   trabalho"). Se faltar o quarto: extrair o mesmo caminho de `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` (md5 0bd94f1dc7af0ccd9188523ae30e639b).
   Se a ISO necessária também faltar ou um hash não bater: parar e relatar, sem improvisar.
2. **Rodar os dois testes, um de cada vez, em primeiro plano, com `timeout 900`**, gravando a saída e o código de saída em `resultados/`:
   - `traducao/AUDITORIA_GLOBAL_06DEZ/scripts/teste_estado_d2_indice_22dez.py` (esperado: `RESUMO: TUDO OK`);
   - `testes/teste_dialogos_escala_100.py` (esperado: `RESUMO: TUDO OK`).

   O primeiro é o `testes/teste_estado_d2_pos_A6.py` inteiro, com uma só função trocada. O original compara os OBJ pela posição do bloco montado e
   acusaria falas editadas que vêm depois de uma caixa de continuação (cerca de 300 acusações falsas no ensaio sintético). O original não foi alterado; não é preciso rodá-lo.
3. **Só se os dois passarem: aplicar `_GSEN_0022A`@52** (pré-aprovada pelo Mike em 22/12; 2 caixas viram 1, como no JP):

```bash
build/venv/bin/python traducao/AUDITORIA_GLOBAL_06DEZ/scripts/ling_aplicar_17dez.py traducao/AUDITORIA_GLOBAL_06DEZ/ETAPA_LOCAL_22DEZ/ENTRADA_L5_GSEN52.tsv L5_GSEN52 --caixas "_GSEN_0022A@52=2>1"
```

   Esperado: `1 a aplicar, 0 recusadas` e `1 falas aplicadas`; se os OBJ não conferirem, o próprio script restaura a cena. Depois, tirar a exceção que deixa de valer:

```bash
sed -i '/^2\t_GSEN_0022A\t52\t/d' testes/pontuacao_l5_excecoes.tsv
```

   Rodar de novo o primeiro teste do item 2 e também `testes/teste_pontuacao_travessao_reticencias.py` (esperado: `RESUMO: OK`) e `testes/teste_roundtrip_disco1.py`.
4. **Se houver falha:** não alterar teste, cena nem registro à mão. Gravar a saída completa e devolver.
5. Conferir que nenhum Python ficou ativo; commit de `resultados/` e, se o item 3 foi feito, da cena, do registro, do backup, de `aplicacao/L5_GSEN52/` e da lista
   de exceções; push em `arquivo-completo`. Nunca versionar `RES.DAT` ou ISO.

Devolver: `resultados/hashes_entradas.txt`, `resultados/teste_estado_d2_antes.txt`, `resultados/teste_dialogos_escala_100.txt`, `resultados/aplicacao_gsen52.txt`,
`resultados/teste_estado_d2_depois.txt`, `resultados/teste_pontuacao.txt` e `resultados/teste_roundtrip_disco1.txt` (cada um com o código de saída no fim).
