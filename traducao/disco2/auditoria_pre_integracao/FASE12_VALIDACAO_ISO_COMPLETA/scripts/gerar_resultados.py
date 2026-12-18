#!/usr/bin/env python3
"""Fase 12: gera as tabelas de resultado a partir das execuções analisadas (evidencias/execucoes/*.json), dos alvos
(evidencias/alvos.json) e dos casos (casos_records.py). Copia as capturas dos alvos para capturas/ e monta folhas de contato.
Somente leitura fora da pasta da Fase 12. Não grava texto de fala em nenhuma tabela."""
import csv
import json
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
F12 = AQUI.parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402
import medir_caixa as M  # noqa: E402
from casos_records import CASOS, CAMPOS  # noqa: E402

EXE = Path("/home/mike/Documentos/Oreimo/testes/inspecao_f12/execucoes")
ISO = "/home/mike/Documentos/Oreimo/build/fase11/raiz/build/iso_teste/F11_ensaio_importacao.iso"
EV = F12 / "evidencias/execucoes"
# desempates: linhas cujo fim ficou fora da tolerância métrica com todos os espaços alinhados. Conferência visual de um
# RECORTE MÍNIMO (só a(s) última(s) palavra(s) da linha, ampliado), sem ler a fala: a palavra prevista aparece inteira.
DESEMPATE = {
    ("_FAYA_0027A", 52): "bloco 53, linha 1: fim −2,7 px; recorte da última palavra (5 letras) conferido visualmente: inteira "
                         "(o desvio vem da tinta do glifo final)",
    ("_GSEN_0015A", 11): "bloco 11, linha 1: fim −3,2 px; recorte da última palavra (5 letras) conferido visualmente: inteira; "
                         "a mesma palavra em outra captura tem a mesma largura de tinta (34 × 33 px)",
    ("_GSEN_0009T", 183): "bloco 186, linha 1: fim −5,8 px, igual em 3 execuções (sistemático); termina em sigla de 2 maiúsculas; "
                          "recorte das 2 últimas palavras conferido visualmente: inteiras (o avanço tabelado do 'L' é maior que "
                          "a tinta). Sem captura estável (Conversa a Dois): medido no último quadro",
}


def execs():
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(EV.glob("*.json"))}


def primeira_passagem(bl):
    """trilha até o primeiro retorno (troca de cena não reconhecida pelo roteiro)"""
    out = []
    for b in bl:
        if out and b + 3 < out[-1]:
            break
        out.append(b)
    return out


def subseq(esp, tr):
    it = iter(tr)
    return all(any(x == y for y in it) for x in esp)


def escrever(nome, cab, linhas):
    with open(F12 / nome, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cab)
        w.writerows(linhas)


