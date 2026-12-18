#!/usr/bin/env python3
"""Fase 14: monta as tabelas de entrega a partir dos dados de trabalho (somente leitura do projeto).

  BALOES_91.tsv, ALBUM_71.tsv, ENVPSP_SINCRONIZACAO.tsv, IMAGENS_TEXTO.tsv, INVENTARIO_RECURSOS_RESTANTES.tsv,
  PERMANECE_EM_JAPONES.tsv, CANDIDATA_RECURSOS/envpsp.tsv + MANIFESTO.tsv.
Rodar com build/fase14/raiz/build/venv/bin/python (forma dos balões pelo tukkomi.forma).
Revisão: toda a revisão linguística aqui é do Claude (IA); nenhuma é humana.
"""
import collections
import csv
import hashlib
import json
import shutil
import sys
from pathlib import Path

from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo")
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F14 = Path(__file__).resolve().parents[1]
R14 = ROOT / "build/fase14/raiz"
T = F14 / "_trabalho"
sys.path.insert(0, str(R14 / "ferramentas"))
import tukkomi  # noqa: E402
import construir  # noqa: E402

tukkomi.DIR = T / "tukkomi"
tukkomi._MOLDES = None
JP2 = ROOT / "build/imagens/disco2/jp"


def w(nome, cab, linhas):
    with open(F14 / nome, "w", encoding="utf-8", newline="") as f:
        wr = csv.writer(f, delimiter="\t", lineterminator="\n")
        wr.writerow(cab)
        wr.writerows(linhas)
    print(nome, len(linhas))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def testes():
    p = F14 / "TESTES_PPSSPP_F14.tsv"
    if not p.exists():
        return {}
    out = {}
    for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"):
        r["resultado"] = r["resultado_automatico"] + ("; visual (Claude): " + r["conferencia_visual_claude"]
                                                      if r["conferencia_visual_claude"] not in ("", "—") else "")
        out[r["recurso"]] = r
    return out


