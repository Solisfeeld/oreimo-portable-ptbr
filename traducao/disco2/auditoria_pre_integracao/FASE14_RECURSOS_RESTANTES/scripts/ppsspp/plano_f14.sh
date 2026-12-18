#!/usr/bin/env bash
# Fase 14: teste no PPSSPP SÓ dos recursos novos da candidata de recursos (balões, cartões CG30x, CG201C, Extras/Álbum).
# Perfil descartável build/ppsspp_f14 (SAVEDATA restaurado ao inicial antes de cada execução); uma execução por vez;
# cada ISO de inspeção é criada da ISO candidata F14, conferida, usada e apagada. Cenas e falas inalteradas não são retestadas.
set -uo pipefail
cd /home/mike/Documentos/Oreimo
B=testes/inspecao_f14; R=$B/roteiros/percorrer_f14.py; X=$B/iso_e_testes.sh
ISO=build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso
c() { echo "##### $1 $(date +%T)"; }
c extras; $B/executar.sh f14_extras_album "$ISO" ferramentas/ppsspp/cenarios/teste_extras.py
c _CKUR_0005T; $X _CKUR_0005T f14 "BAL|$R|--cadeia _CKUR_0005T --auto _CKUR_0005T --replicas _CKUR_0005T:27 _CKUR_0005T:58 _CKUR_0005T:89 --foco _CKUR_0005T:25-100 --ate _CKUR_0005T:100 --max 1500"
c _BKIR_0004T; $X _BKIR_0004T f14 "BAL|$R|--cadeia _BKIR_0004T --auto _BKIR_0004T --replicas _BKIR_0004T:33 _BKIR_0004T:130 --foco _BKIR_0004T:30-140 --ate _BKIR_0004T:140 --max 1500"
c _GSEN_0013T; $X _GSEN_0013T f14 "BAL|$R|--cadeia _GSEN_0013T --auto _GSEN_0013T --replicas _GSEN_0013T:32 _GSEN_0013T:87 _GSEN_0013T:115 --foco _GSEN_0013T:30-125 --ate _GSEN_0013T:125 --max 1500"
c _KIFK_0006T; $X _KIFK_0006T f14 "BAL|$R|--cadeia _KIFK_0006T --auto _KIFK_0006T --replicas _KIFK_0006T:34 _KIFK_0006T:55 --foco _KIFK_0006T:30-65 --ate _KIFK_0006T:65 --max 1500"
c _EMAN_0015T; $X _EMAN_0015T f14 "BAL|$R|--cadeia _EMAN_0015T --auto _EMAN_0015T --replicas _EMAN_0015T:30 _EMAN_0015T:68 _EMAN_0015T:132 --foco _EMAN_0015T:28-140 --ate _EMAN_0015T:140 --max 1800"
c _BKIR_0017A; $X _BKIR_0017A f14 "CG303|$R|--cadeia _BKIR_0017A --foco _BKIR_0017A:0-20 --ate _BKIR_0017A:16"
c _DSAO_0020A; $X _DSAO_0020A f14 "CG307|$R|--cadeia _DSAO_0020A --foco _DSAO_0020A:0-20 --ate _DSAO_0020A:16"
c _KIFK_0002A; $X _KIFK_0002A f14 "CG201C|$R|--cadeia _KIFK_0002A --foco _KIFK_0002A:118-132 --ate _KIFK_0002A:130 --max 3000"
echo "##### fim $(date +%T)"
