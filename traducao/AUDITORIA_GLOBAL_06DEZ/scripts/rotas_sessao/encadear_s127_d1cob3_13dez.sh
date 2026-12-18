#!/bin/bash
# 13/12/2026: espera a marca de fim do lote s126 (D2) no log e lança o lote s127 (D1, 20 cob3_d1) pelo lote_destacado.sh.
# Não lança se houver PARAR_LOTE. Espera só a marca no log (sem pgrep -f: o vigia de 13/12 madrugada travou por casar consigo mesmo).
cd /home/mike/Documentos/Oreimo || exit 1
E=testes/visuais/etapaE_08dez; S=traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao; P=traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/planos_piloto
until grep -q "LOTE S126 TERMINOU\|PARAR_LOTE: lote interrompido" $E/lote_s126_d2cob2.log 2>/dev/null; do sleep 60; done
[ -f $E/PARAR_LOTE ] && { echo "PARAR_LOTE presente: s127 não lançado"; exit 0; }
sleep 20
bash $S/lote_destacado.sh $E/lote_s127_d1cob3.log bash -c "bash $S/d1_lote.sh '$(realpath build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso)' s127_d1cob3 'Novo jogo (cartão do D1 = depois da s125); 2ª rodada de cobertura do D1 por entrada de rota (13/12 tarde), sem Records herdados' $P/cob3_d1_*.json; echo LOTE S127 TERMINOU"
echo "s127 lançado"