def main():
    ver = json.loads((F14 / "evidencias/verificacao_iso_f14.json").read_text(encoding="utf-8"))
    tst = testes()
    # ---------------- balões
    mapa = json.loads((T / "mapa_baloes.json").read_text(encoding="utf-8"))
    dec = json.loads((T / "baloes_decisoes.json").read_text(encoding="utf-8"))
    med = json.loads((T / "baloes_medidas.json").read_text(encoding="utf-8"))
    b0911 = {r["imagem"]: r for r in csv.DictReader(open(AP / "AUDITORIA_LINGUISTICA_09NOV/2b_BALOES_REPLICA_91.tsv",
                                                          encoding="utf-8"), delimiter="\t")}
    base = {}
    for l in (AP / "FASE13_REVISAO_EDITORIAL_AUTONOMA/_trabalho/base_2610.tsv").read_text(encoding="utf-8").split("\n")[1:]:
        if l:
            c = l.split("\t")
            base[(c[0], int(c[1]))] = c
    gim = {x["entrada"]: x for x in ver["gim_trocados"]}
    jan = collections.defaultdict(list)
    for j in mapa["janelas"]:
        jan[j["imagem"]].append(j)
    lin_b = []
    for k in mapa["nomes"]:
        js = jan[k]
        j0 = js[0]
        fala = next((f for f in j0["falas_com"] if f["jp"].startswith("京介") or f["jp"].startswith("加奈子")), j0["falas_com"][0])
        ref = (j0["cena"], fala["idx"])
        esc = base[ref][2] if ref in base else "oficial (fora das 2.610)"
        d = dec[k]
        m = med.get(k, {})
        g = gim.get(f"image_tukkomi/{k}.gim")
        forma = m.get("forma") or tukkomi.forma(Image.open(JP2 / f"image_tukkomi__{k}.gim.png").convert("RGBA"))
        t = tst.get(f"balão {k}", {})
        if d["pt"]:
            estado = "PT NA CANDIDATA (revisão linguística: Claude; sem revisão humana)"
            tec = (f"GIM P8 trocado (global + cópia da cena); erro de quantização médio {g['erro_medio']}" if g else "—")
        else:
            estado = "PENDENTE — fica o balão JP (fala de referência de conteúdo reservado; critério de conteúdo)"
            tec = "não trocado (= JP)"
        lin_b.append([k, forma, j0["cena"], " ".join(f"@{x['bloco']}" for x in js), j0["id"], b0911[k]["jp_balao"], d["en"],
                      f"@{fala['idx']}", fala["jp"], fala["pt"] or "", esc, b0911[k]["proposta_pt_balao"], b0911[k]["estado"],
                      d["pt"] or "", d["fundamento"], m.get("largura_tinta", ""), m.get("letra_fora_do_balao_px", ""), estado, tec,
                      t.get("resultado", "não testado no PPSSPP nesta rodada (amostragem)"), "não"])
    w("BALOES_91.tsv", ["imagem", "forma", "cena", "janelas_1400", "id_global", "jp_balao", "en_balao_iso_en", "fala_replica",
                        "fala_replica_jp", "fala_replica_pt", "escopo_da_fala", "proposta_0911", "estado_0911", "pt_final",
                        "fundamento", "largura_tinta_px", "letra_fora_do_balao_px", "estado_f14", "validacao_tecnica",
                        "teste_ppsspp", "revisao_humana"], lin_b)
    # ---------------- álbum
    alb = json.loads((T / "album_decisoes.json").read_text(encoding="utf-8"))
    amap = {o["n"]: o for o in json.loads((T / "album_mapa.json").read_text(encoding="utf-8"))}
    ta = tst.get("álbum", {})
    lin_a = []
    for n in sorted(alb, key=int):
        v = alb[n]
        o = amap[int(n)]
        cen = "; ".join(f"{c['cena']}({'oficial' if isinstance(c['escopo_2610'], str) else '/'.join(f'{a}:{b}' for a, b in c['escopo_2610'].items())})"
                        for c in o["cenas"])
        if v["pt"] and v["pt_atual"]:
            est = "JÁ TINHA PT (mantido)"
        elif v["pt"]:
            est = "PT NA CANDIDATA (revisão linguística: Claude; sem revisão humana)"
        else:
            est = "PENDENTE — fica o título JP (critério de conteúdo)"
        lin_a.append([n, v["jp"], v["en"], " ".join(o["cgs"]), cen, v["proposta_0911"], v["estado_0911"], v["pt"] or "",
                      v["caracteres"] or "", v["fundamento"], est,
                      "AlbumList.txt conferido na ISO (cp932 + acentos remapeados; resto do arquivo byte a byte)",
                      ta.get("resultado", "—"), "não"])
    w("ALBUM_71.tsv", ["n", "jp", "en_iso_en", "cgs", "cenas_da_cg(escopo)", "proposta_0911", "estado_0911", "pt_final",
                       "caracteres", "fundamento", "estado_f14", "validacao_tecnica", "teste_ppsspp", "revisao_humana"], lin_a)
    # ---------------- envpsp
    antes = {x["token"]: x for x in json.loads((T / "envpsp_antes.json").read_text(encoding="utf-8"))}
    dep = json.loads((T / "envpsp_depois.json").read_text(encoding="utf-8"))
    lin_e = []
    for x in dep:
        a = antes[x["token"]]
        if a["exibido"] == "PT" and x["token"] not in (2619, 6109):
            continue
        orig = "; ".join(f"{c}@{i}" for c, i, _t, _p in (x["cena"] or []))
        esc = sorted({base[(c, i)][2] if (c, i) in base else "oficial" for c, i, _t, _p in (x["cena"] or [])})
        if x["token"] in (2619, 6109):
            est = "JÁ PT (decisão L2/L3 da Fase 13; não sobrescrito)"
        elif a["exibido"] != "PT" and x["exibido"] == "PT":
            est = ("SINCRONIZADO (= título PT da cena; texto da cena sem revisão semântica do Claude: escopo OBJETIVA)"
                   if "OBJETIVA" in esc else "SINCRONIZADO (= título PT da cena)")
        else:
            est = "FICA JP — não traduzível (" + x["categoria"] + ")"
        lin_e.append([x["token"], x["jp"].replace("\n", "\\n"), x["en"] or "", a["pt"], x["pt"], orig, "/".join(esc),
                      construir.width(x["pt"], False) if x["pt"] else "", est])
    w("ENVPSP_SINCRONIZACAO.tsv", ["token", "jp", "en_referencia", "pt_antes", "pt_candidata", "cena@bloco", "escopo",
                                   "largura_u", "estado"], lin_e)
    # ---------------- imagens
    imed = json.loads((T / "img/medidas.json").read_text(encoding="utf-8"))
    est_iso = ver["imagens_com_texto_estado"]
    P = "PENDENTE DE REVISÃO VISUAL (04/11: o Mike não concordou com os resultados; revisão suspensa) — NÃO alterada na F14"
    IM = [
        ("ORN100 / ORN101 (image_ornament, image_main, CUT_ORN100/101)", "Records: escolha da abertura (blocos 1301)", "はい / いいえ", "Sim / Não",
         "peça única", "disco2_imagens.sim_nao (construtor)", P, "PT na candidata (desde a F11)", ""),
        ("CUT_ORN100–155", "cut-in de Record obtido", "Get!", "Pegou!", "só texto", "disco2_imagens (construtor)", P,
         "PT na candidata (desde a F11)", ""),
        ("ORN102–155 exceto 100/101 (ícones de Record) + SELO D12 = image_main/ORN154 (64×48) no canto da janela de Record",
         "janela de Record", "nomes de Record (ex.: ぼうぎょ)", "— (arte JP)", "ícone", "—",
         "APROVADO (decisão do Mike no Disco 1, 25/10: ícones de palavra-chave originais)",
         "JP por decisão (o nome do Record aparece em PT na barra de título: envpsp)",
         "D12 identificado: o 'selo' de TESTES_INSPECAO_V4 é o ícone pequeno do Record 54 (image_main/ORN154, 'ぼうぎょ'); "
         "coberto pela decisão de manter a arte JP dos ícones"),
        ("sg_title_select", "tela de título", "つづきから/はじめから/…", "Continuar/Novo jogo/…", "peça única", "construtor", P, "PT na candidata", ""),
        ("bd_mclear/bd_mcomp/bd_mlost/bd_mstart", "minijogo", "ミッション成功/…", "Missão Cumprida!/…", "peça única", "construtor", P, "PT na candidata", ""),
        ("bd_tmenu", "minijogo", "スタート/ヘルプ/やめる", "Iniciar/Ajuda/Sair", "peça única", "construtor", P, "PT na candidata", ""),
        ("bd_pmenu", "minijogo", "つづける/キャラ選択/…", "Continuar/Personagens/…", "peça única", "construtor", P, "PT na candidata", ""),
        ("bd_tbg", "minijogo", "■kise kae block kuzushi", "■quebra-blocos troca-roupa", "bilíngue", "construtor", P, "PT na candidata", ""),
        ("os_icon", "interface", "SELECT / SET? / SET!!", "ESCOLHA / USAR? / USOU!!", "só texto", "construtor", P, "PT na candidata", ""),
        ("sg_auto_skip", "interface", "■skip mode/…", "■modo pular/…", "só texto", "construtor", P, "PT na candidata", ""),
        ("CG300A", "fim das rotas (10 cenas, blocos 212)", "この物語はフィクションであり…", "Esta história é uma obra de ficção…", "só texto",
         "construtor", P, "PT na candidata", ""),
        ("fl_info / fl_info2 (image_main)", "Fluxograma", "インフォメーション", "Informações", "só texto", "construtor", P, "PT na candidata", ""),
        ("fl_info.gim.gz / fl_info2.gim.gz (image_title — a cópia usada nos Extras)", "Extras › Fluxograma", "インフォメーション", "Informações",
         "só texto", "F14: mesma imagem PT da cópia image_main (GIM idêntico no JP, md5)", "não listada no imagens_qa",
         "PT na candidata (fl_info.gim.gz já era PT desde a F11 pela versão do Disco 1; fl_info2.gim.gz NOVA na F14)",
         "revisão visual do mesmo painel = a do fl_info/fl_info2"),
        ("et_bg", "Extras (cabeçalho)", "…_おまけ", "…_Extras", "só a palavra おまけ", "construtor", P, "PT na candidata", ""),
        ("et_bg2", "Extras (2ª arte do cabeçalho)", "…_おまけ", "…_Extras", "só a palavra おまけ",
         "F14: método do et_bg, deslocamento (−55, 0) por correlação; paleta JP", "PENDENTE (posição não medida)", "PT na candidata (NOVA na F14)",
         f"alterados fora da área do cabeçalho: {imed.get('et_bg2.gim.gz', {}).get('alterados_fora_da_area_do_cabecalho')}"),
        ("CG302A, CG303A–CG305A, CG307A–CG311A (cartões de troca de ponto de vista)", "início de cenas (blocos 212: 26 usos)",
         "Changing Perspective / <nome> View / Another Story if route / an intermission",
         "Mudança de perspectiva / Visão do(a) <nome> / História alternativa / um interlúdio", "texto sobre a faixa (inglês no próprio JP)",
         "F14: remoção por interpolação na faixa + Noto Sans JP Medium com a sombra do JP; paleta JP", "PENDENTE (termo a decidir)",
         "PT na candidata (NOVAS na F14)", "decisão do termo: 'Get!' → 'Pegou!' (Disco 1) = inglês do JP também traduzido"),
        ("CG301A, CG306A", "NÃO EXIBIDAS (nenhum bloco 212/213 as usa)", "Another Story if route / 沙織 View", "—", "—", "—", "—",
         "JP (não aparecem no jogo)", "sem efeito no jogo"),
        ("CG312A (título da rota do Daisuke)", "início das cenas _JDAI (8 usos)", "高坂大介のぼっこぼこ人生相談室 (caligrafia a pincel)",
         "proposta NÃO aplicada: 'Sala de Conselhos de Vida na Porrada de Kousaka Daisuke'", "peça única (logotipo)", "—", "PENDENTE",
         "JP", "não reconstruível com segurança nesta rodada: logotipo em pincel sobre papel texturizado; exige fonte de pincel "
               "compatível e recriação da composição (padrão de imagens do CLAUDE.md)"),
        ("bd_thelp01", "minijogo (ajuda)", "10 linhas de ajuda", "texto de ajuda PT", "só texto",
         "PT aprovada do Disco 1 (arte JP idêntica pixel a pixel)", "PENDENTE (registro desatualizado)", "PT na candidata (desde a F11)",
         "o imagens_qa a dava como pendente, mas o construtor já aplica a versão do Disco 1"),
        ("os01–os07 (cartões de personagem)", "Extras / seleção (image_title)", "桐乃/黒猫/沙織/麻奈実/あやせ/加奈子/瀬菜 (vertical, branco)",
         "Kirino/Kuroneko/Saori/Manami/Ayase/Kanako/Sena (nomes como nas cenas)", "nome sobre a ilustração", "—", "PENDENTE", "JP",
         "não reconstruível com segurança nesta rodada: os kanji ficam sobre a arte das personagens (roupa/cabelo); remover exige "
         "reconstrução de ilustração; a versão EN não pode ser usada (--base-jp: nada da ISO inglesa entra)"),
        ("bd_smenu", "minijogo (seleção de personagem)", "桐乃/黒猫/沙織/麻奈実/あやせ/加奈子/瀬菜/？？？ sobre ornamentos roxos",
         "Kirino/Kuroneko/…/???", "texto sobre ornamento", "—", "PENDENTE", "JP",
         "o gerador do Disco 1 apaga os ornamentos e troca Sena por Index; refazer exige reconstruir os ornamentos sob os kanji"),
        ("et_icon / et_icon2 (rótulos dos ícones dos Extras)", "Extras", "着せ替えブロック崩し/アルバム/ミュージック/シーンリスト/フローチャート/O.R.E.リスト (+ おまけシナリオ)",
         "proposta: QUEBRA-BLOCOS TROCA-ROUPA / ÁLBUM / MÚSICAS / CENAS / FLUXOGRAMA / LISTA O.R.E. (termos do Disco 1)",
         "rótulos 7–8 px", "—", "PENDENTE (et_icon2 fora do inventário)", "JP",
         "o Disco 1 centrou os rótulos pelos blocos amarelos MEDIDOS no PPSSPP; no Disco 2 os ícones e posições mudam (6–7 ícones): "
         "falta medir a tela (captura dos Extras desta fase: capturas/testes/f14_extras_album)"),
        ("bd_gbg / bd_sbg (minijogo, painel lateral)", "minijogo", "block / 残", "proposta: blocos / restam", "texto em círculo",
         "—", "fora do inventário anterior", "JP", "não feito nesta rodada"),
        ("CG201C", "_KIFK_0002A @123/@124", "ギャー", "AAAI~", "onomatopeia sobre o balão de pensamento",
         "F14: remoção pela mediana local do branco do balão + M PLUS Rounded Black com degradê do JP; paleta JP", "PENDENTE",
         "PT na candidata (NOVA na F14)", f"alterados fora da área: {imed.get('CG201C.gim', {}).get('alterados_fora_da_area')}"),
        ("CG226B", "_CKUR_0010A @119/@120 (purikura)", "大好き ×2 (à mão, rosa/vermelho, sobre a foto)", "proposta: 'Te adoro'", "letra à mão sobre a ilustração",
         "—", "PENDENTE (tradução humana)", "JP",
         "romance (agora no escopo de leitura), mas a letra à mão sobre a foto exige reconstrução da ilustração; não feito"),
    ]
    lin_i = []
    for r in IM:
        t = next((v for k, v in tst.items() if k.startswith("imagem ") and k[7:] in r[0]), {})
        lin_i.append(list(r) + [t.get("resultado", "—"), "não"])
    w("IMAGENS_TEXTO.tsv", ["recurso", "onde_aparece", "jp", "pt", "composicao", "metodo", "estado_imagens_qa_anterior",
                            "estado_na_candidata_f14", "observacao", "teste_ppsspp", "revisao_humana"], lin_i)
    # ---------------- permanece em japonês
    lin_p = []
    for r in lin_b:
        if not r[13]:
            lin_p.append(["balão de réplica", r[0], r[5], "fala de referência de conteúdo reservado (escopo OBJETIVA): critério de "
                                                            "conteúdo do projeto", "revisão humana especializada"])
    for r in lin_a:
        if not r[7]:
            lin_p.append(["título do Álbum", f"n={r[0]}", r[1], r[9], "revisão humana especializada"])
    for r in IM:
        if r[7].startswith("JP"):
            lin_p.append(["imagem", r[0], r[2], r[8], "próxima rodada de imagens" if "NÃO EXIBIDAS" not in r[1] else "nenhum (não exibida)"])
    lin_p.append(["Fluxograma (map.dat)", "string do nó", "彼方のマンション。",
                  "não está em nenhuma cena nem no envpsp — as duas fontes que o fluxograma.py lê; pôr PT exige mudar a ferramenta "
                  "(proposta: 'O apartamento da Kanata.')", "autorização para ampliar fluxograma.py"])
    cats = collections.Counter(x["categoria"] for x in dep if x["exibido"] == "JP")
    for c, n in sorted(cats.items()):
        lin_p.append(["envpsp", f"{n} strings", c, "não traduzível / igual ao JP (FORMATOS §7; mesmo tratamento do Disco 1)", "nenhum"])
    w("PERMANECE_EM_JAPONES.tsv", ["tipo", "recurso", "jp", "por_que", "proximo_passo"], lin_p)
    # ---------------- inventário
    nb = sum(1 for r in lin_b if r[13])
    na_ = sum(1 for r in lin_a if r[7] and r[10].startswith("PT NA"))
    ns = sum(1 for r in lin_e if r[8].startswith("SINCRONIZADO"))
    ni = sum(1 for r in IM if "NOVA" in r[7])
    inv = [
        ["balões de réplica", 91, nb, 91 - nb, "BALOES_91.tsv", "82 PT: 53 propostas de 09/11 mantidas + 6 ajustadas ao "
         "diálogo + 19 de 'RESERVADO' (falas de romance/neutras, escopo lido na F13; 'Lolicon' pelo termo da F13) + 4 de "
         "'DECISÃO HUMANA' resolvidas pelo contexto; 9 pendentes (falas de conteúdo reservado)"],
        ["títulos do Álbum", 71, 58, 13, "ALBUM_71.tsv", "57 novos + 1 que já tinha PT; 13 pendentes (conteúdo reservado)"],
        ["títulos de cena no envpsp", 232, 232, 0, "ENVPSP_SINCRONIZACAO.tsv", f"{ns} sincronizados agora + 6109 (F13); 2619 = resumo (F13)"],
        ["metadados do envpsp", 584, 0, 584, "ENVPSP_SINCRONIZACAO.tsv", "não traduzíveis (nomes de arquivo, códigos, números, "
         "música em inglês, ON/OFF, Ｎｏ．) — iguais ao Disco 1"],
        ["imagens com texto (fila imagens_qa + fora dela)", len(IM), sum(1 for r in IM if r[7].startswith("PT")),
         sum(1 for r in IM if r[7].startswith("JP") and "decisão" not in r[7] and "não aparecem" not in r[7]), "IMAGENS_TEXTO.tsv",
         f"{ni} recursos NOVOS na F14 (13 arquivos: 9 cartões, CG201C, et_bg2, 2 fl_info .gim.gz); os já gerados antes ficam "
         "como estavam (revisão visual suspensa); JP por decisão: ícones de Record (= selo D12); não exibidas: CG301A/CG306A; "
         "pendentes: CG312A, CG226B, os01–07, bd_smenu, et_icon/et_icon2, bd_gbg/bd_sbg"],
        ["Fluxograma", 251, 250, 1, "PERMANECE_EM_JAPONES.tsv", "1 string fora das fontes da ferramenta"],
    ]
    w("INVENTARIO_RECURSOS_RESTANTES.tsv", ["recurso", "total", "em_pt_na_candidata", "pendentes", "tabela", "nota"], inv)
    # ---------------- candidata
    C = F14 / "CANDIDATA_RECURSOS"
    shutil.copy2(R14 / "traducao/disco2/sistema/envpsp.tsv", C / "envpsp.tsv")
    man = []
    for p in sorted(C.rglob("*")):
        if p.is_file() and p.name != "MANIFESTO.tsv":
            rel = p.relative_to(C)
            if rel.parts[0] == "baloes":
                b = JP2 / f"image_tukkomi__{p.name[:-8]}.gim.png"
            elif rel.parts[0] == "imagens":
                nm = p.name[:-4]
                b = next(iter(sorted(JP2.glob(f"*__{nm}.png"))), None)
            elif p.name == "album.tsv":
                b = ROOT / "traducao/disco2/sistema/album.tsv"
            elif p.name == "envpsp.tsv":
                b = AP / "FASE13_REVISAO_EDITORIAL_AUTONOMA/CANDIDATA_EDITORIAL/envpsp.tsv"
            else:
                b = None
            man.append([str(rel), sha(p), str(b.relative_to(ROOT)) if b else "", sha(b) if b else ""])
    with open(C / "MANIFESTO.tsv", "w", encoding="utf-8", newline="") as f:
        wr = csv.writer(f, delimiter="\t", lineterminator="\n")
        wr.writerow(["arquivo", "sha256", "base", "sha256_base"])
        wr.writerows(man)
    print("MANIFESTO", len(man))


if __name__ == "__main__":
    main()
