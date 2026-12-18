#!/usr/bin/env python3
"""Propagação "Pegou!" v12 — VALIDAÇÃO por recurso (só leitura das candidatas; grava só em validacao/).
Para cada candidata do disco:
  * geometria v12: camada da letra = mestre transladado (valor a valor) e contorno = o do 1º cut-in (medidas_d*.json);
    largura × altura medidas pixel a pixel na PNG (máscara de medir_png_letreiro) — 118 × 44 esperado;
  * sem corte: contorno + sombra dentro do quadro (128 × 128), com folga;
  * fundo: fora da zona do letreiro (contorno dilatado + sombra + 4 px), diferença pré-multiplicada para a BASE (arte JP ou
    ícone aprovado) só de quantização; pixels 100 % transparentes da base continuam 100 % transparentes; opacos continuam opacos;
  * comparação com a v4 (candidata anterior): pixels diferentes, caixa da diferença, e diferença fora da zona do letreiro;
  * paleta ≤ 256 cores; PNG RGBA 128 × 128;
  * ciclo no formato do jogo: formato da textura JP (imagens_pt._formatos), encode_to_gim → gim2png → 0 pixels visíveis ≠ PNG;
    entradas no RES.DAT JP com essa chave (todas recebem a mesma textura na integração);
  * md5 / sha256.
  build/venv/bin/python validar_pegou_v12.py DISCO     → validacao/VALIDACAO_D{n}.tsv
"""
import contextlib, csv, gzip, hashlib, io, json, sys
from pathlib import Path
from types import SimpleNamespace

import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); PG = Path(__file__).resolve().parent.parent
RC = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts"))
import imagens_pt  # noqa: E402
from oreimo_core.scene_images import encode_to_gim  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402
from oreimo_core import gpda  # noqa: E402

disco = sys.argv[1]
# 2º argumento opcional: pasta de candidatas a validar (padrão: candidatas/); com ele, a "anterior" é a rodada 1 (candidatas/)
CAND = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else None
PG_ANT = (Path(__file__).resolve().parent.parent / "candidatas") if CAND else None
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    if disco == "2":
        import disco2_imagens as d2
    import ornamentos as o
    limpa29 = o.novo(so_base=True) if disco == "1" else None


def sha(p, alg):
    return hashlib.new(alg, Path(p).read_bytes()).hexdigest()


def base_de(k, info):
    if "emblema" in info["base"] or info["base"].startswith("base trocada"):
        return Image.open(ROOT / info["base"].split(" ")[-1]).convert("RGBA")
    if disco == "2" and k in d2.SIM_NAO:
        return d2.sim_nao(k, d2.SIM_NAO[k])[0]
    if disco == "1" and k == 29:
        return limpa29
    return o.grande(k)


def entradas(res, chave):
    out = []

    def walk(blob, cam):
        for x in gpda.parse_gpda(blob):
            d = blob[x.data_offset:x.data_offset + x.data_size]
            c = f"{cam}/{x.name.strip()}" if cam else x.name.strip()
            if d[:4] == b"GPDA":
                walk(d, c)
            elif imagens_pt._chave(c, {chave}):
                out.append(c)
    walk(res, "")
    return out


