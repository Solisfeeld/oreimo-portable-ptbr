#!/usr/bin/env python3
"""Fase 13: resolve as 56 decisões, aplica as alterações editoriais numa CANDIDATA ISOLADA e registra tudo.

Fonte de texto: raiz isolada da Fase 11 (= ISO de ensaio validada nas Fases 11–12: 2.567 importadas + 43 V4 + 7 restauradas
+ construtor com o patch dos Records), envpsp oficial e COPIA_RESTAURADA_2610 (leitura crua). Nenhum arquivo oficial é
escrito. Cada troca é CONDICIONADA: o trecho antigo tem de existir exatamente uma vez no texto atual; senão, aborta.

Saídas (pasta da Fase 13): DECISOES_56_RESOLVIDAS.tsv, ALTERACOES_EDITORIAIS.tsv,
CANDIDATA_EDITORIAL/{cenas/*.txt (269), envpsp.tsv, CONSOLIDADO_CANDIDATO_2610.tsv, MANIFESTO.tsv}
"""
import csv
import hashlib
import re
import shutil
import struct
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F13 = Path(__file__).resolve().parents[1]
R11 = ROOT / "build/fase11/raiz"
CAND = F13 / "CANDIDATA_EDITORIAL"
sys.path.insert(0, str(R11 / "ferramentas"))
import construir  # noqa: E402
import oreimo_script as osc  # noqa: E402
import tradfile  # noqa: E402

csv.field_size_limit(10 ** 8)

# --------------------------------------------------------------------------------------------- alterações (troca condicionada)
# (id_origem, cena, idx, trecho_antigo, trecho_novo, justificativa, fontes)   — idx = índice JP da unidade (chave do projeto)
DIV6 = {r["n"]: r for r in csv.DictReader(open(AP / "RECUPERACAO_INTEGRIDADE_09NOV/DIVERGENCIAS_43.tsv", encoding="utf-8"),
                                          delimiter="\t")}["6"]
D0711 = {(r["cena"], r["idx"]): r for r in csv.DictReader(open(AP / "DECISOES_PENDENTES_07NOV.tsv", encoding="utf-8"),
                                                          delimiter="\t")}