def records(E):
    cab = ["id", "cena", "bloco_emitido", "bloco_jp", "tipo", "caso", "execucao", "acao_no_jogo", "trilha_observada",
           "icone_por_fala_da_janela", "troca_de_cena", "esperado_pela_JP", "resultado", "observacoes"]
    rows = []
    for c in CASOS:
        ex = next((n for n in c["execucoes"] if n in E), None)
        if ex is None:
            rows.append([c["id"], c["cena"], c["bloco"], c["jp"], c["tipo"], c["caso"], "—", "—", "—", "—", "—",
                         c["esperado_jp"], "NÃO EXECUTADO", "execução não realizada ou sem relatório"])
            continue
        d = E[ex]
        cena = c["cena"].split()[0]
        tr_all = d["trilha"].get(cena, [])
        tr = tr_all if d["trocas_de_cena"] else primeira_passagem(tr_all)
        ok_esp = subseq(c["esperado"], tr)
        ok_proib = not [b for b in c["proibido"] if b in tr]
        troca = [t for t in d["trocas_de_cena"] if t["de"] == cena]
        ok_troca = ("troca" not in c) or any(t["para"] == c["troca"] for t in troca)
        esc = [e for e in d["escolhas"] if e["cena"] == cena]
        ok_esc = True
        if "escolha_em" in c:
            ok_esc = any(e["bloco_da_escolha"] == c["escolha_em"] for e in esc)
        esc_bl = {(e["bloco_1301"]): e["bloco_da_escolha"] for e in esc}
        ico = []
        for i in d["icones"]:
            if i["cena"] != cena or i.get("janela_1301") is None:
                continue
            depois = i["janela_1301"] in esc_bl and i["bloco"] > esc_bl[i["janela_1301"]]
            v = "SIM" if i["esq"] >= 200 else ("usado" if i["esq"] else "não")
            ico.append(f"{i['bloco']}:{'(já escolhido) ' if depois else ''}{v}")
        bl_jan = [i["bloco"] for i in d["icones"] if i["cena"] == cena and i.get("janela_1301") is not None]
        acao = "; ".join([f"escolha ({e['lado']}) na fala @{e['bloco_da_escolha']}" for e in esc] +
                         [f"□ na réplica 1400@{r['bloco_1400']} (oráculo {r['antes']})" for r in (d["replicas"] or [])
                          if r["cena"] == cena]) or "nenhuma escolha/réplica (○ apenas)"
        lo = min(c["esperado"] + bl_jan) - 3
        janela = [b for b in tr if lo <= b <= c["esperado"][-1] + 3]
        res = "OK" if (ok_esp and ok_proib and ok_troca and ok_esc and d["fim"] == "ate") else "FALHA"
        obs = []
        if not ok_esp:
            obs.append(f"esperado {c['esperado']} não visto em ordem")
        if not ok_proib:
            obs.append("bloco proibido na trilha")
        if not ok_troca:
            obs.append(f"troca para {c.get('troca')} não reconhecida")
        if not ok_esc:
            obs.append("escolha não feita na fala prevista")
        if d["fim"] != "ate":
            obs.append(f"fim da execução: {d['fim']}")
        rows.append([c["id"], c["cena"], c["bloco"], c["jp"], c["tipo"], c["caso"], ex, acao,
                     " ".join(map(str, janela)), " ".join(ico) or "—",
                     "; ".join(f"{t['de']}@{t['ultimo_bloco']} → {t['para']}" for t in troca) or "—",
                     c["esperado_jp"], res, "; ".join(obs) or "—"])
    # campos remapeados (ALTERACOES_ESTRUTURAIS.tsv): procura a passagem em todas as execuções na ISO de ensaio
    for cid, cena, campo, prova, nota in CAMPOS:
        achou = None
        for n, d in E.items():
            if not n.startswith("f11__"):
                continue
            tr = d["trilha"].get(cena, [])
            tr = tr if d["trocas_de_cena"] else primeira_passagem(tr)
            if prova[0] == "par":
                ok = any(a == prova[1] and b == prova[2] for a, b in zip(tr, tr[1:]))
                if ok and cid == "C02":   # a contagem 5 só se prova com a escolha feita na 5ª fala (@83)
                    ok = any(e["cena"] == cena and e["bloco_da_escolha"] == 83 for e in d["escolhas"])
            elif prova[0] == "fim":   # última fala da cena antes da troca (o roteiro não tinha a cena seguinte na cadeia)
                tr1 = primeira_passagem(d["trilha"].get(cena, []))
                ok = bool(tr1) and tr1[-1] == prova[1] and len(tr1) < len(d["trilha"].get(cena, [])) and 340 not in tr1
            else:
                ok = any(t["de"] == cena and t["ultimo_bloco"] == prova[1] and t["para"] == prova[2]
                         for t in d["trocas_de_cena"])
            if ok:
                achou = n
                break
        obs = ("passagem observada: " + (f"{prova[1]} → {prova[2]}" if prova[0] == "par" else
                                          f"{cena}@{prova[1]} → troca de cena (oráculo volta ao início; 340/341 ausentes)" if prova[0] == "fim"
                                          else f"{cena}@{prova[1]} → {prova[2]}")) \
            if achou else "passagem não observada nas execuções (estado de jogo não alcançado)"
        rows.append([cid, cena, campo.split()[0], "—", "campo remapeado (Fase 11)", f"{campo}: {nota}", achou or "—", "—",
                     "—", "—", "—", "estrutura JP mapeada (oráculo da Fase 11: SIM)",
                     ("OK" if achou else "NÃO EXERCITADO") if cid != "C10" or not achou else "OK (ramo não distinguível)",
                     obs])
    # parada observada no fim da rota (o roteiro não tinha _GSEN_0028A na cadeia: os blocos dela aparecem com o nome da cena
    # anterior). Mede-se o tempo com o oráculo na última fala (@288 da _GSEN_0028A, antes do 1300@289, do fade branco e dos
    # vídeos 706@309/312) até o próximo movimento, na ISO de ensaio e na JP original.
    for ex, base in (("f11__GSEN_0024A_cadeia_R54_R55_ate_0027E", "ensaio (limite 120 s)"),
                     ("f11__GSEN_0024A_cadeia_R54_R55_ate_0027E_p400", "ensaio (limite 400 s)"),
                     ("jp__GSEN_0024A_JP_cadeia_R54_R55_ate_0027E", "JP original (limite 400 s)")):
        rp = EXE / ex / "relatorio.json"
        if not rp.exists():
            continue
        rep = json.loads(rp.read_text(encoding="utf-8"))
        t = [(x["t"], x["bloco"]) for x in rep["trilha"] if x["cena"] == "_GSEN_0025A"]
        volta = next(i for i in range(1, len(t)) if t[i][1] + 3 < t[i - 1][1])   # troca para a _GSEN_0028A
        k = next((i for i in range(volta, len(t)) if t[i][1] == 288), None)
        if k is None:
            continue
        espera = round(t[k + 1][0] - t[k][0], 1) if k + 1 < len(t) else None
        seguiu = k + 1 < len(t) or any(tc["de"] == "_GSEN_0025A" for tc in rep["trocas_de_cena"])
        res = ("OK (seguiu após a pausa)" if seguiu else
               f"PARADA no limite do roteiro ({rep.get('fim')})")
        rows.append(["P0" + str(sum(1 for r in rows if r[0].startswith("P")) + 1), "_GSEN_0028A (fim da rota Sena, ramo do Record 55)",
                     "@288 → 1300@289 → 500/511 (fade branco) → 706@309/312 (vídeos)", "idem (blocos idênticos ao JP)",
                     "pausa de fim de rota", f"{base}: tempo com o oráculo na última fala até o próximo bloco", ex, "○ a cada 1,5 s",
                     f"... {t[k - 1][1]} 288 → {t[k + 1][1] if k + 1 < len(t) else 'fim'}", "—",
                     "; ".join(f"{tc['de']}@{tc['ultimo_bloco']} → {tc['para']}" for tc in rep["trocas_de_cena"]) or "—",
                     "JP: a mesma pausa (tela branca + encerramento) e depois continua", res,
                     f"pausa = {espera} s" if espera is not None else f"sem movimento até o fim da execução ({rep.get('fim')})"])
    escrever("RESULTADOS_RECORDS_REPLICAS.tsv", cab, rows)
    return rows


