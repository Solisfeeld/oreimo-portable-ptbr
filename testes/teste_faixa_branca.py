#!/usr/bin/env python3
"""Regressão (01/12): faixa branca sob o texto dos balões do D2 (quantização P8 antes do ajuste do degradê).
 A. OREIMO_FAIXA_LEGADA=1: a cadeia final reproduz byte a byte as 9 saídas de 29/11 (final/<NOME>_v1.png);
 B. cadeia corrigida (padrão): nenhuma saída com a faixa (d16 = 0 contra o alfa correto) e a legada acusa (d16 > 0);
 C. CKUR_0016TB da cadeia corrigida = V2 aprovada (22NOV_ad) + etapas 6 a 8, pixel a pixel;
 D. (informativo) balões do D2 no manifesto vigente da A3 ainda com a faixa.
Saídas temporárias em diretório temporário. Uso: build/venv/bin/python testes/teste_faixa_branca.py"""
import os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[1]; IFS = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts"
sys.path.insert(0, str(IFS)); sys.path.insert(0, str(R / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3"))
import faixa_branca_baloes_01dez as K  # noqa: E402
import auditar_faixa_branca_01dez as AF  # noqa: E402
FINAL = IFS / "baloes_reservados_d2_final_29nov.py"


def rodar(saida, legada):
    env = dict(os.environ, OREIMO_SAIDA_FINAL=str(saida)); env.pop("OREIMO_FAIXA_LEGADA", None)
    if legada:
        env["OREIMO_FAIXA_LEGADA"] = "1"
    r = subprocess.run([sys.executable, str(FINAL)], capture_output=True, text=True, env=env)
    assert r.returncode == 0, r.stderr[-1500:]


def d16(nome, p):
    a = np.array(Image.open(p).convert("RGBA")).astype(int); inter = np.array(Image.open(K.inter_de(nome)).convert("RGBA")).astype(int)
    out, zona = K.aplicar(nome, a, inter); return AF.medir(a[..., 3], out[..., 3], zona)["d16"]


def main():
    falhas = 0; nomes = sorted(p.name[:-7] for p in (K.RES / "final").glob("*_v1.png"))
    with tempfile.TemporaryDirectory() as td:
        leg, novo = Path(td) / "leg", Path(td) / "novo"; leg.mkdir(); novo.mkdir()
        rodar(leg, True); rodar(novo, False)
        igual = all(np.array_equal(np.array(Image.open(leg / f"{n}_v1.png")), np.array(Image.open(K.RES / f"final/{n}_v1.png"))) for n in nomes)
        falhas += not igual; print("OK   " if igual else "FALHA", f"A_legado_reproduz_29nov ({len(nomes)} balões)")
        dn = {n: d16(n, novo / f"{n}.png") for n in nomes}; dl = {n: d16(n, leg / f"{n}_v1.png") for n in nomes}
        ok = all(v == 0 for v in dn.values()) and all(v > 0 for v in dl.values()); falhas += not ok
        print("OK   " if ok else "FALHA", "B_cadeia_corrigida_sem_faixa — d16 novo:", sum(dn.values()), "| legado:", sum(dl.values()))
        import fundo_bordas_baloes_01dez as FD                       # 01/12: a cadeia tem também a etapa 6 (fio no miolo)
        v2 = np.array(Image.open(K.OUT / "CKUR_0016TB_v2.png").convert("RGBA")).astype(int); esperado = FD.aplicar("CKUR_0016TB", v2)[0]
        import residuo_verde_baloes_01dez as RV, corrigir_anel_baloes_d2 as AN   # 01/12: etapa 7 (resíduo verde)
        jp = np.array(Image.open(K.R / "build/imagens/disco2/jp/image_tukkomi__CKUR_0016TB.gim.png").convert("RGBA"))
        inter = np.array(Image.open(K.inter_de("CKUR_0016TB")).convert("RGBA"))
        limpo = np.array(K.BR.tukkomi.limpar(K.BR.tukkomi.png_jp("CKUR_0016TB"))[0])
        esperado = RV.aplicar(esperado.astype(np.uint8), inter, jp, AN.curva(), FD.area_texto("CKUR_0016TB")[0], limpo)[0].astype(int)
        import acabamento_cadeia_01dez as AB                          # 01/12: etapa 8 (acabamento do contorno)
        esperado = AB.aplicar("CKUR_0016TB", esperado, inter, jp).astype(int)
        ok = np.array_equal(np.array(Image.open(novo / "CKUR_0016TB.png").convert("RGBA")).astype(int), esperado); falhas += not ok
        print("OK   " if ok else "FALHA", "C_CKUR_0016TB_cadeia = V2 aprovada (+ etapas 6 a 8)")
    import sobrepor_manifesto as S
    resto = []
    for l in S.MANIFESTOS[S.PADRAO][0].read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] == "2" and "image_tukkomi/" in c[3]:
            n = c[1][:-4]
            try:
                if d16(n, Path(c[5])) > 0 and AF.medir is not None:
                    a = np.array(Image.open(c[5]).convert("RGBA")).astype(int); inter = np.array(Image.open(K.inter_de(n)).convert("RGBA")).astype(int)
                    out, zona = K.aplicar(n, a, inter); m = AF.medir(a[..., 3], out[..., 3], zona)
                    if m["d16"] >= 40 and m["degrau_colunas"] >= 5:
                        resto.append(n)
            except ValueError:
                pass
    print("INFO ", f"D_manifesto_{S.PADRAO}: {len(resto)} balões D2 ainda com a faixa (correções = candidatas até a avaliação)")
    print("resultado:", "OK" if not falhas else f"{falhas} FALHA(S)"); sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
