#!/usr/bin/env python3
"""Auditoria JP × EN × PT-BR (17/11) — PASSO 5: inventário final por disco (todas as texturas em que o EN difere do JP + as fontes
de imagem fora do RES.DAT: first.dat, ICON0/PIC1, vídeos). Classes: RESOLVIDO · PRESERVADO INTENCIONALMENTE · NOVA PENDÊNCIA ·
REQUER CONFIRMAÇÃO VISUAL · SEM CONTEÚDO TEXTUAL RELEVANTE. A classe final de cada caso especial foi conferida nas folhas
(folhas/D2_*.png, dados/first_dat/, folha de ICON0/PIC1).
  python3 inventario.py → INVENTARIO_D1.tsv, INVENTARIO_D2.tsv, RESUMO.tsv
"""
import csv, re
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
ICONES = {"102": ("中学生", "MIDDLE SCHOOLER", "Aluna do fundamental (envpsp 2590)"), "103": ("高校生", "HIGH SCHOOLER", "Aluna do ensino médio (envpsp 2593)"),
          "120": ("理性 × 本能", "reason × INSTINCT", "Seguir o instinto (envpsp 2655)"), "123": ("うふ〜ん", "Ufuu~n", "—"),
          "124": ("あは〜ん", "Ahaa~n", "—"), "126": ("オタクっ娘あつまれ〜", "Otaku Girls Unite", "Garotas Otaku, Juntem-se! (envpsp 2676)"),
          "146": ("ロリコン", "LOLICON", "Lolicon (envpsp 2741)"), "149": ("腐", "ROTTEN", "Porque ela é podre. (envpsp 2753)"),
          "155": ("ひっさつわざ", "Special Move", "GOLPE ESPECIAL (envpsp 2771)")}
CG_VIEW = {"CG303A": "京介", "CG304A": "桐乃", "CG305A": "黒猫", "CG308A": "麻奈実", "CG309A": "あやせ", "CG310A": "加奈子", "CG311A": "瀬菜"}
CAMPOS = ["disco", "identificador", "arquivo", "texto_jp", "texto_en", "estado_ptbr", "traducao_en_nao_aproveitada", "candidata_aprovada",
          "preservacao_intencional", "necessidade_real", "classe", "evidencia"]


def linha(**k):
    return {c: k.get(c, "") for c in CAMPOS}


