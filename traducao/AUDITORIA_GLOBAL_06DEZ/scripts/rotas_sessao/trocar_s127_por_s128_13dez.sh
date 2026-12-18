#!/bin/bash
# 13/12/2026 (noite): espera a s127 parar pelo PARAR_LOTE (depois da partida em curso) e lança a s128 = 5 partidas de cobertura das
# falas de FUGA DE EMERGÊNCIA do D1 (117 falas, reexecução exata; COBERTURA_FALAS_12DEZ/planejamento_fuga_13dez/). O resto da s127
# (s127b) fica em FILA_LOTES.tsv e o guarda (religado pelo lote_destacado.sh) lança-o depois da s128, se o horário permitir.
cd /home/mike/Documentos/Oreimo || exit 1
E=testes/visuais/etapaE_08dez; P=traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/planos_piloto
ISO=/home/mike/Documentos/Oreimo/build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso
until grep -q "PARAR_LOTE: lote interrompido" $E/lote_s127_d1cob3.log && ! ps -eo sid= | grep -qw 152522; do sleep 15; done
echo "$(date '+%d/%m %H:%M:%S') s127 parada pelo PARAR_LOTE ($(grep -c '^registrada' $E/lote_s127_d1cob3.log) partidas registradas); PARAR_LOTE removido; lançando s128" >> $E/EVENTOS_LOTES.log
rm -f $E/PARAR_LOTE
bash traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao/lote_destacado.sh $E/lote_s128_d1fuga.log bash -c \
  "bash traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao/d1_lote.sh '$ISO' s128_d1fuga 'Novo jogo; FUGA DE EMERGÊNCIA do D1 (janelas 0xFFFFFFFF), 5 partidas = 117 falas pela reexecução exata; 1ª Fuga cedo (AKYO_0039A@24) para conferir a mecânica' $P/fuga_d1_02_DSAO_0087A.json $P/fuga_d1_01_EMAN_0070E.json $P/fuga_d1_03_CKUR_0200E.json $P/fuga_d1_04_BKIR_0150E.json $P/fuga_d1_05_EMAN_0080E.json; echo LOTE S128 TERMINOU"
echo "rc=$?"
tail -2 $E/lotes_registro.tsv
