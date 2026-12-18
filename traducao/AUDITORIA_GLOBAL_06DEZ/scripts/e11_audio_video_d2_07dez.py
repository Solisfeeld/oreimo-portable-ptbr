#!/usr/bin/env python3
"""(SÓ LEITURA, 07/12/2026) E11 — conferência de áudio e vídeo PRÓPRIA DO D2 (lacuna registrada no E11 §4).

Compara uma ISO PT do D2 com a ISO JP original do D2:
  V1 todo .awb de USRDIR idêntico ao JP;
  V2 todo .pmf de USRDIR idêntico ao JP ou, se diferente (vídeo com legenda), o áudio idêntico ao JP pack a pack;
  V3 todo HCA interno do RES.DAT idêntico ao JP (mesmo caminho e mesma contagem);
  V4 a lista de arquivos de USRDIR igual à do JP (fora RES.DAT/first.dat/envpsp, que mudam de propósito, só por conteúdo).
Uso: e11_audio_video_d2_07dez.py ISO_PT [SAIDA.txt]"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
sys.path.insert(0, str(ROOT / "testes"))
import isofs  # noqa: E402
import video_pmf  # noqa: E402
import verificar_recursos_finais as v  # noqa: E402

JP = ROOT / "Ore no Imouto (Japan) Disc 2" / "Ore no Imouto (Japan) Disc 2.iso"


def nomes(iso):
    return {e.path for e in isofs.entries(str(iso)) if not getattr(e, "is_dir", False)}


def main():
    iso = Path(sys.argv[1])
    linhas, falhas = [], 0

    def check(ok, msg):
        nonlocal falhas
        falhas += 0 if ok else 1
        linhas.append(("[OK ] " if ok else "[ERR] ") + msg)
        print(linhas[-1], flush=True)

    lp, lj = nomes(iso), nomes(JP)
    usr = lambda s: sorted(x for x in s if "/USRDIR/" in str(x).upper())
    check(usr(lp) == usr(lj), f"V4 mesma lista de arquivos em USRDIR ({len(usr(lp))})")
    for nome in usr(lj):
        n = str(nome)
        if n.lower().endswith(".awb"):
            check(isofs.read_file(str(iso), n) == isofs.read_file(str(JP), n), f"V1 {n} idêntico ao JP")
        elif n.lower().endswith(".pmf"):
            a, j = isofs.read_file(str(iso), n), isofs.read_file(str(JP), n)
            if a == j:
                check(True, f"V2 {n} idêntico ao JP")
            else:
                pa, pj = ([b for _t, b, _d in video_pmf.audio_packs(video_pmf.ler(x))] for x in (a, j))
                check(pa == pj and len(pa) > 0, f"V2 {n} diferente (vídeo legendado); áudio idêntico ao JP pack a pack ({len(pa)} packs)")
    pt, jp = (v.folhas(isofs.read_file(str(i), v.RES)) for i in (iso, JP))
    hp = {c for c, b in pt.items() if b[:4] == b"HCA\0"}
    hj = {c for c, b in jp.items() if b[:4] == b"HCA\0"}
    check(hp == hj and all(pt[c] == jp[c] for c in hj), f"V3 HCA internos do RES.DAT idênticos ao JP ({len(hj)} no JP, {len(hp)} na PT)")
    linhas.append(f"TOTAL: {len(linhas) - falhas} OK, {falhas} falha(s)")
    print(linhas[-1])
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(f"ISO: {iso}\nJP: {JP}\n" + "\n".join(linhas) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
