#!/usr/bin/env python3
"""D2 — 9 balões reservados: cadeia COMPLETA do padrão aprovado dos balões PT do Disco 2 (a mesma que produziu os 81 aprovados do manifesto):
  1. ferramentas/tukkomi.py (raiz F14, sem alteração): limpar() + desenhar_linha()  → candidatas/d2/baloes_reservados_29nov/<NOME>.gim.png
     (gerado por baloes_reservados_d2_29nov.py; intermediário, mantido);
  2. PNG → GIM P8 no formato do JP (oreimo_core.scene_images.encode_to_gim — o mesmo do construtor/F14) → decodificado (≤ 256 cores),
     como os PNG da F14 que entraram nas correções de 13/11;
  3. ETAPA_GRAFICA_CONJUNTA_13NOV/scripts/corrigir_anel_baloes_d2.py: anel das letras verde (D1) → laranja do balão do D2 (curva s→laranja);
  4. ETAPA_GRAFICA_CONJUNTA_13NOV/scripts/corrigir_degrade_baloes.py: degradê de alfa do miolo branco igual ao JP (moldes da forma, disco 2).
  5. (01/12) faixa branca: ajuste do degradê sobre o alfa sem P8 na área do texto (faixa_branca_baloes_01dez.aplicar);
  6. (01/12) fio/mancha no miolo translúcido fora do lettering → forma do degradê da saída sem P8 (fundo_bordas_baloes_01dez.aplicar);
  7. (01/12) resíduo verde da conversão (P8 antes da cor; verde do limpar() do D1) → cor do JP / branco vizinho / curva laranja (residuo_verde_baloes_01dez.aplicar);
  8. (01/12) contorno original intacto = RGBA do JP; ilhas, furos e fios de 1 px (acabamento_cadeia_01dez.aplicar).
Funções importadas dos scripts aprovados, sem cópia nem mudança. Saída: final_01dez/<NOME>.png (ou $OREIMO_SAIDA_FINAL);
OREIMO_FAIXA_LEGADA=1 → final/<NOME>_v1.png byte a byte (29/11).
Rodar com build/venv/bin/python."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
R = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(R / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3")); sys.path.insert(0, str(R / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts"))
import sobrepor_manifesto as S  # noqa: E402  (encode_to_gim, gim_rgba, folhas, bruto, peek_format)
import corrigir_anel_baloes_d2 as AN  # noqa: E402
import corrigir_degrade_baloes as DG  # noqa: E402
E = R / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"; ETAPA1 = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/baloes_reservados_29nov"
import os  # noqa: E402
# 01/12 (origem da faixa branca): a quantização P8 (etapa 2) vem ANTES do ajuste do degradê (etapa 4) e deixa o branco do texto em 2 níveis →
# faixa horizontal sob o texto. Etapa 5 (padrão): o mesmo ajuste do degradê sobre o alfa SEM P8 da saída do tukkomi, só nos pixels brancos da área
# do texto (faixa_branca_baloes_01dez.aplicar). OREIMO_FAIXA_LEGADA=1 reproduz byte a byte as saídas de 29/11 (final/<NOME>_v1.png); sem ela, etapas 5 a 8.
FAIXA_LEGADA = os.environ.get("OREIMO_FAIXA_LEGADA") == "1"
OUT = Path(os.environ["OREIMO_SAIDA_FINAL"]) if os.environ.get("OREIMO_SAIDA_FINAL") else (ETAPA1 / ("final" if FAIXA_LEGADA else "final_01dez"))
OUT.mkdir(exist_ok=True)
FORMA = {"oval": 0, "espinho": 1}


def main():
    med1 = json.loads((ETAPA1 / "medidas.json").read_text(encoding="utf-8"))
    folhas = S.folhas((R / "build/extraido/disco2_jp/RES.DAT").read_bytes())
    lar = AN.curva(); mod = {}
    for f in (0, 1):
        mj = np.array(Image.open(E / f"_trabalho/modelos_balao/forma_{f:02d}_disco2.png").convert("RGBA")).astype(int)
        mp = np.array(Image.open(E / f"_trabalho/modelos_balao/forma_{f:02d}_disco2_PT.png").convert("RGBA")).astype(int)
        aj, rj = DG.completo(mj); ap, rp = DG.completo(mp); mod[f] = (aj, ap, rj & rp)
    res = {}
    for nome, m in med1.items():
        jpgim = S.bruto(folhas[f"image_tukkomi/{nome}.gim"]); fmt = S.peek_format(jpgim)
        jp = np.array(Image.open(R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA"))
        g, aviso = S.encode_to_gim((ETAPA1 / f"{nome}.gim.png").read_bytes(), fmt); p = S.gim_rgba(g)          # etapa 2
        c = p[..., :3].astype(float)                                                                                    # etapa 3 (como AN.main)
        verde = (c[..., 1] > c[..., 0] + 8) & (c[..., 1] > c[..., 2] + 8) & (p[..., 3] > 0); verde &= ~(p == jp).all(2)
        o = p.copy()
        if verde.any():
            v = c[verde]; u = v[:, 2] / 255; t = np.clip((v[:, 0] - 165 * u) / 90, 0.05, 1.2); s = np.clip(u / t, 0, 1)
            o[verde, :3] = np.clip(lar(s) * t[:, None], 0, 255).round().astype(np.uint8)
        f = FORMA[m["forma"]]; aj, ap, reg = mod[f]                                                                     # etapa 4 (como DG.main)
        al = o[..., 3].astype(float); branco = (o[..., :3].min(2) >= 245) & reg & (al >= 100)
        cov = np.clip((al - ap) / np.maximum(255 - ap, 1), 0, 1); novo = np.clip(aj + cov * (255 - aj), 0, 255).round().astype(np.uint8)
        q = o.copy(); q[branco, 3] = novo[branco]
        if not FAIXA_LEGADA:                                                                                        # etapa 5 (01/12)
            import faixa_branca_baloes_01dez as FB
            inter = np.array(Image.open(ETAPA1 / f"{nome}.gim.png").convert("RGBA")).astype(int)
            q = FB.aplicar(nome, q.astype(int), inter)[0].astype(np.uint8)
            import fundo_bordas_baloes_01dez as FD                                                                  # etapa 6 (01/12)
            q = FD.aplicar(nome, q.astype(int))[0].astype(np.uint8)
            import residuo_verde_baloes_01dez as RV                                                                 # etapa 7 (01/12)
            limpo = np.array(FB.BR.tukkomi.limpar(FB.BR.tukkomi.png_jp(nome))[0])
            q = RV.aplicar(q, inter.astype(np.uint8), jp, lar, FD.area_texto(nome)[0], limpo)[0]
            import acabamento_cadeia_01dez as AB                                                                    # etapa 8 (01/12)
            q = AB.aplicar(nome, q, inter, jp)
        dst = OUT / f"{nome}_v1.png" if FAIXA_LEGADA else OUT / f"{nome}.png"
        if dst.exists():
            assert np.array_equal(np.array(Image.open(dst).convert("RGBA")), q), f"{dst} já existe com outro conteúdo"
        else:
            Image.fromarray(q, "RGBA").save(dst); dst.chmod(0o444)
        g2, av2 = S.encode_to_gim(dst.read_bytes(), fmt); d2 = S.gim_rgba(g2); vis = (q[..., 3] > 0) | (d2[..., 3] > 0)
        qi = q.astype(int); verde_rest = int(((qi[..., 1] > qi[..., 0] + 8) & (qi[..., 1] > qi[..., 2] + 8) & (qi[..., 3] > 0) & ~(q == jp).all(2)).sum())   # (int: sem estouro de 8 bits)
        b = dst.read_bytes()
        res[nome] = dict(pt=m["pt"], forma=m["forma"], cores=int(len(np.unique(q.reshape(-1, 4), axis=0))), anel_repintado_px=int(verde.sum()), verde_restante_px=verde_rest,
                         degrade_alfa_px=int((q[..., 3] != o[..., 3]).sum()), gim_quantizacao=bool(av2), gim_ciclo_px=int(((d2 != q).any(-1) & vis).sum()),
                         largura_tinta=m["largura_tinta"], letra_fora_do_balao_px=m["letra_fora_do_balao_px"], md5=hashlib.md5(b).hexdigest(), sha256=hashlib.sha256(b).hexdigest())
        print(nome, m["pt"], "|", {k: v for k, v in res[nome].items() if k not in ("pt", "md5", "sha256")})
    (OUT / "medidas_final.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
