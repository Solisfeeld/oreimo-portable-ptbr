"""Fase 7: percorre a cena da ISO de inspeção (pasta inteira) com ○, capturando cada caixa de texto ESTÁVEL, e responde
aos pedidos de Record e de réplica com os meios reais do jogo (□). Base: record_oraculo.py (mesma inicialização, sem o
START de "pular vídeo de abertura" do teste_cena, que na ISO de pasta inteira abre o menu Sistema).

Diferenças para record_oraculo.py:
* captura c/<ordem>_b<bloco>.png quando o quadro fica estável (3 leituras seguidas com pouca diferença) + --espera s,
  e só então aperta ○ (evita as capturas com texto ainda sendo digitado);
* pedido de Record = ícone laranja "ESCOLHA" no canto esquerdo (1 opção) ou nos dois cantos (2 opções), aceito só se o
  bloco anterior ao do oráculo for um 1301 (o oráculo fica no bloco seguinte ao 1301 enquanto a janela está aberta);
* --replica-em B...: na Conversa a Dois, quando o oráculo está em B ou B+1 (B = bloco 1400), espera 1,4 s e aperta □.
Não altera nenhuma ferramenta nem save (cartão de memória isolado do rodar_ppsspp.sh).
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
from inicializacao import iniciar_novo_jogo  # noqa: E402
from escolher_record import laranja  # noqa: E402
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402

ORACULO = 0x08B0B1E8


def diff(a, b):
    """pixels diferentes na área do texto da caixa (y 205..272, x 0..430: exclui o ícone animado de "aguardando" no canto
    inferior direito), resolução total. A digitação lenta da narração muda poucos pixels por leitura; por isso o limiar é baixo."""
    n = 0
    for y in range(205, 272):
        o = y * 2048
        for x in range(0, 430):
            i = o + 4 * x
            if abs(a[i] - b[i]) + abs(a[i + 1] - b[i + 1]) + abs(a[i + 2] - b[i + 2]) > 60:
                n += 1
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--lados", nargs="+", default=["left"])
    ap.add_argument("--replica-em", nargs="*", type=int, default=[])
    ap.add_argument("--espera", type=float, default=1.5)
    ap.add_argument("--ate-bloco", type=int, default=10 ** 6)
    ap.add_argument("--max", type=float, default=2400)
    ap.add_argument("--auto", action="store_true",
                    help="Conversa a Dois em modo auto: não aperta ○ (só se o oráculo ficar parado > 12 s)")
    a = ap.parse_args()
    out = Path(a.saida)
    for sub in ("c", "q", "u"):
        (out / sub).mkdir(parents=True, exist_ok=True)
    rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
    o = osc.parse_obj(rd.obj("_AKYO_0000A"))
    textos = {i: b.text for i, b in enumerate(o.blocks) if b.type == 100}
    r1301 = {i for i, b in enumerate(o.blocks) if b.type == 1301}

    def primeira_fala(j):
        return next((k for k in range(j + 1, len(o.blocks)) if k in textos), None)
    fala_janela = {primeira_fala(j): j for j in r1301}          # fala exibida com a janela de Record aberta
    fala_replica = {primeira_fala(b): b for b in a.replica_em}  # fala exibida com a janela da Conversa a Dois
    p = PPSSPP(a.porta)
    rep = {"iso": a.iso, "lados": a.lados, "replica_em": a.replica_em, "espera_s": a.espera,
           "inicializacao": None, "escolhas": [], "replicas": [], "caixas": [], "trilha": []}
    rep["inicializacao"] = iniciar_novo_jogo(p, out, [], o.text_blocks((100,))[0][1].text, so_ate_carregar=True)
    t0 = time.time()
    n_esc, ordem, ultimo, capturado = 0, 0, None, set()
    replicas_feitas = set()
    ult_circ = 0.0
    tratados = set()

    estado = {"pc": None, "fb": None, "n": 0}

    def ler():
        p.pause()
        try:
            fb_, pc_ = p.read(VRAM, FB_SIZE), struct.unpack("<I", p.read(ORACULO, 4))[0]
        finally:
            p.resume()
        if pc_ != estado["pc"] and estado["pc"] in textos and estado["fb"] is not None:
            # último quadro antes de a fala mudar (no modo auto é o texto completo)
            (out / "u" / f"{estado['n']:03d}_b{estado['pc']:04d}.png").write_bytes(rgba_to_png(estado["fb"]))
            estado["n"] += 1
        estado["pc"], estado["fb"] = pc_, fb_
        return fb_, pc_

    def tt():
        return round(time.time() - t0, 1)

    def capturar(pc, fb):
        nonlocal ordem
        ult, iguais, t1 = fb, 0, time.time()
        while time.time() - t1 < 20 and iguais < 3:
            time.sleep(0.4)
            novo, pc_n = ler()
            if pc_n != pc:
                return
            iguais = iguais + 1 if diff(novo, ult) <= 15 else 0
            ult = novo
        time.sleep(a.espera)
        fbc, pcc = ler()
        if pcc == pc:
            nome = f"{ordem:03d}_b{pc:04d}.png"
            (out / "c" / nome).write_bytes(rgba_to_png(fbc))
            rep["caixas"].append({"ordem": ordem, "bloco": pc, "t": tt(), "estavel": iguais >= 3,
                                  "texto": textos.get(pc), "captura": nome})
            ordem += 1
            capturado.add(pc)

    while time.time() - t0 < a.max:
        fb, pc = ler()
        if pc != ultimo:
            rep["trilha"].append({"t": tt(), "bloco": pc, "texto": textos.get(pc)})
            ultimo = pc
        if a.ate_bloco <= pc < 100000:
            (out / "q" / f"{tt():07.1f}_b{pc:04d}_fim.png").write_bytes(rgba_to_png(fb))
            break
        # réplica (Conversa a Dois)
        alvo_rep = next((b for b in a.replica_em if b not in replicas_feitas and (pc in (b, b + 1) or fala_replica.get(pc) == b)), None)
        if alvo_rep is not None:
            time.sleep(1.4)
            fb1, pc1 = ler()
            (out / "q" / f"{tt():07.1f}_b{pc1:04d}_replica_antes.png").write_bytes(rgba_to_png(fb1))
            p.press("square", 4)
            time.sleep(1.5)
            fb2, pc2 = ler()
            (out / "q" / f"{tt():07.1f}_b{pc2:04d}_replica_depois.png").write_bytes(rgba_to_png(fb2))
            rep["replicas"].append({"t": tt(), "bloco_1400": alvo_rep, "antes": pc1, "depois": pc2})
            replicas_feitas.add(alvo_rep)
            continue
        # pedido de Record (1 ou 2 opções)
        esq = laranja(fb, 20, 10, 80, 60) >= 200
        dir_ = laranja(fb, 400, 10, 460, 60) >= 200
        janela = fala_janela.get(pc, pc - 1 if pc - 1 in r1301 else (pc - 2 if pc - 2 in r1301 else None))
        if esq and janela is not None and janela not in tratados:
            if pc in textos and pc not in capturado:
                capturar(pc, fb)          # a fala exibida durante a janela (ex.: #13) é capturada antes de escolher
            tratados.add(janela)
            fb, pc = ler()
            lado = a.lados[min(n_esc, len(a.lados) - 1)]
            n_op = 2 if dir_ else 1
            (out / "q" / f"{tt():07.1f}_b{pc:04d}_pedido{n_op}_antes_{lado}.png").write_bytes(rgba_to_png(fb))
            if lado != "none":
                p.press(lado, 4)
                time.sleep(0.8)
                fb2, _ = ler()
                (out / "q" / f"{tt():07.1f}_b{pc:04d}_pedido{n_op}_cursor_{lado}.png").write_bytes(rgba_to_png(fb2))
                p.press("square", 4)
            time.sleep(3.0)
            fb3, depois = ler()
            (out / "q" / f"{tt():07.1f}_b{depois:04d}_apos_escolha.png").write_bytes(rgba_to_png(fb3))
            rep["escolhas"].append({"t": tt(), "bloco_1301": janela, "opcoes_na_tela": n_op, "lado": lado, "bloco_antes": pc,
                                    "bloco_depois": depois, "texto_depois": textos.get(depois)})
            n_esc += 1
            if lado == "none":
                time.sleep(6)
            continue
        # caixa de texto: espera estabilizar, captura, avança
        if pc in textos and pc not in capturado:
            capturar(pc, fb)
        parado = time.time() - (rep["trilha"][-1]["t"] + t0) if rep["trilha"] else 0
        if a.auto and parado < 12:
            time.sleep(0.4)
            continue
        if time.time() - ult_circ >= 1.5:   # nunca dois ○ seguidos em menos de 1,5 s (não pular caixa)
            p.press("circle", 4)
            ult_circ = time.time()
        time.sleep(0.4)
    rep["duracao_s"] = tt()
    (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print("caixas:", len(rep["caixas"]), "escolhas:", rep["escolhas"], "replicas:", rep["replicas"])


if __name__ == "__main__":
    main()