def caixas(E, alvos, objs):
    cab = ["cena", "idx_jp", "tipo", "blocos_emitidos", "locutor_no_OBJ", "execucao", "como_alcancada", "caixas_vistas",
           "linhas_previstas_por_caixa", "linhas_com_tinta", "maior_desvio_fim_de_linha_px_sem_escala", "espacos_alinhados",
           "maior_x_da_tinta", "dentro_da_area_segura_x425", "placa_do_locutor", "continuacao_na_trilha", "resultado",
           "capturas", "leitura_humana_do_texto", "observacoes"]
    rows, copiar = [], []
    for a in alvos:
        if a["tipo"] == "escala":
            continue
        melhor = None
        for n, d in E.items():
            r = next((x for x in d["alvos"] if x["cena"] == a["cena"] and x["idx_jp"] == a["idx_jp"]), None)
            if not r:
                continue
            todas = all(e.get("capturada") for e in r["caixas"])
            okm = todas and all(e["medida"]["ok"] for e in r["caixas"])
            nota = (okm, todas, sum(e.get("capturada", False) for e in r["caixas"]))
            if melhor is None or nota > melhor[0]:
                melhor = (nota, n, d, r)
        if melhor is None:
            rows.append([a["cena"], a["idx_jp"], a["tipo"], " ".join(map(str, a["blocos_emitidos"])),
                         (a["locutor_emitido"] or ["—"])[0] or "narração", "—", "não alcançada", f"0/{a['caixas']}",
                         "/".join(map(str, a["linhas_por_caixa"])), "—", "—", "—", "—", "—", "—", "—", "NÃO CONFERIDA",
                         "—", "pendente", "—"])
            continue
        _, n, d, r = melhor
        cx = r["caixas"]
        vistas = sum(1 for e in cx if e.get("capturada"))
        med = [e["medida"] for e in cx if e.get("capturada")]
        linhas = [l for m in med for l in m["linhas"] if "desvio_px" in l]
        desv = max((abs(l["desvio_px"]) for l in linhas if not l.get("escala")), default=None)
        com_escala = [(m_i, l["linha"], l["x_fim"], l["faixa_prevista"]) for m_i, m in enumerate(med) for l in m["linhas"]
                      if l.get("escala")]
        esp_a = sum(l["espacos_alinhados"] for l in linhas)
        esp_p = sum(l["espacos_previstos"] for l in linhas)
        maxx = max((l["x_fim"] for l in linhas), default=None)
        erros = [l["erro"] for m in med for l in m["linhas"] if l.get("erro")]
        placas = [e.get("placa") or {} for e in cx if e.get("capturada")]
        # locutor: (1) placa idêntica nas caixas da mesma fala (quando há captura estável das duas); (2) nome na placa = locutor
        # do OBJ, conferido visualmente no painel capturas/painel_placas.png (recorte só da placa, sem o texto da fala)
        pares = [p.get("dif_outra_caixa_da_mesma_fala") for p in placas if p.get("dif_outra_caixa_da_mesma_fala") is not None]
        placa_ok = all(x <= 40 for x in pares)
        placa_txt = (("placas idênticas nas 2 caixas (dif. 0 px); " if pares and max(pares) == 0 else
                      "sem captura estável das 2 caixas (Conversa a Dois): " if not pares else f"dif. entre caixas {pares}; ")
                     + "nome conferido visualmente no painel_placas.png" if placa_ok else f"divergente {placas}")
        loc = (a["locutor_emitido"] or [None])[0]
        tr = d["trilha"][a["cena"]]
        ult = a["blocos_emitidos"][-1]
        o = objs[a["cena"]]
        prox_obj = next((i for i in range(ult + 1, len(o.blocks)) if o.blocks[i].type == 100), None)
        prox = tr[tr.index(ult) + 1] if ult in tr and tr.index(ult) + 1 < len(tr) else None
        seq_ok = all(b in tr for b in a["blocos_emitidos"]) and (
            tr.index(a["blocos_emitidos"][-1]) - tr.index(a["blocos_emitidos"][0]) == len(a["blocos_emitidos"]) - 1)
        cont = (f"{' → '.join(map(str, a['blocos_emitidos']))} → {prox}" +
                ("" if prox == prox_obj else f" (próxima fala na ordem do OBJ: {prox_obj}; diferença = salto/desvio do roteiro)"))
        def limite(m):   # falha só por fim de linha até 3,5 px, com todos os espaços alinhados e dentro da área segura
            return all(l.get("ok") or (l.get("desvio_px") is not None and abs(l["desvio_px"]) <= 3.5 and
                                       l["espacos_alinhados"] == l["espacos_previstos"] and l["dentro_area_segura"])
                       for l in m["linhas"] if "erro" not in l) and not any("erro" in l for l in m["linhas"])
        base_ok = vistas == len(cx) and placa_ok and seq_ok and prox is not None
        if base_ok and all(m["ok"] for m in med):
            res = "CONFERIDA (métrica + trilha)"
        elif base_ok and all(m["ok"] or limite(m) for m in med):
            res = "CONFERIDA COM RESSALVA (métrica no limite; ver observações)"
        else:
            res = "FALHA" if vistas == len(cx) else "NÃO CONFERIDA"
        obs = DESEMPATE.get((a["cena"], a["idx_jp"]), "")
        if com_escala:
            obs = (obs + "; " if obs else "") + "; ".join(
                f"caixa {a['blocos_emitidos'][mi]}, linha {ln}: tem código ｛N：｝ — fim medido {xf} px dentro da faixa "
                f"prevista {fx} (entre o modelo por palavra e o emitido); fora do 'maior desvio'" for mi, ln, xf, fx in com_escala)
        if obs and base_ok and res != "CONFERIDA (métrica + trilha)":
            res = "CONFERIDA (métrica + recorte da última palavra)"
        if any(not e.get("estavel", True) for e in cx if e.get("capturada")) and "Conversa a Dois" not in obs:
            obs = (obs + "; " if obs else "") + "Conversa a Dois: sem captura estável (fundo animado); medido no último quadro antes do avanço"
        caps = []
        for e in cx:
            if e.get("capturada"):
                dst = F12 / "capturas" / f"{a['cena']}_{a['idx_jp']}" / f"{n}__{Path(e['captura']).name}"
                copiar.append((EXE / n / e["captura"], dst))
                caps.append(str(dst.relative_to(F12)))
        rows.append([a["cena"], a["idx_jp"], a["tipo"], " ".join(map(str, a["blocos_emitidos"])), loc or "narração", n,
                     ", ".join(f"{t['de']}→{t['para']}" for t in d["trocas_de_cena"]) or "cena isolada (ISO de inspeção)",
                     f"{vistas}/{len(cx)}", "/".join(map(str, a["linhas_por_caixa"])),
                     "/".join(str(sum(1 for l in m["linhas"] if "x_fim" in l)) for m in med) + (f" ({'; '.join(erros)})" if erros else ""),
                     desv, f"{esp_a}/{esp_p}", maxx, "SIM" if maxx is not None and maxx <= M.LIMITE_DIREITO else "NÃO",
                     placa_txt, cont, res, " ".join(caps),
                     "pendente (conteúdo reservado: conferência humana pelas capturas)", obs or "—"])
    escrever("RESULTADOS_20_CAIXAS.tsv", cab, rows)
    return rows, copiar


