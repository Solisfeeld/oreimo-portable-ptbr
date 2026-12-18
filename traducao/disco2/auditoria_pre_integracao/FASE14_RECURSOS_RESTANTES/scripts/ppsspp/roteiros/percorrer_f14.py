"""Fase 14: cópia (inalterada) da versão Fase 13. Fase 13: cópia de testes/inspecao_f12/roteiros/percorrer_f12.py (inalterado). Fase 12: percorre uma CADEIA de cenas jogando de verdade (○, □ e ←/→ só com o ícone na tela; nada escrito na memória),
a partir da cena colocada no lugar do prólogo numa ISO de inspeção de pasta inteira. A troca de cena é a do próprio jogo
(bloco 703); o roteiro só a reconhece (oráculo volta para trás e há falas da próxima cena da cadeia na RAM).

Cópia ampliada de testes/inspecao_v4_f10/roteiros/cadeia_f10.py (não alterado). Diferenças:
  * --foco CENA:A-B   faixas de blocos com captura estável de cada caixa (c/), último quadro (u/) e registro do ícone
                      laranja de Record em CADA caixa (disponibilidade da escolha bloco a bloco). Fora do foco o roteiro
                      avança mais depressa e não captura (a trilha do oráculo continua registrada). Sem --foco = tudo.
  * --escolher CENA:BLOCO1301:lado[:BLOCO_FALA]
                      escolhe na janela (lado left/right) só quando o oráculo está em BLOCO_FALA e o ícone está na tela
                      (testa a ÚLTIMA fala da janela, p. ex.); sem BLOCO_FALA escolhe na primeira vez que o ícone aparece.
                      Janela sem plano: nenhuma escolha (o ícone é só registrado).
  * a janela de cada 1301 é lida do próprio OBJ (+18 = quantidade de blocos depois do 1301).

  --cadeia CENA1 CENA2 ...         CENA1 = a cena no lugar do prólogo (_AKYO_0000A); as demais pelo nome real
  --replicas CENA:BLOCO1400        □ na Conversa a Dois
  --auto CENA ...                  cenas em modo auto (Conversa a Dois, T): ○ só se o oráculo parar > 12 s, para o texto
                                   terminar de aparecer e o jogo avançar sozinho (como cadeia_f10.py)
  --ate CENA:BLOCO [CENA:BLOCO...] encerra quando o oráculo chega a BLOCO (ou além) numa dessas cenas
"""
import argparse
import json
import struct
import sys
import time
from pathlib import Path

