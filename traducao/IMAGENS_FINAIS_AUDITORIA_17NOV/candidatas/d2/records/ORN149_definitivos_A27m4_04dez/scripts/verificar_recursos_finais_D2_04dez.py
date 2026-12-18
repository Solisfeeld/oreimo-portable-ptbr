#!/usr/bin/env python3
"""Roda testes/verificar_recursos_finais.py (SEM alterá-lo) com as referências do DISCO 2: o script original tem fixas as ISOs JP/EN do
Disco 1 e o manifesto do D1 (`traducao/disco1/sistema/manifesto_aprovado.tsv`), por isso, numa ISO do D2, compara com o disco errado.
Aqui só se trocam, em memória, JP/EN pelas ISOs originais do Disco 2 e o manifesto M1 por um caminho inexistente (o D2 não tem manifesto
de recursos aprovados nesse formato). Checagens do original que são específicas do D1 (A2 = 713 HCA; A3/A4 = vídeos OIP_*) podem falhar
também na F14: por isso o resultado vale pela COMPARAÇÃO F14 × ISO nova (mesmas verificações, mesmos números, salvo o esperado).
Só lê ISOs.  build/venv/bin/python verificar_recursos_finais_D2_04dez.py <iso>"""
import sys
from pathlib import Path
R = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(R / "testes"))
import verificar_recursos_finais as VRF  # noqa: E402
VRF.JP = R / "Ore no Imouto (Japan) Disc 2" / "Ore no Imouto (Japan) Disc 2.iso"
VRF.EN = R / "Ore no Imouto (English v1) Disc 2" / "Ore no Imouto (English v1) Disc 2.iso"
VRF.MANIFESTO = R / "build" / "_inexistente_manifesto_D2.tsv"
assert not VRF.MANIFESTO.exists()
sys.argv = [sys.argv[0], sys.argv[1]]
sys.exit(VRF.main())
