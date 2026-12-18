#!/usr/bin/env bash
# Fase 13: teste no PPSSPP SÓ das falas alteradas na candidata editorial (índices EMITIDOS da ISO candidata F13).
# Perfil descartável build/ppsspp_f13 (SAVEDATA restaurado ao inicial antes de cada execução); uma execução por vez;
# cada ISO de inspeção é criada da ISO candidata, conferida, usada e apagada. Cenas inalteradas não são retestadas.
# Não alcançável aqui: _KIFK_0022A@98 (ramo do Record 45, obtido só em _KIFK_0007A@81, cadeia de ~15 cenas).
set -uo pipefail
cd /home/mike/Documentos/Oreimo
B=testes/inspecao_f13; R=$B/roteiros/percorrer_f13.py; X=$B/iso_e_testes.sh
c() { echo "##### $1 $(date +%T)"; }
c _CKUR_0018A; $X _CKUR_0018A f13 "E04|$R|--cadeia _CKUR_0018A --foco _CKUR_0018A:70-80 --ate _CKUR_0018A:80"
c _CKUR_0000A; $X _CKUR_0000A f13 "K13|$R|--cadeia _CKUR_0000A --foco _CKUR_0000A:325-335 --ate _CKUR_0000A:334"
c _CKUR_0003A; $X _CKUR_0003A f13 "K14|$R|--cadeia _CKUR_0003A --foco _CKUR_0003A:190-200 --ate _CKUR_0003A:199"
c _CKUR_0013A; $X _CKUR_0013A f13 "K15|$R|--cadeia _CKUR_0013A --foco _CKUR_0013A:130-140 --ate _CKUR_0013A:139"
c _DSAO_0019A; $X _DSAO_0019A f13 "M1|$R|--cadeia _DSAO_0019A --foco _DSAO_0019A:120-128 --ate _DSAO_0019A:126"
c _DSAO_0030A; $X _DSAO_0030A f13 "S06|$R|--cadeia _DSAO_0030A --foco _DSAO_0030A:148-157 --ate _DSAO_0030A:155"
c _FAYA_0000A; $X _FAYA_0000A f13 "REV_L03|$R|--cadeia _FAYA_0000A --foco _FAYA_0000A:260-270 --ate _FAYA_0000A:268"
c _FAYA_0028A; $X _FAYA_0028A f13 "N1|$R|--cadeia _FAYA_0028A --foco _FAYA_0028A:50-78 --ate _FAYA_0028A:78"
c _FAYA_0032A; $X _FAYA_0032A f13 "REV_L07|$R|--cadeia _FAYA_0032A --foco _FAYA_0032A:62-70 --ate _FAYA_0032A:69"
c _GSEN_0000A; $X _GSEN_0000A f13 "S08_M2|$R|--cadeia _GSEN_0000A _GSEN_0001T _GSEN_0002A --foco _GSEN_0000A:78-86 _GSEN_0002A:40-48 --ate _GSEN_0002A:47"
c _GSEN_0012A; $X _GSEN_0012A f13 "M2|$R|--cadeia _GSEN_0012A --foco _GSEN_0012A:112-120 --ate _GSEN_0012A:119"
c _GSEN_0016A; $X _GSEN_0016A f13 "M2|$R|--cadeia _GSEN_0016A _GSEN_0017T --auto _GSEN_0017T --foco _GSEN_0016A:10-145 _GSEN_0017T:14-20 --ate _GSEN_0017T:18 --max 3000"
c _GSEN_0018A; $X _GSEN_0018A f13 "S10|$R|--cadeia _GSEN_0018A --foco _GSEN_0018A:18-25 --ate _GSEN_0018A:23"
c _GSEN_0029E; $X _GSEN_0029E f13 "S07|$R|--cadeia _GSEN_0029E --foco _GSEN_0029E:34-42 --ate _GSEN_0029E:40"
c _KIFK_0007A; $X _KIFK_0007A f13 "VAR|$R|--cadeia _KIFK_0007A _KIFK_0008A --foco _KIFK_0007A:40-50 _KIFK_0007A:95-125 _KIFK_0007A:155-162 --ate _KIFK_0007A:186 _KIFK_0008A:3 --max 3000"
c _KIFK_0012A; $X _KIFK_0012A f13 "K10_L12|$R|--cadeia _KIFK_0012A _KIFK_0013A --foco _KIFK_0012A:378-385 _KIFK_0012A:405-412 --ate _KIFK_0013A:3 --max 3000"
echo "##### fim $(date +%T)"
