#!/usr/bin/env python3
"""Fase 13 (cópia do analisador da Fase 12, inalterado; alvos = falas alteradas na candidata) (somente leitura): resume uma execução do PPSSPP (testes/inspecao_f12/execucoes/<NOME>/relatorio.json).

Para cada execução: trilha do oráculo por cena (blocos na ordem em que apareceram), escolhas de Record, réplicas, trocas de
cena, ícone de Record medido em cada caixa capturada e, para cada alvo (evidencias/alvos.json) presente na execução, a
conferência métrica de cada caixa (medir_caixa.py) na captura estável (c/) e no último quadro antes de avançar (u/).
Não imprime o texto das falas. Saída: evidencias/execucoes/<NOME>.json
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/disco2/auditoria_pre_integracao/FASE12_VALIDACAO_ISO_COMPLETA/scripts")
import medir_caixa as M  # noqa: E402

F12 = AQUI.parent
EXE = Path("/home/mike/Documentos/Oreimo/testes/inspecao_f13/execucoes")


def analisar(nome):
    d = EXE / nome
    rep = json.loads((d / "relatorio.json").read_text(encoding="utf-8"))
    alvos = json.loads((F12 / "evidencias/alvos_f13.json").read_text(encoding="utf-8"))
    trilha = {}
    for t in rep["trilha"]:
        trilha.setdefault(t["cena"], []).append(t["bloco"])
    caixas = {(c["cena"], c["bloco"]): c for c in rep["caixas"]}
    ultimos = {}
    for f in sorted((d / "u").glob("*.png")):
        partes = f.stem.split("_b")
        cena = partes[0].split("_", 1)[1]
        ultimos[(cena, int(partes[1]))] = f
    # placa do nome: recorte da região do nome (claros > 200) de cada caixa capturada, por locutor do OBJ
    import numpy as np
    from PIL import Image
    placas = []
    for c in rep["caixas"]:
        if not c.get("texto"):
            continue
        loc, _ = M.osc.split_speaker(c["texto"])
        im = np.array(Image.open(d / "c" / c["captura"]).convert("RGB")).astype(int)
        placas.append((c["cena"], c["bloco"], loc, M.placa(im)))

    def conferir_placa(cena, bloco, loc, excluir=()):
        alvo = next((p for p in placas if p[0] == cena and p[1] == bloco), None)
        if alvo is None:
            return None
        dif = [(int((alvo[3] != p[3]).sum()), p[2], p[1]) for p in placas if p[0] == cena and p[1] != bloco
               and not (p[0] == cena and p[1] in excluir)]
        mesmo = [x for x in dif if x[1] == loc]
        outro = [x for x in dif if x[1] != loc]
        dm = min(mesmo, key=lambda x: x[0])[0] if mesmo else None
        do = min(outro, key=lambda x: x[0])[0] if outro else None
        par = [int((alvo[3] != p[3]).sum()) for p in placas if p[0] == cena and p[1] in excluir and p[1] != bloco]
        return {"locutor_obj": loc, "dif_outra_caixa_da_mesma_fala": par[0] if par else None, "pixels_nome": int(alvo[3].sum()), "dif_min_mesmo_locutor": dm,
                "bloco_mais_parecido_mesmo_locutor": min(mesmo, key=lambda x: x[0])[2] if mesmo else None, "dif_min_outro_locutor": do,
                "confere": dm is not None and (do is None or dm < do) and dm <= 40}
    res_alvos = []
    for a in alvos:
        if a["cena"] not in trilha:
            continue
        r = {"cena": a["cena"], "idx_jp": a["idx_jp"], "tipo": a["tipo"], "blocos": a["blocos_emitidos"], "caixas": []}
        for b in a["blocos_emitidos"]:
            vista = b in trilha[a["cena"]]
            c = caixas.get((a["cena"], b))
            e = {"bloco": b, "na_trilha": vista, "capturada": bool(c)}
            if c:
                e["captura"] = f"c/{c['captura']}"
                e["estavel"] = c["estavel"]
                e["medida"] = M.medir(d / "c" / c["captura"], c["texto"])
                e["placa"] = conferir_placa(a["cena"], b, e["medida"]["locutor"], a["blocos_emitidos"])
            texto = c["texto"] if c else next((t["texto"] for t in rep["trilha"] if t["cena"] == a["cena"] and t["bloco"] == b
                                                and t.get("texto")), None)
            if (a["cena"], b) in ultimos and texto:
                e["ultimo_quadro"] = f"u/{ultimos[(a['cena'], b)].name}"
                e["medida_ultimo_quadro"] = M.medir(ultimos[(a["cena"], b)], texto)
                if not c:
                    # sem captura estável (Conversa a Dois: fundo animado e avanço automático): candidatos = último quadro
                    # (u/), quadro ~1,2 s antes da troca (p/) e quadros a 2,5/5/7,5 s (m/); vale o primeiro com a caixa
                    # completa pela métrica; se nenhum, o último quadro
                    cands = [ultimos[(a["cena"], b)]] + sorted((d / "p").glob(f"*_{a['cena']}_b{b:04d}.png")) + \
                        sorted((d / "m").glob(f"{a['cena']}_b{b:04d}_*.png"))
                    esc = None
                    for f in cands:
                        mm = M.medir(f, texto)
                        if mm["ok"]:
                            esc = (f, mm)
                            break
                    f, mm = esc or (ultimos[(a["cena"], b)], e["medida_ultimo_quadro"])
                    e["capturada"] = True
                    e["captura"] = str(f.relative_to(d))
                    e["estavel"] = False
                    e["medida"] = mm
                    e["placa"] = None
            if c and texto and not e["medida"]["ok"]:
                # Fase 13: a leitura do framebuffer pode pegar o quadro no meio do desenho (texto cortado que alterna com o
                # texto completo sem nenhum botão apertado). Vale o primeiro quadro da MESMA fala com a caixa completa.
                cands = ([ultimos[(a["cena"], b)]] if (a["cena"], b) in ultimos else []) + \
                    sorted((d / "p").glob(f"*_{a['cena']}_b{b:04d}.png")) + sorted((d / "m").glob(f"{a['cena']}_b{b:04d}_*.png"))
                for f in cands:
                    mm = M.medir(f, texto)
                    if mm["ok"]:
                        e["captura_estavel_incompleta"] = {"captura": e["captura"], "medida": e["medida"]}
                        e["captura"], e["medida"] = str(f.relative_to(d)), mm
                        break
            r["caixas"].append(e)
        res_alvos.append(r)
    out = {"execucao": nome, "iso_sha256": (d / "iso.sha256").read_text().strip(), "fim": rep.get("fim"),
           "duracao_s": rep.get("duracao_s"), "inicializacao": rep.get("inicializacao"),
           "cartoes": (d / "cartoes.txt").read_text(encoding="utf-8").splitlines(),
           "trocas_de_cena": rep.get("trocas_de_cena"), "escolhas": rep.get("escolhas"),
           "replicas": rep.get("replicas_feitas", rep.get("replicas")), "trilha": trilha,
           "icones": [{k: v for k, v in i.items()} for i in rep.get("icones", [])], "alvos": res_alvos}
    (F12 / "evidencias/execucoes").mkdir(parents=True, exist_ok=True)
    (F12 / "evidencias/execucoes" / f"{nome}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                                                encoding="utf-8")
    return out


if __name__ == "__main__":
    for n in sys.argv[1:]:
        o = analisar(n)
        print(n, "| fim:", o["fim"], "| escolhas:", o["escolhas"], "| réplicas:", o["replicas"], "| trocas:", o["trocas_de_cena"])
        for c, bl in o["trilha"].items():
            print("  trilha", c, bl)
        for i in o["icones"]:
            if i.get("janela_1301") is not None or i["esq"] or i["dir"]:
                print("  ícone", i)
        for a in o["alvos"]:
            for e in a["caixas"]:
                m = e.get("medida", {})
                print("  alvo", a["cena"], a["idx_jp"], a["tipo"], "bloco", e["bloco"], "trilha", e["na_trilha"], "cap",
                      e["capturada"], "OK" if m.get("ok") else "FALHA" if m else "-",
                      [(l.get("desvio_px"), l.get("espacos_alinhados"), l.get("espacos_previstos"), l.get("x_fim"),
                        l.get("erro")) for l in m.get("linhas", [])],
                      "u:", e.get("medida_ultimo_quadro", {}).get("ok"), "placa:", e.get("placa"))
