#!/usr/bin/env python3
"""E11 (07/12/2026) — evidência estática de que as escolhas e os saltos do PT levam aos mesmos destinos do JP, e de que os finais
são alcançáveis no grafo de cenas. Só leitura: não altera ISOs, cenas, manifesto nem o verificador histórico.

Para cada ISO PT (contra o JP do mesmo disco, extraído em build/extraido/discoN_jp):
  * por cena: `conferir_cena` do verificador histórico (testes/verificar_recursos_finais.py, sem mudança): mesma sequência de blocos
    (fora as caixas de continuação), mesmos ids de voz e TODOS os índices de salto/janela/opção de Record apontando para o bloco
    equivalente ao do JP;
  * a lista de nomes de cena (first.dat text/scriptname.txt) igual à do JP (os 703 apontam por índice nela);
  * grafo de cenas pelos 703, calculado separadamente no JP e no PT, e comparado aresta por aresta;
  * alcançabilidade a partir do início do disco (D1 AKYO_0000A, D2 _AKYO_0000A), sem passar pelo AASTARTPOINT (menu de depuração
    que aponta para todas as cenas). Alcançável no grafo ≠ garantido em jogo: as condições (flags, Records, escolhas) não entram.
Uso: python3 e11_grafo_cenas_07dez.py SAIDA_DIR rotulo=disco:ISO ...
"""
import struct
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "testes"))
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402
from fluxo import script_names  # noqa: E402
from verificar_recursos_finais import conferir_cena  # noqa: E402

INICIO = {1: "AKYO_0000A", 2: "_AKYO_0000A"}


def grafo(rd, nomes):
    g = {}
    for sc in rd.scene_names():
        o = osc.parse_obj(rd.obj(sc))
        g[sc] = [nomes[n] if n < len(nomes) else f"?{n}" for b in o.blocks if b.type == 703
                 for n in [struct.unpack_from("<I", b.raw, 6)[0]]]
    return g


def alcance(g, ini):
    vis, fila = {ini}, deque([ini])
    while fila:
        for d in g.get(fila.popleft(), []):
            if d not in vis and "AASTARTPOINT" not in d:
                vis.add(d)
                fila.append(d)
    return vis


def main():
    saida = Path(sys.argv[1]); saida.mkdir(parents=True, exist_ok=True)
    resumo = []
    for arg in sys.argv[2:]:
        rot, resto = arg.split("=", 1)
        disco, iso = resto.split(":", 1)
        disco = int(disco)
        ext = ROOT / "build" / "extraido" / f"disco{disco}_jp"
        rj = osc.ResDat.load(ext / "RES.DAT")
        rp = osc.ResDat(isofs.read_file(iso, "/PSP_GAME/INSDIR/RES.DAT"))
        nj = script_names((ext / "first.dat").read_bytes())
        np_ = script_names(isofs.read_file(iso, "/PSP_GAME/USRDIR/first.dat"))
        gj, gp = grafo(rj, nj), grafo(rp, np_)
        vis = alcance(gj, INICIO[disco])
        cenas = rj.scene_names()
        finais = [c for c in cenas if c.rstrip().endswith("E")]
        linhas, n_err, n_cx = [], 0, 0
        for c in cenas:
            if c not in rp.scene_names():
                erros, ins = ["cena ausente no PT"], 0
            else:
                erros, ins, _v = conferir_cena(rp.obj(c), rj.obj(c))
            n_err += bool(erros); n_cx += ins
            linhas.append(f"{c}\t{'ERRO: ' + erros[0] if erros else 'OK'}\t{ins}\t{'sim' if gj.get(c) == gp.get(c) else 'NAO'}\t"
                          f"{'sim' if c in vis else 'nao'}\t{'sim' if c in finais else ''}\t{' '.join(gj.get(c, []))}")
        (saida / f"E11_GRAFO_{rot}.tsv").write_text(
            "cena\tC1_saltos_opcoes_vozes\tcaixas_continuacao\tarestas_703_PT_iguais_JP\talcancavel_do_inicio\tfinal\tdestinos_703_JP\n"
            + "\n".join(linhas) + "\n", encoding="utf-8")
        nao_alc = [c for c in cenas if c not in vis and "AASTARTPOINT" not in c]
        r = (f"{rot} (disco {disco}, {Path(iso).name}): {len(cenas)} cenas; nomes de cena PT = JP: {nj == np_}; "
             f"cenas com erro no C1: {n_err}; caixas de continuação: {n_cx}; grafo 703 PT = JP: {gj == gp}; "
             f"finais: {len(finais)}, alcançáveis do início: {sum(c in vis for c in finais)}; "
             f"cenas não alcançáveis do início (fora o AASTARTPOINT): {len(nao_alc)} {nao_alc[:12]}")
        if n_err:
            r += " | erros: " + "; ".join(l.split('\t')[0] + ' ' + l.split('\t')[1] for l in linhas if '\tERRO' in l)[:600]
        print(r, flush=True)
        resumo.append(r)
    (saida / "E11_GRAFO_RESUMO.txt").write_text("\n".join(resumo) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
