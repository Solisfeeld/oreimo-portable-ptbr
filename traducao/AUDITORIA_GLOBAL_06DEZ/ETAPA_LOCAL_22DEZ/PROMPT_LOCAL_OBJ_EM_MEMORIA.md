# Etapa local: OBJ em memória depois dos lotes 1, 2 e 3 do L1 e dos blocos 1, 2 e 3 do L2 e lotes A, B e C do L5 (22/12/2026)

Rodar no computador do Mike, em `/home/mike/Documentos/Oreimo`, no ramo `arquivo-completo`. Não gera ISO, não abre o PPSSPP, não altera cenas.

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
2. **Rodar os dois testes, um de cada vez, em primeiro plano, com `timeout 900`**, gravando a saída em `resultados/`:
   `testes/teste_estado_d2_pos_A6.py` (esperado: `RESUMO: TUDO OK`) e `testes/teste_dialogos_escala_100.py` (nenhuma linha `FALHA`). Anotar o código de saída.
3. **Se houver falha:** não alterar teste, cena nem registro. Gravar a saída completa e devolver.
4. Conferir que nenhum Python ficou ativo; commit só de `resultados/` e push em `arquivo-completo`. Nunca versionar `RES.DAT` ou ISO.

Devolver: `resultados/hashes_entradas.txt`, `resultados/teste_estado_d2_pos_A6.txt`, `resultados/teste_dialogos_escala_100.txt` (com o código de saída no fim).