EDITS = [
    ("E04", "_CKUR_0018A", 73, None, DIV6["3_proposta_texto_completo"],
     "#6: proposta (ordem do JP: 俺の目に antes de 布を); no integrado, 'nos meus olhos' podia ligar-se a 'que estava por perto'",
     "DECISOES_EDITORIAIS_09NOV §1 #6; DIVERGENCIAS_43 (3_proposta_texto_completo)"),
    ("S06+S11", "_DSAO_0030A", 153, 'as kouhais te chamam de "senpai do assédio"', 'os kouhais te chamam de "Veterano do Assédio"',
     "apelido padronizado (GLOSSARIO l.276; nome do Record, envpsp 2745/2748); 後輩たち não tem gênero no JP: masculino genérico "
     "'os kouhais' (forma 'kouhai' é a do Disco 2, 13 usos)", "TABELA_DECISOES S06/S11; GLOSSARIO l.276"),
    ("S07", "_GSEN_0029E", 38, "o senpai do assédio", "o Veterano do Assédio", "apelido padronizado", "TABELA_DECISOES S07"),
    ("S08", "_GSEN_0000A", 82, "seu senpai assediador", "seu Veterano do Assédio", "apelido padronizado (セクハラ先輩)", "TABELA_DECISOES S08"),
    ("S10", "_GSEN_0018A", 21, "veterano do assédio", "Veterano do Assédio", "grafia do apelido com maiúsculas, como nas outras ocorrências",
     "TABELA_DECISOES S10"),
    ("M1", "_DSAO_0019A", 124, "minha maninha①", "minha mana①",
     "お姉ちゃん = irmã MAIS VELHA; 'minha maninha' lê-se irmã mais nova; a Saori chama a Kaori de 'mana' nas mesmas cenas",
     "TABELA_DECISOES M1; DECISOES_EDITORIAIS §3c"),
    ("N1", "_FAYA_0028A", 55, "o vendedor falou", "a vendedora falou", "店員: voz feminina (2 métodos de F0) + EN 'she'", "N1"),
    ("N1", "_FAYA_0028A", 69, "o que o vendedor disse", "o que a vendedora disse", "idem", "N1; DECISOES_PENDENTES_07NOV"),
    ("N1", "_FAYA_0028A", 74, "a expressão do vendedor passou", "a expressão da vendedora passou", "idem (1ª parte)", "N1"),
    ("N1", "_FAYA_0028A", 74, "e ele se recolheu", "e ela se recolheu", "idem (2ª parte)", "N1"),
    ("REV-L07", "_FAYA_0028A", 73, "Opa, com licença.", "Opa, me desculpem.",
     "おや、これは失礼 = desculpa pela suposição errada; 'com licença' sugere pedir licença pra sair (que só acontece na @74)",
     "REVISAO_INDIVIDUAL L07"),
    ("M2", "_GSEN_0016A", 15, "maninho?", "mano?", "vocativo お兄ちゃん da Sena unificado em 'mano'", "M2"),
    ("M2", "_GSEN_0016A", 29, "maninho,", "mano,", "idem", "M2"),
    ("M2", "_GSEN_0016A", 47, "Maninho, que nojo!", "Mano, que nojo!", "idem", "M2"),
    ("M2", "_GSEN_0016A", 74, "maninho......", "mano......", "idem", "M2"),
    ("M2", "_GSEN_0016A", 119, "Maninho, fica quieto.", "Mano, fica quieto.", "idem", "M2"),
    ("M2", "_GSEN_0016A", 136, "Chega, maninho!", "Chega, mano!", "idem", "M2"),
    ("M2", "_GSEN_0017T", 17, "maninho......!", "mano......!", "idem", "M2"),
    ("M2", "_GSEN_0012A", 114, "Irmãozinho,", "Mano,", "'irmãozinho' = irmão mais novo: erro de sentido (o Akagi é o mais velho); vocativo unificado", "M2"),
    ("M2", "_GSEN_0016A", 122, "o maninho pode", "o meu irmão pode",
     "uso referencial: padrão da Sena = 'meu irmão' (61 usos); troca só do termo (unidade de conteúdo reservado)", "M2"),
    ("M2", "_GSEN_0002A", 44, "o Onii-chan", "o meu irmão", "uso referencial: padrão 'meu irmão' (61 usos)", "M2"),
    ("K10", "_KIFK_0012A", 382, "......Então o coração da Kuroneko-shi foi engolido pelas trevas por culpa do Kyousuke-shi, deveras.",
     "Então o coração da Kuroneko-shi foi engolido pelas trevas por culpa do Kyousuke-shi, deveras?",
     "でござるか = constatação em pergunta (o Kyousuke responde 'É, deve ser isso mesmo'); o '......' inicial não está no JP",
     "DECISOES_PENDENTES_07NOV; TABELA K10"),
    ("K12", "_KIFK_0022A", 98, "Pai, quando foi", "Quando foi",
     "o vocativo 'Pai' já está na fala anterior (@97 親父さあ → 'Pai, sabe......'); regra de não acrescentar", "TABELA K12"),
    ("K13", "_CKUR_0000A", 330, "...... só isso.", "...... brincadeira.", "なんてね = recuo brincalhão ('brincadeira')", "TABELA K13"),
    ("K14", "_CKUR_0003A", 197, "Eu também gosto desse seu lado, sabia?", "Gosto desse seu lado também, sabia?",
     "も recai sobre そういうところ ('esse seu lado também'), não sobre 'eu'", "TABELA K14"),
    ("K15", "_CKUR_0013A", 137, "ficasse brava com você", "deixasse de gostar de você", "嫌われたくない = não queria que ela deixasse de gostar dele",
     "TABELA K15"),
    ("REV-L03", "_FAYA_0000A", 265, "encontro!", "encontro?!", "pergunta (どこに…ましょうか！) terminada só em '!'", "REVISAO_INDIVIDUAL L03"),
    ("REV-L07", "_FAYA_0032A", 67, "eu disse a Ayase:", "eu disse à Ayase:", "crase (a cena usa artigo antes do nome)", "REVISAO_INDIVIDUAL L07"),
    ("REV-L12", "_KIFK_0012A", 410, None, "Kyousuke-shi, talvez esta humilde pessoa não possa apoiar o amor de vocês, deveras.",
     "京介氏たち: o 'Kyousuke-shi' (registro da Saori) tinha sumido; restituído como vocativo", "REVISAO_INDIVIDUAL L12"),
    ("REV-VAR", "_KIFK_0007A", 159, "o celular tocou", "o telefone tocou", "mesmo JP da @98 (ramo paralelo integrado): harmonizado",
     "REVISAO_INDIVIDUAL (variantes)"),
]
ENVPSP_EDITS = [
    ("L2", "2619", "despertei para a lolicon graças à fofura_absurda", "despertei como um lolicon graças_à fofura absurda",
     "俺がロリコンに目覚める = virar lolicon (pessoa); o feminino 'a lolicon' não tem base; mesma forma de _KIFK_0006T@60. "
     "Quebra manual '_' redistribuída para o 1º trecho não passar do maior trecho original do resumo (547 u)"),
    ("L2", "2619", "Viva a lolicon!!", "Viva os lolicons!!", "ロリコン、万歳ッ！！: mesma forma da fala #39 e do título #43 (L1)"),
    ("L3", "6109", None, "Viva os lolicons!", "título de _LTAM_0003A (= #43 / L1); estava vazio e aparecia em japonês"),
]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def editar_cena(texto, idx, novo_pt):
    linhas = texto.split("\n")
    ini = next(i for i, l in enumerate(linhas) if re.match(rf"^@{idx}\b", l))
    j = next(k for k in range(ini + 1, len(linhas)) if linhas[k].startswith("PT:") or linhas[k].startswith("@"))
    assert linhas[j].startswith("PT:"), (idx, linhas[j])
    linhas[j] = "PT: " + novo_pt
    return "\n".join(linhas)