CEN = Path("/home/mike/Documentos/Oreimo/ferramentas/ppsspp/cenarios")
sys.path.insert(0, str(CEN))
sys.path.insert(0, str(CEN.parent))
sys.path.insert(0, str(CEN.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import iniciar_novo_jogo, RAM0, RAMSZ  # noqa: E402
from escolher_record import laranja  # noqa: E402
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402

ORACULO = 0x08B0B1E8


def diff(a, b):
    n = 0
    for y in range(205, 272):
        o = y * 2048
        for x in range(0, 430):
            i = o + 4 * x
            if abs(a[i] - b[i]) + abs(a[i + 1] - b[i + 1]) + abs(a[i + 2] - b[i + 2]) > 60:
                n += 1
    return n


def icones(fb):
    return laranja(fb, 20, 10, 80, 60), laranja(fb, 400, 10, 460, 60)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--cadeia", nargs="+", required=True)
    ap.add_argument("--escolher", nargs="*", default=[])
    ap.add_argument("--replicas", nargs="*", default=[])
    ap.add_argument("--foco", nargs="*", default=[])
    ap.add_argument("--auto", nargs="*", default=[])
    ap.add_argument("--ate", nargs="+", required=True)
    ap.add_argument("--espera", type=float, default=1.5)
    ap.add_argument("--max", type=float, default=7200)
    ap.add_argument("--parado", type=float, default=120)
    a = ap.parse_args()
    out = Path(a.saida)
    for sub in ("c", "q", "u", "p", "m"):
        (out / sub).mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    cenas = []
    for k, nome in enumerate(a.cadeia):
        o = osc.parse_obj(rd.obj("_AKYO_0000A" if k == 0 else nome))
        txt = {i: b.text for i, b in enumerate(o.blocks) if b.type == 100}
        jan = {}
        for i, b in enumerate(o.blocks):
            if b.type == 1301:
                n = struct.unpack_from("<I", b.raw, 18)[0]
                for x in range(i + 1, i + 1 + n):
                    jan[x] = i
        cenas.append(dict(nome=nome, textos=txt, janela_de=jan, o=o,
                          prim=lambda j, txt=txt, o=o: next((x for x in range(j + 1, len(o.blocks)) if x in txt), None)))
    plano = {}
    for s in a.escolher:
        p_ = s.split(":")
        plano[(p_[0], int(p_[1]))] = (p_[2], int(p_[3]) if len(p_) > 3 else None)
    plano_rep = {(c, int(b)) for c, b in (s.split(":") for s in a.replicas)}
    focos = []
    for s in a.foco:
        c, r = s.split(":")
        i0, i1 = r.split("-")
        focos.append((c, int(i0), int(i1)))

    def em_foco(nome, pc):
        return not focos or any(c == nome and i0 <= pc <= i1 for c, i0, i1 in focos)

    ates = [(x.split(":")[0], int(x.split(":")[1])) for x in a.ate]
    p = PPSSPP(a.porta)
    rep = {"iso": a.iso, "cadeia": a.cadeia, "auto": a.auto, "escolher": a.escolher, "replicas": a.replicas, "foco": a.foco, "ate": a.ate,
           "inicializacao": None, "trocas_de_cena": [], "escolhas": [], "replicas_feitas": [], "caixas": [], "trilha": [],
           "icones": []}
    rep["inicializacao"] = iniciar_novo_jogo(p, out, [], cenas[0]["o"].text_blocks((100,))[0][1].text, so_ate_carregar=True)
    t0 = time.time()
    k = 0
    estado = {"pc": None, "fb": None, "n": 0, "hist": []}   # hist: quadros (t, fb) do bloco atual, para p/
    ordem, capturado, tratados, rep_feitas = 0, set(), set(), set()
    ult_circ, ult_mud, ultimo = 0.0, time.time(), None

    def tt():
        return round(time.time() - t0, 1)

    def ler():
        p.pause()
        try:
            fb_, pc_ = p.read(VRAM, FB_SIZE), struct.unpack("<I", p.read(ORACULO, 4))[0]
        finally:
            p.resume()
        C = cenas[k]
        if pc_ != estado["pc"] and estado["pc"] in C["textos"] and estado["fb"] is not None and em_foco(C["nome"], estado["pc"]):
            (out / "u" / f"{estado['n']:04d}_{C['nome']}_b{estado['pc']:04d}.png").write_bytes(rgba_to_png(estado["fb"]))
            # p/: quadro de ~1,2 s antes da troca (a caixa ainda inteira na tela, antes de transição/fade)
            agora = time.time()
            ant = [f for t_, f in estado["hist"] if agora - t_ >= 1.2]
            if ant:
                (out / "p" / f"{estado['n']:04d}_{C['nome']}_b{estado['pc']:04d}.png").write_bytes(rgba_to_png(ant[-1]))
            estado["n"] += 1
        if pc_ != estado["pc"]:
            estado["hist"] = []
            estado["desde"], estado["m_feitos"] = time.time(), set()
        elif pc_ in C["textos"] and em_foco(C["nome"], pc_):
            # m/: quadros a 2,5, 5 e 7,5 s depois que o oráculo chegou à fala (a fala pode ser seguida de efeitos de tela com o
            # oráculo ainda nela; nesses casos o último quadro não mostra a caixa)
            dt = time.time() - estado.get("desde", time.time())
            for marca in (2.5, 5.0, 7.5):
                if dt >= marca and marca not in estado.get("m_feitos", set()):
                    estado.setdefault("m_feitos", set()).add(marca)
                    (out / "m" / f"{C['nome']}_b{pc_:04d}_{marca:.1f}s.png").write_bytes(rgba_to_png(fb_))
        estado["hist"] = (estado["hist"] + [(time.time(), fb_)])[-12:]
        estado["pc"], estado["fb"] = pc_, fb_
        return fb_, pc_

    def ram_tem(textos):
        p.pause()
        try:
            ram = p.dump_ram(RAM0, RAMSZ)
        finally:
            p.resume()
        return any(t.encode("utf-16-le") in ram for t in textos)

    def capturar(pc, fb):
        """captura estável da caixa; devolve o quadro capturado (ou None se o oráculo andou)"""
        nonlocal ordem
        C = cenas[k]
        ult, iguais, t1 = fb, 0, time.time()
        while time.time() - t1 < 20 and iguais < 3:
            time.sleep(0.4)
            novo, pc_n = ler()
            if pc_n != pc:
                return None
            iguais = iguais + 1 if diff(novo, ult) <= 15 else 0
            ult = novo
        time.sleep(a.espera)
        fbc, pcc = ler()
        if pcc != pc:
            return None
        nome = f"{ordem:04d}_{C['nome']}_b{pc:04d}.png"
        (out / "c" / nome).write_bytes(rgba_to_png(fbc))
        esq, dir_ = icones(fbc)
        rep["caixas"].append({"ordem": ordem, "cena": C["nome"], "bloco": pc, "t": tt(), "estavel": iguais >= 3,
                              "texto": C["textos"].get(pc), "captura": nome, "icone_esq": esq, "icone_dir": dir_,
                              "janela_1301": C["janela_de"].get(pc)})
        rep["icones"].append({"cena": C["nome"], "bloco": pc, "esq": esq, "dir": dir_, "janela_1301": C["janela_de"].get(pc)})
        ordem += 1
        capturado.add((k, pc))
        return fbc

    while time.time() - t0 < a.max:
        fb, pc = ler()
        C = cenas[k]
        if pc != ultimo:
            if ultimo is not None and pc + 3 < ultimo and k + 1 < len(cenas):
                N = cenas[k + 1]
                amostra = [N["textos"][i] for i in sorted(N["textos"])[:6] if N["textos"][i] not in C["textos"].values()]
                if amostra and ram_tem(amostra):
                    k += 1
                    C = cenas[k]
                    rep["trocas_de_cena"].append({"t": tt(), "de": cenas[k - 1]["nome"], "ultimo_bloco": ultimo,
                                                  "para": C["nome"], "primeiro_bloco": pc})
                    (out / "q" / f"{tt():07.1f}_troca_{C['nome']}_b{pc:04d}.png").write_bytes(rgba_to_png(fb))
            rep["trilha"].append({"t": tt(), "cena": C["nome"], "bloco": pc, "texto": C["textos"].get(pc)})
            ultimo = pc
            ult_mud = time.time()
        if any(C["nome"] == ac and ab <= pc < 100000 for ac, ab in ates):
            (out / "q" / f"{tt():07.1f}_{C['nome']}_b{pc:04d}_fim.png").write_bytes(rgba_to_png(fb))
            rep["fim"] = "ate"
            break
        if time.time() - ult_mud > a.parado:
            (out / "q" / f"{tt():07.1f}_{C['nome']}_b{pc:04d}_PARADO.png").write_bytes(rgba_to_png(fb))
            rep["fim"] = f"parado em {C['nome']}@{pc}"
            break
        foco = em_foco(C["nome"], pc)
        # réplica (Conversa a Dois)
        alvo = next((b for (c, b) in plano_rep if c == C["nome"] and (k, b) not in rep_feitas and
                     (pc in (b, b + 1) or C["prim"](b) == pc)), None)
        if alvo is not None:
            time.sleep(1.4)
            fb1, pc1 = ler()
            (out / "q" / f"{tt():07.1f}_{C['nome']}_b{pc1:04d}_replica_antes.png").write_bytes(rgba_to_png(fb1))
            p.press("square", 4)
            time.sleep(1.5)
            fb2, pc2 = ler()
            (out / "q" / f"{tt():07.1f}_{C['nome']}_b{pc2:04d}_replica_depois.png").write_bytes(rgba_to_png(fb2))
            rep["replicas_feitas"].append({"t": tt(), "cena": C["nome"], "bloco_1400": alvo, "antes": pc1, "depois": pc2})
            rep_feitas.add((k, alvo))
            continue
        # caixa em foco: captura estável + ícone
        fbc = None
        if foco and pc in C["textos"] and (k, pc) not in capturado:
            fbc = capturar(pc, fb)
            if fbc is None:
                continue
        # janela de Record
        janela = C["janela_de"].get(pc)
        if janela is not None and (k, janela) not in tratados:
            ref = fbc if fbc is not None else fb
            esq, dir_ = icones(ref)
            lado, bloco_alvo = plano.get((C["nome"], janela), ("none", None))
            if esq >= 200 and lado != "none" and (bloco_alvo is None or bloco_alvo == pc):
                tratados.add((k, janela))
                n_op = 2 if dir_ >= 200 else 1
                (out / "q" / f"{tt():07.1f}_{C['nome']}_b{pc:04d}_pedido{n_op}_antes_{lado}.png").write_bytes(rgba_to_png(ref))
                p.press(lado, 4)
                time.sleep(0.8)
                fb2, _ = ler()
                (out / "q" / f"{tt():07.1f}_{C['nome']}_b{pc:04d}_pedido{n_op}_cursor_{lado}.png").write_bytes(rgba_to_png(fb2))
                p.press("square", 4)
                time.sleep(3.0)
                fb3, depois = ler()
                (out / "q" / f"{tt():07.1f}_{C['nome']}_b{depois:04d}_apos_escolha.png").write_bytes(rgba_to_png(fb3))
                rep["escolhas"].append({"t": tt(), "cena": C["nome"], "bloco_1301": janela, "opcoes_na_tela": n_op,
                                        "lado": lado, "bloco_da_escolha": pc, "bloco_depois": depois})
                continue
        if C["nome"] in a.auto and time.time() - ult_mud < 12:
            time.sleep(0.3)
            continue
        if time.time() - ult_circ >= (1.5 if foco else 0.7):
            p.press("circle", 4)
            ult_circ = time.time()
        time.sleep(0.4 if foco else 0.2)
    rep.setdefault("fim", "max")
    rep["duracao_s"] = tt()
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("fim:", rep["fim"], "| trocas:", rep["trocas_de_cena"], "| escolhas:", rep["escolhas"],
          "| réplicas:", rep["replicas_feitas"], "| caixas:", len(rep["caixas"]))


if __name__ == "__main__":
    main()