def main():
    res = Counter()
    for d in ("1", "2"):
        out = []
        for r in csv.DictReader(open(OUT / f"dados/estado_d{d}.tsv", encoding="utf-8"), delimiter="\t"):
            ch, cl, nome = r["chave"], r["classe_proposta"], r["nome"]
            ev = f"{r['png_jp']} | {r['png_en']} | {r['png_build_pt']}"
            balao = nome.startswith("TK") or "/image_tukkomi/" in "/" + ch or re.match(r"[A-Z]{4}_\d{4}T[A-Z]", nome)
            base = dict(disco=d, identificador=ch, arquivo=r["caminho_exemplo"], evidencia=ev)
            k = re.search(r"ORN(\d+)", nome)
            if cl == "RESOLVIDO" and not (k and k.group(1) in ICONES and ch.startswith("image_cutin")):
                cand = r["pt_detalhe"]
                out.append(linha(**base, texto_jp="(balão de réplica — ver PNG)" if balao else "", texto_en="(ver PNG)",
                                 estado_ptbr=("candidata aprovada (manifesto) — entra na integração" if r["pt_fonte"] == "manifesto"
                                              else "traduzida pelo construtor oficial (último build: " + r["build_pt"] + ")"),
                                 candidata_aprovada=cand, necessidade_real="não", classe="RESOLVIDO"))
            elif cl == "PRESERVADO":
                out.append(linha(**base, texto_jp="(ver PNG)", texto_en="(ver PNG)", estado_ptbr="JP (intencional)",
                                 traducao_en_nao_aproveitada="sim, por decisão", preservacao_intencional=r["preservacao"],
                                 necessidade_real="não (revisão específica de conteúdo)" if balao else "não (recurso não usado)",
                                 classe="PRESERVADO INTENCIONALMENTE"))
            elif cl == "VER":
                tj = "ギャ〜" if "CG201C" in nome else (f"{CG_VIEW[nome[:6]]} View" if nome[:6] in CG_VIEW else
                     ("話をそらすな" if "KIFK_0028TD" in nome else ("…おまけ" if "et_bg2" in nome else ("インフォメーション" if "fl_info2" in nome else ""))))
                te = "GYA~" if "CG201C" in nome else (f"(nome) View" if nome[:6] in CG_VIEW else
                     ("Don't change the subject!" if "KIFK_0028TD" in nome else ("(romanização do título)" if "et_bg2" in nome else ("Information" if "fl_info2" in nome else ""))))
                out.append(linha(**base, texto_jp=tj, texto_en=te, estado_ptbr="traduzida pelo construtor oficial do D2 (disco2_imagens.py; último build: PT)",
                                 candidata_aprovada="gerada no build (fora do manifesto)", necessidade_real="não — só registrar no manifesto",
                                 classe="RESOLVIDO"))
            elif k and k.group(1) in ICONES:
                jp, en, ptn = ICONES[k.group(1)]
                tipo = "cut-in (arte do ícone + 'Pegou!' final)" if ch.startswith("image_cutin") else ("ícone 128×128 (Lista O.R.E.)" if "ornament" in ch else "ícone pequeno 64×48")
                out.append(linha(**base, texto_jp=jp, texto_en=en,
                                 estado_ptbr="JP" + (" na arte; 'Pegou!' já em PT" if ch.startswith("image_cutin") else ""),
                                 traducao_en_nao_aproveitada="SIM", preservacao_intencional="só 'por analogia' ao D1 (no D1 o EN também manteve os ícones em JP)",
                                 necessidade_real=f"DECISÃO DO MIKE — {tipo}; nome PT do Record no texto: {ptn}", classe="NOVA PENDÊNCIA"))
        if d == "1":
            out.append(linha(disco="1", identificador="ICON0.PNG (raiz da ISO)", arquivo="/PSP_GAME/ICON0.PNG", texto_jp="インストールデータ",
                             texto_en="INSTALL DATA", estado_ptbr="JP (a ISO PT usa a base JP; o construtor não troca o ICON0)",
                             traducao_en_nao_aproveitada="SIM", necessidade_real="DECISÃO DO MIKE (ícone do jogo no menu do PSP)",
                             classe="NOVA PENDÊNCIA", evidencia="build/extraido/disco1_{jp,en}/ICON0.PNG"))
        out.append(linha(disco=d, identificador="first.dat logo/tt_cesa.gim", arquivo="/PSP_GAME/USRDIR/first.dat · logo/tt_cesa.gim",
                         texto_jp="ご注意 (aviso legal de direitos autorais, art. 113 da lei JP — tela de abertura)",
                         texto_en=("(o EN manteve o JP)" if d == "1" else "substituído pela tela de créditos da tradução inglesa (Rinjinbu)"),
                         estado_ptbr="JP (first.dat da base JP; nunca inventariado: o levantamento anterior só leu o RES.DAT)",
                         traducao_en_nao_aproveitada="não (o EN não traduziu: trocou por créditos)" if d == "2" else "não",
                         necessidade_real="DECISÃO DO MIKE (traduzir o aviso, manter em JP, ou outra solução)", classe="NOVA PENDÊNCIA",
                         evidencia=f"dados/first_dat/ (D2: JP|EN lado a lado)"))
        out.append(linha(disco=d, identificador="PIC1.PNG (raiz da ISO)", arquivo="/PSP_GAME/PIC1.PNG", texto_jp="(logotipo e copyright)",
                         texto_en="+ 'English Fan Translation by Rinjinbu Translations'", estado_ptbr="JP (sem texto a traduzir)",
                         necessidade_real="não (o EN só acrescentou créditos)", classe="SEM CONTEÚDO TEXTUAL RELEVANTE",
                         evidencia="build/extraido/disco{1,2}_{jp,en}/PIC1.PNG"))
        if d == "1":
            for v in ("OIP_GEB01.pmf", "OIP_GEB02.pmf"):
                out.append(linha(disco="1", identificador=v, arquivo=f"/PSP_GAME/USRDIR/{v}", texto_jp="(vídeo)", texto_en="legendado",
                                 estado_ptbr="legenda PT aprovada (build/video_aprovado)", necessidade_real="não", classe="RESOLVIDO"))
            out.append(linha(disco="1", identificador="TKD0080E.gim (só no EN)", arquivo="script/DSAO_0080T/…/TKD0080E.gim", texto_jp="(não existe no JP)",
                             texto_en="balão extra do EN", estado_ptbr="não usado (a ISO PT usa o RES.DAT JP)", necessidade_real="não",
                             classe="SEM CONTEÚDO TEXTUAL RELEVANTE"))
        else:
            out.append(linha(disco="2", identificador="vídeos (OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA)", arquivo="/PSP_GAME/USRDIR/*.pmf",
                             texto_jp="(vídeo)", texto_en="idênticos ao JP", estado_ptbr="JP (o EN também não legendou)", necessidade_real="não",
                             classe="SEM CONTEÚDO TEXTUAL RELEVANTE"))
        with open(OUT / f"INVENTARIO_D{d}.tsv", "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=CAMPOS, delimiter="\t"); w.writeheader(); w.writerows(out)
        c = Counter(r["classe"] for r in out); res[d] = c
        print(f"D{d}: {len(out)} linhas", dict(c))
    with open(OUT / "RESUMO.tsv", "w", encoding="utf-8") as fh:
        fh.write("disco\tclasse\tquantidade\n")
        for d, c in res.items():
            for k, v in sorted(c.items()):
                fh.write(f"{d}\t{k}\t{v}\n")


if __name__ == "__main__":
    main()
