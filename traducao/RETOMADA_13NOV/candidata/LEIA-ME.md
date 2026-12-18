# Candidata experimental do Disco 1 (retomada de 13/11/2026)

* ISO: `build/d1retomada/raiz/build/iso_teste/D1_candidata_retomada.iso` (não copiada para cá: 1,4 GB; reprodutível).
* Raiz isolada: `build/d1retomada/raiz` = cópia de `build/d1final/raiz_candidata` (10/11) sem a ISO + 1 correção nova
  (AKYO_0145A @750) aplicada por `scripts/aplicar_correcoes_retomada.py`.
* Construtor: `oreimo_script.py` = patch experimental dos Records da Fase 9 (idêntico às raízes F10–F14 do Disco 2).
* Reproduzir: `cd build/d1retomada/raiz && python3 ferramentas/construir.py --base-jp --saida build/iso_teste/D1_candidata_retomada.iso`.
* Hashes: `MANIFESTO.tsv`. Correções: `../CORRECOES_DISCO1.tsv`. Log do build: `build_candidata_retomada.log`.
* Não é entrega. A entrega oficial continua `entrega/Oreimo_Disco1_PTBR.iso` (md5 53eab298…), intacta.
