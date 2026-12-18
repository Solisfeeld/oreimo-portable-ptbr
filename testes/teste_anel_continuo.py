#!/usr/bin/env python3
"""Regressão (01/12): o anel colorido do texto PT fora do balão não pode ter o NÚCLEO escurecido (degradê) — ver
IF/scripts/auditar_anel_escurecido_01dez.py (critério: α ≥ 240, matiz da borda, brilho < 85 % do núcleo do JP).
 A. cadeia atual (ferramentas/tukkomi.py + conversão verde→laranja do D2) em balões D2 e D1 que tinham o defeito → 0 px;
 B. sensibilidade: o mesmo com OREIMO_ANEL_LEGADO=1 tem de acusar o defeito (> 0 px) em CKUR_0016TA;
 C. balões image_tukkomi do D2 no manifesto vigente da A3 (PADRAO) → 0 px.
Só lê; saídas temporárias em diretório temporário. Uso: build/venv/bin/python testes/teste_anel_continuo.py"""
import os, re, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parents[1]
IFS = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts"
PY = str(R / "build/venv/bin/python")

GERA = r'''
import sys, numpy as np
from pathlib import Path
from PIL import Image
R = Path(sys.argv[1]); out = Path(sys.argv[2])
sys.path.insert(0, str(R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts")); sys.path.insert(0, str(R / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts"))
import auditar_anel_escurecido_01dez as Q
import baloes_reservados_d2_29nov as BR   # D2: ferramentas/tukkomi.py com os moldes e JP do D2
import anel_continuo_baloes_01dez as K
import corrigir_anel_baloes_d2 as AN
tk = BR.tukkomi; lar = AN.curva(); total = 0
for n in sys.argv[3:]:
    jp = tk.png_jp(n); base, _ = tk.limpar(jp); im = np.array(tk.desenhar_linha(base, K.texto_de(n), jp))
    j = np.array(jp); c = im[..., :3].astype(float)
    verde = (c[..., 1] > c[..., 0] + 8) & (c[..., 1] > c[..., 2] + 8) & (im[..., 3] > 0) & ~(im == j).all(2)
    v = c[verde]; u = v[:, 2] / 255; t = np.clip((v[:, 0] - 165 * u) / 90, 0.05, 1.2); s = np.clip(u / t, 0, 1)
    im[verde, :3] = np.clip(lar(s) * t[:, None], 0, 255).round().astype(np.uint8)
    p = out / f"{n}.png"; Image.fromarray(im).save(p); e = Q.auditar("2", n, p)["escurecidos_px"]; total += e
    print(n, e)
print("TOTAL", total)
'''
GERA_D1 = r'''
import sys
from pathlib import Path
R = Path(sys.argv[1]); out = Path(sys.argv[2])
sys.path.insert(0, str(R / "ferramentas")); sys.path.insert(0, str(R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts"))
import tukkomi as tk
import auditar_anel_escurecido_01dez as Q
linhas = {r["imagem"]: r for r in tk.carregar()}; total = 0
for n in sys.argv[3:]:
    jp = tk.png_jp(n); base, _ = tk.limpar(jp); p = out / f"{n}.png"; tk.desenhar_linha(base, linhas[n]["pt"], jp).save(p)
    e = Q.auditar("1", n, p)["escurecidos_px"]; total += e; print(n, e)
print("TOTAL", total)
'''


def rodar(codigo, nomes, legado=False):
    with tempfile.TemporaryDirectory() as td:
        env = dict(os.environ); env.pop("OREIMO_ANEL_LEGADO", None)
        if legado:
            env["OREIMO_ANEL_LEGADO"] = "1"
        r = subprocess.run([PY, "-c", codigo, str(R), td] + nomes, capture_output=True, text=True, env=env)
        m = re.search(r"TOTAL (\d+)", r.stdout)
        return (int(m.group(1)) if m else None), r.stdout + r.stderr


def main():
    falhas = 0
    D2 = ["CKUR_0016TA", "BKIR_0020TB", "GSEN_0005TA", "EMAN_0015TC"]; D1 = ["TKA0036A", "TKA0036D", "TKA0043A"]
    for nome, (cod, ns, leg, esperado) in {"A_D2_cadeia_atual": (GERA, D2, False, "zero"), "A_D1_cadeia_atual": (GERA_D1, D1, False, "zero"),
                                          "B_D2_legado_acusa": (GERA, ["CKUR_0016TA"], True, "positivo")}.items():
        t, saida = rodar(cod, ns, leg)
        ok = t is not None and ((t == 0) if esperado == "zero" else (t > 0))
        falhas += not ok; print(("OK   " if ok else "FALHA"), nome, "— escurecidos:", t, "(esperado", esperado + ")")
        if t is None:
            print(saida[-800:])
    sys.path.insert(0, str(IFS)); sys.path.insert(0, str(R / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3"))
    import auditar_anel_escurecido_01dez as Q
    import sobrepor_manifesto as S
    man = S.MANIFESTOS[S.PADRAO][0]; tot = 0; n = 0; ruins = []
    for l in man.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] == "2" and "image_tukkomi/" in c[3]:
            e = Q.auditar("2", c[1].replace(".gim", ""), Path(c[5])).get("escurecidos_px", 0); n += 1; tot += e
            if e:
                ruins.append(f"{c[1]}:{e}")
    ok = tot == 0; falhas += not ok
    print(("OK   " if ok else "FALHA"), f"C_manifesto_{S.PADRAO}_D2 — {n} balões, escurecidos: {tot}", " ".join(ruins))
    print("resultado:", "OK" if not falhas else f"{falhas} FALHA(S)"); sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
