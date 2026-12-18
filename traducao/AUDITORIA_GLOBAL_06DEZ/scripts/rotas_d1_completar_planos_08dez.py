#!/usr/bin/env python3
"""Completa os planos do piloto do D1 (planos_piloto/d1_*.json) com o mapa de vídeos e o endereço da cena (08/12/2026).

Uso: python3 rotas_d1_completar_planos_08dez.py CENA_ADDR|- [PLANOS...]
  CENA_ADDR  endereço (hex) do índice da cena na memória do D1, conferido no jogo antes (ver ROTAS_08DEZ/LEIA-ME.md §6);
             "-" mantém o endereço que o plano já tem (serve também para planos do D2)
  PLANOS     padrão: todos os planos_piloto/d1_[0-9]*.json

Os planos do D1 foram gerados antes de o piloto esperar vídeos e sem o endereço da cena. Este script acrescenta:
  videos       {cena: [blocos 706]} lidos do OBJ PT da ISO indicada no próprio plano ("indices": "PT <iso>")
  videos_fala  {cena: [falas de onde se chega a um 706 sem outra fala]} (rotas_plano_piloto_08dez.falas_antes_de_video)
  cena_addr    o endereço dado
Nada mais muda (ações, índices, prazos). Cada plano é regravado por arquivo temporário + troca.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(ROOT / "ferramentas"))
import rotas_estatico_08dez as R  # noqa: E402  (decodificar, script_names, osc)
import isofs  # noqa: E402
import rotas_plano_piloto_08dez as P  # noqa: E402

PASTA = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/planos_piloto"


def main():
    ca = sys.argv[1]
    if ca != "-":
        int(ca, 16)
    planos = [Path(x) for x in sys.argv[2:]] or sorted(PASTA.glob("d1_[0-9]*.json"))
    cache = {}
    for f in planos:
        pl = json.loads(f.read_text(encoding="utf-8"))
        ind = pl.get("indices", "")
        if not ind.startswith("PT "):
            sys.exit(f"{f.name}: plano sem índices PT ({ind!r})")
        iso = ind[3:]
        if iso not in cache:
            rp = R.osc.ResDat(isofs.read_file(str(ROOT / iso), "/PSP_GAME/INSDIR/RES.DAT"))
            nomes = R.script_names(isofs.read_file(str(ROOT / iso), "/PSP_GAME/USRDIR/first.dat"))
            if nomes != pl["nomes"]:
                sys.exit(f"{f.name}: nomes do plano diferem do first.dat de {iso}")
            cenas = R.decodificar(rp, nomes)
            cache[iso] = ({c: [i for i, (t, _) in enumerate(bl) if t == 706] for c, bl in cenas.items() if any(t == 706 for t, _ in bl)},
                          {c: v for c, bl in cenas.items() if (v := P.falas_antes_de_video(bl))})
        pl["videos"], pl["videos_fala"] = cache[iso]
        if ca != "-":
            pl["cena_addr"] = ca
        tmp = f.with_suffix(".tmp")
        tmp.write_text(json.dumps(pl, ensure_ascii=False, indent=1), encoding="utf-8")
        tmp.replace(f)
        print(f.name, "videos em", len(pl["videos"]), "cenas;", sum(map(len, pl["videos_fala"].values())), "falas antes de vídeo; cena_addr",
              pl.get("cena_addr"))


if __name__ == "__main__":
    main()
