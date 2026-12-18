#!/usr/bin/env python3
"""FINALIZAÇÃO dos ícones de salvamento/instalação (22/11, decisões do Mike): VB aprovada; círculos 'Disco' = variante 1 em tudo;
ícone de instalação do D2 = legenda aprovada do D1 na cor do D2 (aprovado se a conferência passar); PIC1: só a solução do círculo aprovada.
Confere cada arquivo físico e copia os aprovados para candidatas/_ICONES_FINAIS_22nov/ (somente leitura). NÃO integra nada.
"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent.parent; CI = OUT / "candidatas/_DISCO_CIRCULOS"; C = OUT / "candidatas/_ICONES_SISTEMA"
FIN = OUT / "candidatas/_ICONES_FINAIS_22nov"; PX = Path("/home/mike/Documentos/Oreimo/traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados/png")
ISO = Path("/tmp/claude-1000/-home-mike-Documentos-Oreimo/fb6fa101-582d-4870-976d-ee43d6876aa0/scratchpad/iso_jp")
JP = {"D1_raiz_ICON0": ISO / "D1__PSP_GAME_ICON0.PNG.png", "D1_INSDIR_ICON0": ISO / "D1__PSP_GAME_INSDIR_ICON0.PNG.png", "D1_save_ICON0": PX / "b8c4e6396f12217237e0f3f902fb1fb8.png",
      "D1_PIC1": ISO / "D1__PSP_GAME_PIC1.PNG.png", "D2_raiz_ICON0": ISO / "D2__PSP_GAME_ICON0.PNG.png", "D2_INSDIR_ICON0": ISO / "D2__PSP_GAME_INSDIR_ICON0.PNG.png",
      "D2_save_ICON0": PX / "6f70cb0b8099f42e86cbacfe03381bae.png", "D2_PIC1": ISO / "D2__PSP_GAME_PIC1.PNG.png"}
DEST = {"raiz_ICON0": ["ISO:PSP_GAME/ICON0.PNG"], "INSDIR_ICON0": ["ISO:PSP_GAME/INSDIR/ICON0.PNG", "first.dat:save/ICON1.PNG"],
        "save_ICON0": ["first.dat:save/ICON0.PNG"], "PIC1": ["ISO:PSP_GAME/PIC1.PNG", "ISO:PSP_GAME/INSDIR/PIC1.PNG", "first.dat:save/PIC1.PNG"]}
ESTADO = {"raiz_ICON0": "APROVADO (círculo 'Disco' variante 1; resto = JP)", "INSDIR_ICON0": "APROVADO (legenda DADOS DE INSTALAÇÃO aprovada + círculo variante 1)",
          "save_ICON0": "APROVADO (legenda VB aprovada + círculo variante 1)", "PIC1": "CANDIDATO — só a solução do círculo (variante 1) está aprovada; a arte completa com os créditos PT AINDA aguarda avaliação"}


def h(p):
    b = Path(p).read_bytes(); return hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()


def main():
    FIN.mkdir(exist_ok=True); R = json.load(open(CI / "circulos.json")); linhas = []
    for k, info in R.items():
        d, rec = k.split("_", 1); v1 = CI / info["variantes"]["1"]["arquivo"]
        im = Image.open(v1); im.verify(); im = Image.open(v1); a = np.array(im.convert("RGB")).astype(int)
        jp = np.array(Image.open(JP[k]).convert("RGB")).astype(int); jim = Image.open(JP[k])
        ok_formato = im.size == jim.size and im.mode == "RGB" and jim.convert("RGB").mode == "RGB"
        dif = (a != jp).any(-1); ys, xs = np.where(dif)
        # regiões alteradas em relação ao JP: legenda (linhas 62–77 nos ícones com legenda), créditos (PIC1, canto sup. esq.), palavra do círculo
        c = info["circulo"]; sp = info["linha_palavra_numero"]; r = c["raio"]
        circ = np.zeros(dif.shape, bool); Y, X = np.mgrid[0:dif.shape[0], 0:dif.shape[1]]
        circ[((X + 0.5 - c["cx"]) ** 2 + (Y + 0.5 - c["cy"]) ** 2) <= (r + 0.5) ** 2] = True
        palavra = circ & (Y <= sp); numero = circ & (Y > sp)
        legenda = np.zeros(dif.shape, bool)
        if rec in ("INSDIR_ICON0", "save_ICON0"):
            legenda[62:78] = True
        creditos = np.zeros(dif.shape, bool)
        if rec == "PIC1":
            creditos[0:45, 0:170] = True
        fora = dif & ~(palavra | legenda | creditos)
        num_alt = int((dif & numero & ~legenda).sum())
        res = dict(arquivo=str(v1.relative_to(OUT)), dimensoes=im.size, modo=im.mode, png_integro=True, formato_igual_JP=ok_formato,
                   px_diferentes_do_JP=int(dif.sum()), px_na_palavra_do_circulo=int((dif & palavra).sum()), px_na_legenda=int((dif & legenda).sum()),
                   px_nos_creditos=int((dif & creditos).sum()), px_alterados_FORA_dessas_regioes=int(fora.sum()), px_alterados_no_numero=num_alt,
                   destinos=DEST[rec], estado=ESTADO[rec])
        md5, sha = h(v1); res.update(md5=md5, sha256=sha)
        if rec != "PIC1":
            dst = FIN / f"{d}_{rec}_FINAL_APROVADO_22nov.png"
            if not dst.exists():
                shutil.copyfile(v1, dst); dst.chmod(0o444)
            assert h(dst) == (md5, sha); res["copia_aprovada"] = str(dst.relative_to(OUT))
        linhas.append((k, res)); print(k, {x: res[x] for x in ("dimensoes", "modo", "formato_igual_JP", "px_diferentes_do_JP", "px_na_palavra_do_circulo", "px_na_legenda", "px_nos_creditos",
                                                              "px_alterados_FORA_dessas_regioes", "px_alterados_no_numero", "md5")})
    # VB aprovada (estágio só-legenda, com o círculo 'Disc' original) — protegida como histórico aprovado
    vb = {}
    for d in ("D1", "D2"):
        p = C / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_ESCOLHIDA_VB_22nov.png"; p.chmod(0o444); vb[d] = dict(arquivo=str(p.relative_to(OUT)), md5=h(p)[0], sha256=h(p)[1])
    json.dump(dict(finais=dict(linhas), VB_legenda_aprovada=vb), open(FIN / "finais.json", "w"), ensure_ascii=False, indent=1, default=str)
    print("VB", vb)


if __name__ == "__main__":
    main()