def escala(E, alvos):
    cab = ["cena", "idx_jp", "bloco_emitido", "locutor", "codigos", "execucao", "linha", "u_construtor_emitido",
           "u_construtor_por_palavra", "x_fim_medido", "x_fim_previsto_emitido", "x_fim_previsto_por_palavra",
           "dentro_da_area_segura_x425", "tinta_alem_x425_px", "faixas_verticais_de_tinta", "folga_entre_linhas_px", "sobreposicao", "resultado",
           "captura"]
    rows, copiar = [], []
    for a in alvos:
        if a["tipo"] != "escala":
            continue
        b = a["blocos_emitidos"][0]
        achou = False
        for n, d in E.items():
            cap = next((c for c in json.loads((EXE / n / "relatorio.json").read_text(encoding="utf-8"))["caixas"]
                        if c["cena"] == a["cena"] and c["bloco"] == b), None)
            if not cap:
                continue
            achou = True
            r = M.medir_escala(EXE / n / "c" / cap["captura"], cap["texto"])
            import re
            cods = " ".join(re.findall(r"｛\d+：", cap["texto"]))
            fx = r["faixas_verticais_y"]
            folga = r["folga_minima_entre_linhas_px"]
            sob = not r["faixas_por_linha_ok"] or (folga is not None and folga < 1)
            dst = F12 / "capturas" / f"escala_{a['cena']}_{a['idx_jp']}" / f"{n}__{cap['captura']}"
            copiar.append((EXE / n / "c" / cap["captura"], dst))
            for l in r["linhas"]:
                dentro = l["x_fim"] is not None and l["x_fim"] <= M.LIMITE_DIREITO
                rows.append([a["cena"], a["idx_jp"], b, (a["locutor_emitido"] or [None])[0], cods, n, l["linha"],
                             l["u_emitido"], l["u_por_palavra"], l["x_fim"], l["previsto_emitido"],
                             l["previsto_por_palavra"], "SIM" if dentro else "NÃO", r["tinta_alem_da_area_segura_px"],
                             " ".join(f"{y0}-{y1}" for y0, y1 in fx), folga if folga is not None else "—", "SIM" if sob else "NÃO",
                             "OK" if dentro and not sob and r["tinta_alem_da_area_segura_px"] == 0 else "VERIFICAR",
                             str(dst.relative_to(F12))])
        if not achou:
            rows.append([a["cena"], a["idx_jp"], b, (a["locutor_emitido"] or [None])[0], "", "—", "", "", "", "", "", "",
                         "", "", "", "", "", "NÃO CONFERIDA", ""])
    escrever("RESULTADOS_ESCALA.tsv", cab, rows)
    return rows, copiar


def main():
    E = execs()
    alvos = json.loads((F12 / "evidencias/alvos.json").read_text(encoding="utf-8"))
    rd = osc.ResDat(isofs.read_file(ISO, "/PSP_GAME/INSDIR/RES.DAT"))
    objs = {a["cena"]: osc.parse_obj(rd.obj(a["cena"])) for a in alvos}
    rr = records(E)
    rc, cop1 = caixas(E, alvos, objs)
    re_, cop2 = escala(E, alvos)
    for src, dst in cop1 + cop2:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    print("Records/réplicas:", {k: sum(1 for r in rr if r[12] == k and not r[0].startswith("C")) for k in ("OK", "FALHA", "NÃO EXECUTADO")})
    print("campos remapeados:", [(r[0], r[12]) for r in rr if r[0].startswith("C")])
    print("caixas:", {k: sum(1 for r in rc if r[16] == k) for k in {r[16] for r in rc}})
    for r in rc:
        if not r[16].startswith("CONFERIDA (m"):
            print("  ", r[0], r[1], r[5], r[7], r[10], r[11], r[16])
    print("escala:", [(r[0], r[1], r[6], r[9], r[17]) for r in re_])


if __name__ == "__main__":
    main()