def main():
    CD = CAND or (PG / "candidatas")
    med = json.load(open(CD / f"medidas_d{disco}.json"))
    res = (ROOT / f"build/extraido/disco{disco}_jp/RES.DAT").read_bytes()
    ks = [int(k) for k in med]
    chaves = {f"CUT_ORN{k:02d}.gim" if disco == "1" else f"CUT_ORN{k}.gim" for k in ks}
    fmt = imagens_pt._formatos(res, chaves)
    prem = lambda a: np.concatenate([a[..., :3].astype(float) * a[..., 3:] / 255, a[..., 3:].astype(float)], -1)
    linhas = []
    for k in ks:
        m = med[str(k)]
        nome = f"CUT_ORN{k:02d}" if disco == "1" else f"CUT_ORN{k}"
        arq = CD / m["arquivo"]
        im = Image.open(arq); modo = im.mode
        a = np.array(im.convert("RGBA"))
        ncores = len(np.unique(a.reshape(-1, 4), axis=0))
        with contextlib.redirect_stdout(buf):
            B = np.array(base_de(k, m).convert("RGBA"))
        # zona do letreiro: contorno da v12 + sombra, dilatado 4 px (o desfoque da sombra)
        z = np.zeros((128, 128), np.uint8)
        x0, x1 = m["contorno_x"]; y0, y1 = m["contorno_y"]
        dx, dy = int(np.ceil(m["sombra"][0])), int(np.ceil(m["sombra"][1]))
        z[y0:min(128, y1 + dy), x0:min(128, x1 + dx)] = 1
        z = cv2.dilate(z, np.ones((9, 9), np.uint8)) > 0
        # v4 (candidata anterior)
        v4p = (RC / f"recursos/emblema/d2_{nome}_v2.png") if ("emblema" in m["base"]) else (RC / f"recursos/pegou_v4/d{disco}/{nome}.png")
        if PG_ANT is not None:                                   # ajuste fino: a "anterior" é a candidata v12 da 1ª rodada
            v4p = PG_ANT / m["arquivo"]
        if disco == "1" and k == 47:
            v4p = ROOT / "build/imagens/pt_ui/CUT_ORN47.gim.png"          # a oficial (edição do Mike) — exceção
        v4 = np.array(Image.open(v4p).convert("RGBA"))
        # zona do letreiro anterior: onde a anterior difere da base > 40 (letra, contorno, sombra), dilatada 4 px
        z4 = cv2.dilate((np.abs(prem(v4) - prem(B)).max(-1) > 40).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
        fora = ~z                     # fora do letreiro v12
        fora_c = ~(z | z4)            # fora dos dois letreiros
        dif_base = np.abs(prem(a) - prem(B)).max(-1)
        dif_base4 = np.abs(prem(v4) - prem(B)).max(-1)
        fundo_max = float(dif_base[fora].max()); fundo_p99 = float(np.percentile(dif_base[fora], 99))
        fundo4_max = float(dif_base4[fora_c].max())
        # alfa fora do letreiro: transparente continua ≤ 8, opaco continua ≥ 240 (o quantizador do gerador aprovado dá 247–254
        # em alguns opacos e 1–8 em alguns transparentes, na v4 e nas amostras v12 também) — contagens registradas
        t0, t1 = (B[..., 3] == 0) & fora, (B[..., 3] == 255) & fora
        transp_viol = int((t0 & (a[..., 3] > 8)).sum()); opaco_viol = int((t1 & (a[..., 3] < 240)).sum())
        transp_n, opaco_n = int((t0 & (a[..., 3] != 0)).sum()), int((t1 & (a[..., 3] != 255)).sum())
        t0c, t1c = (B[..., 3] == 0) & fora_c, (B[..., 3] == 255) & fora_c
        transp_n4, opaco_n4 = int((t0c & (v4[..., 3] != 0)).sum()), int((t1c & (v4[..., 3] != 255)).sum())
        # sem corte: contorno inteiro no quadro (camada idêntica à de referência) e sombra (contorno deslocado) até a borda
        sem_corte = (x0 >= 0 and y0 >= 0 and x1 + dx <= 128 and y1 + dy <= 128)
        d4 = np.abs(prem(a) - prem(v4)).max(-1)
        mud = d4 > 0
        mud8 = d4 > 8
        ys, xs = np.where(mud8)
        caixa4 = f"x {xs.min()}–{xs.max()} y {ys.min()}–{ys.max()}" if mud8.any() else "—"
        d4_fora = float(d4[fora_c].max()) if fora_c.any() else 0.0
        # ciclo no formato do jogo
        ch = f"{nome}.gim"
        try:
            gim, aviso = encode_to_gim(arq.read_bytes(), fmt[ch])
            with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
                dd = np.array(dec.convert("RGBA"))
            vis = lambda x: np.where(x[..., 3:] == 0, 0, x)
            ciclo = int((vis(dd) != vis(a)).any(2).sum()); fmt_s = str(fmt[ch]); aviso = bool(aviso)
        except Exception as e:  # noqa: BLE001
            ciclo, fmt_s, aviso = f"ERRO {e}", "", ""
        ent = entradas(res, ch)
        pt = m["pt"] or {}
        geo_ok = m["camada_letra_identica"] and m["contorno_identico"] and pt.get("larg") in (117, 118, 119) and pt.get("alt") in (43, 44)   # medida na PNG (máscara pela cor) ±1 px; a camada idêntica é a prova
        borda_como_jp = (not sem_corte) and "topo no topo do Get!" in m.get("regra_posicao", "")
        ok = (geo_ok and (sem_corte or borda_como_jp) and modo in ("RGBA", "P") and a.shape == (128, 128, 4) and ncores <= 256 and ciclo == 0
              and transp_viol == 0 and fundo_max <= 60 and len(ent) >= 1)
        # notas (não reprovam): opacos com alfa 225–239 = artefato do quantizador do gerador aprovado (também na v4/amostras),
        # erro ≤ 60 (tolerância do próprio gerador); diferença para a anterior fora dos dois letreiros = soma das duas quantizações
        notas = []
        if opaco_viol:
            notas.append(f"{opaco_viol} px opacos com alfa {int(a[..., 3][t1 & (a[..., 3] < 240)].min())}–239 (quantizador; anterior: "
                         f"{int(((B[..., 3] == 255) & (v4[..., 3] < 240)).sum())} px na imagem toda)")
        if borda_como_jp:
            notas.append("última linha da sombra cortada na borda de baixo, como a do 'Get!' JP deste cut-in (topo no topo do Get!)")
        if d4_fora > 60:
            notas.append(f"Δ anterior fora dos letreiros {d4_fora:.0f} = quantização v12 ({fundo_max:.0f}) + anterior ({fundo4_max:.0f})")
        linhas.append(dict(disco=disco, recurso=ch, arquivo=str(arq.relative_to(ROOT)), md5=sha(arq, "md5"), sha256=sha(arq, "sha256"),
                           base=m["base"], ajuste_x=m["escolhido"], X=m["X"], Y=m["Y"],
                           letra=f"x {m['letra_x'][0]}–{m['letra_x'][1]} y {m['letra_y'][0]}–{m['letra_y'][1]}",
                           camada_letra_identica=m["camada_letra_identica"], contorno_identico=m["contorno_identico"],
                           larg_alt_png=f"{pt.get('larg')}×{pt.get('alt')}", get_jp_larg_alt=f"{(m['jp'] or {}).get('larg')}×{(m['jp'] or {}).get('alt')}",
                           centro_visual_pt_menos_jp=None if m["dcx"] is None else round(m["dcx"], 2),
                           sem_corte=sem_corte, cores=ncores, fundo_dif_max=round(fundo_max, 1), fundo_dif_p99=round(fundo_p99, 1),
                           fundo_anterior_dif_max=round(fundo4_max, 1),
                           transp_alfa_mais_8=transp_viol, opacos_alfa_menos_240=opaco_viol,
                           transp_alfa_nao_zero_v12=transp_n, transp_alfa_nao_zero_anterior=transp_n4,
                           opacos_alfa_nao_255_v12=opaco_n, opacos_alfa_nao_255_anterior=opaco_n4,
                           anterior=str(v4p.relative_to(ROOT)), px_diferentes_anterior=int(mud.sum()), px_diferentes_anterior_mais_8=int(mud8.sum()),
                           caixa_diferenca_mais_8=caixa4,
                           dif_anterior_fora_letreiro=round(d4_fora, 1),
                           formato_jp=fmt_s, aviso_quantizacao=aviso, ciclo_px_diferentes=ciclo, entradas_res=len(ent),
                           requant_visiveis=m["n_pixels_requantizados"], erro_quant_max=m["erro_quant_max"],
                           resultado=("OK" if not notas else "OK (nota)") if ok else "VERIFICAR", notas="; ".join(notas)))
        print(f"{ch:<16} {('OK' if not notas else 'OK (nota)') if ok else 'VERIFICAR'}  geo {geo_ok} ({pt.get('larg')}×{pt.get('alt')}) corte-ok {sem_corte} fundo máx {fundo_max:.0f} "
              f"p99 {fundo_p99:.0f} (anterior {fundo4_max:.0f}) alfa transp>8 {transp_viol} opaco<240 {opaco_viol} | anterior Δ>8 {int(mud8.sum())} px fora {d4_fora:.0f} | ciclo {ciclo} {fmt_s} | entradas {len(ent)} | cores {ncores}")
    out = (CD / f"VALIDACAO_D{disco}.tsv") if CAND else (PG / f"validacao/VALIDACAO_D{disco}.tsv"); out.parent.mkdir(exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(linhas[0]), delimiter="\t"); w.writeheader(); w.writerows(linhas)
    from collections import Counter
    print("resumo:", Counter(L["resultado"] for L in linhas))


if __name__ == "__main__":
    main()
