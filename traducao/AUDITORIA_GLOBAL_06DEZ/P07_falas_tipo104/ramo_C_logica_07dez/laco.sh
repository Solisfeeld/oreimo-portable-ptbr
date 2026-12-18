S=$1; N=$2
cd /home/mike/Documentos/Oreimo
for k in $(seq 1 $N); do r=$(python3 ferramentas/ppsspp/cmd.py $S 'req cpu.status {}' | tail -1)
 if echo "$r" | grep -q '"stepping": true'; then
  python3 ferramentas/ppsspp/cmd.py $S 'req cpu.getAllRegs {}' >/dev/null
  R=$(python3 /tmp/claude-1000/s/122299682802/scratchpad/regs.py $(ls $S/cmd/*.json | tail -1))
  FP=$(echo "$R" | python3 -c "import sys,ast; print(ast.literal_eval(sys.stdin.read())['fp'])")
  A0=$(echo "$R" | python3 -c "import sys,ast; print(ast.literal_eval(sys.stdin.read())['a0'])")
  X=$(python3 ferramentas/ppsspp/cmd.py $S "read $FP 0x20" "read $A0 0x50" | sed 's/.*-> //' | tr '\n' ' ')
  T=$(echo "$r" | sed 's/.*"ticks": \([0-9]*\).*/\1/')
  echo "$T $(echo "$R" | python3 -c "import sys,ast; d=ast.literal_eval(sys.stdin.read()); print({k:d[k] for k in ('pc','ra','v0','a0','a1','s0','fp')})") fp20=$X" >> $S/paradas.txt
  python3 ferramentas/ppsspp/cmd.py $S 'resume' >/dev/null
 else python3 ferramentas/ppsspp/cmd.py $S 'press circle 4' 'wait 1.5' >/dev/null; fi
done