def main():
    if CAND.exists():
        shutil.rmtree(CAND)
    (CAND / "cenas").mkdir(parents=True)
    for p in sorted((R11 / "traducao/disco2/cenas").glob("*.txt")):
        shutil.copy2(p, CAND / "cenas" / p.name)
    unid = {}
    textos = {}
    for c in sorted({e[1] for e in EDITS}):
        textos[c] = (CAND / "cenas" / f"{c}.txt").read_text(encoding="utf-8")
        unid[c] = {u.idx: u for u in tradfile.parse(CAND / "cenas" / f"{c}.txt")[1]}
    atual = {}
    alt = []
    rjp = osc.ResDat.load(str(ROOT / "build/extraido/disco2_jp/RES.DAT"))
    for origem, c, i, de, para, just, fonte in EDITS:
        u = unid[c][i]
        k = (c, i)
        antes = atual.get(k, u.pt)
        if de is None:
            novo = para
        else:
            assert antes.count(de) == 1, (c, i, de)
            novo = antes.replace(de, para)
        assert not (novo.lstrip("「").startswith("...") and not u.jp.lstrip("「").startswith("……")
                    and not novo.startswith("Então o coração")), (c, i)
        atual[k] = novo
        alt.append([origem, c, i, u.speaker_jp or "narração", u.jp, antes, novo, just, fonte])
    # aplica nas cenas da candidata (só a linha PT)
    for (c, i), novo in atual.items():
        textos[c] = editar_cena(textos[c], i, novo)
    for c, t in textos.items():
        (CAND / "cenas" / f"{c}.txt").write_text(t, encoding="utf-8")
    # confere: só as chaves editadas mudaram, só no PT
    for c in textos:
        a = {u.idx: u for u in tradfile.parse(R11 / f"traducao/disco2/cenas/{c}.txt")[1]}
        b = {u.idx: u for u in tradfile.parse(CAND / "cenas" / f"{c}.txt")[1]}
        assert a.keys() == b.keys()
        for x in a:
            if (c, x) in atual:
                assert b[x].pt == atual[(c, x)] and b[x].jp == a[x].jp
            else:
                assert vars(a[x]) == vars(b[x]), (c, x)
    # consolidado candidato (leitura e escrita CRUAS, linha a linha)
    linhas = (AP / "RECUPERACAO_INTEGRIDADE_09NOV/COPIA_RESTAURADA_2610.tsv").read_text(encoding="utf-8").split("\n")
    cab = linhas[0].split("\t")
    ipt = cab.index("pt-br")
    no_cons = 0
    for n, ln in enumerate(linhas[1:], 1):
        if not ln:
            continue
        r = ln.split("\t")
        k = (r[0], int(r[1]))
        if k in atual:
            r[ipt] = atual[k]
            linhas[n] = "\t".join(r)
            no_cons += 1
    (CAND / "CONSOLIDADO_CANDIDATO_2610.tsv").write_text("\n".join(linhas), encoding="utf-8")
    # envpsp candidato (cru)
    env = (ROOT / "traducao/disco2/sistema/envpsp.tsv").read_text(encoding="utf-8").split("\n")
    env_alt = []
    for origem, tok, de, para, just in ENVPSP_EDITS:
        n = next(j for j, l in enumerate(env) if l.split("\t")[0] == tok)
        r = env[n].split("\t")
        antes = r[3]
        if de is None:
            assert antes == "", tok
            r[3] = para
        else:
            assert r[3].count(de) == 1, (tok, de)
            r[3] = r[3].replace(de, para)
        env[n] = "\t".join(r)
        env_alt.append([origem, "envpsp", tok, "sistema", r[1], antes, r[3], just, "TABELA_DECISOES " + origem])
    (CAND / "envpsp.tsv").write_text("\n".join(env), encoding="utf-8")
    # impacto: caixas antes/depois, códigos, controle de fluxo depois da unidade
    chaves_cons = {(r.split("\t")[0], int(r.split("\t")[1])) for r in linhas[1:] if r}
    out = []
    for a in alt:
        origem, c, i, loc, jp, antes, novo = a[:7]
        fala = loc != "narração"
        cx0, cx1 = construir.layout(antes, fala), construir.layout(novo, fala)
        cod = all(len(re.findall(p, novo)) == len(re.findall(p, jp)) for p in (r"｛\d+：", r"[①-⑳]", r"♪"))
        o = osc.parse_obj(rjp.obj(c))
        ctrl = [f"{b.type}@{j}" for j, b in enumerate(o.blocks) if b.type in (702, 1301, 1400) and j > i]
        imp = ("nº de caixas igual: nenhum índice muda" if len(cx0) == len(cx1) else
               f"caixas {len(cx0)}→{len(cx1)}: o construtor remapeia {len(ctrl)} campo(s) de controle depois da unidade "
               f"({', '.join(ctrl[:6])}{'…' if len(ctrl) > 6 else ''}); oráculo obrigatório")
        onde = "consolidado (2.610)" if (c, i) in chaves_cons else "cena oficial (fora das 2.610)"
        out.append(a + [onde, f"{len(cx0)}→{len(cx1)}", max(construir.width(l, fala) for x in cx1 for l in x), "SIM" if cod else "NÃO",
                        imp, "NÃO (texto novo; nunca exibido no jogo)"])
    for e in env_alt:
        out.append(e + ["envpsp (texto de sistema)", "—", "—", "—", "sem efeito em OBJ", "NÃO (texto novo)"])
    cabA = ["origem_decisao", "cena", "idx_jp", "locutor", "jp", "texto_anterior_completo", "texto_escolhido_completo", "justificativa",
            "fontes", "onde_esta", "caixas_antes_depois", "maior_linha_u", "codigos_iguais_ao_JP", "impacto_caixas_records_saltos",
            "ja_testado_no_jogo"]
    with open(F13 / "ALTERACOES_EDITORIAIS.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cabA)
        w.writerows(out)
    # manifesto da candidata
    with open(CAND / "MANIFESTO.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["arquivo", "sha256", "base", "sha256_base", "alterado"])
        for p in sorted((CAND / "cenas").glob("*.txt")):
            b = R11 / "traducao/disco2/cenas" / p.name
            w.writerow([f"cenas/{p.name}", sha(p), str(b.relative_to(ROOT)), sha(b), "SIM" if sha(p) != sha(b) else "não"])
        for nome, base in (("envpsp.tsv", ROOT / "traducao/disco2/sistema/envpsp.tsv"),
                           ("CONSOLIDADO_CANDIDATO_2610.tsv", AP / "RECUPERACAO_INTEGRIDADE_09NOV/COPIA_RESTAURADA_2610.tsv")):
            w.writerow([nome, sha(CAND / nome), str(base.relative_to(ROOT)), sha(base), "SIM"])
    print(f"alterações: {len(alt)} trocas em {len(atual)} unidades ({no_cons} no consolidado) + {len(env_alt)} no envpsp; "
          f"cenas alteradas: {sum(1 for p in (CAND / 'cenas').glob('*.txt') if sha(p) != sha(R11 / 'traducao/disco2/cenas' / p.name))}")
    for r in out:
        print(r[0], r[1], r[2], r[10], r[13][:70])


if __name__ == "__main__":
    main()
