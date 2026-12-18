#!/usr/bin/env python3
"""T-8 (17/12/2026) — revisão linguística das Dicas (pedido AG/PROMPT_MIKE_17DEZ_T8_REVISAO_LINGUISTICA_DICAS.md) = versão v3.

Entrada (só leitura): T8_CORRECAO_COMPLETA_17DEZ/envpsp_D{1,2}_T8.tsv (v2, diagramação aprovada visualmente em 17/12) e
T8_REVISAO_LINGUISTICA_17DEZ/REVISOES_17DEZ.tsv (trocas pontuais "de → para", com justificativa; cada "de" tem de ocorrer 1 vez).
Páginas alteradas são requebradas no MESMO padrão aprovado (t8_dicas_layout_17dez.quebrar/cabe: título de 1 linha → 4×360 + 3×580;
título em 2 linhas → 3×360 + 3×580), ou com as linhas escolhidas à mão em MANUAL (larguras conferidas por cabe()).
Saídas em T8_REVISAO_LINGUISTICA_17DEZ/: envpsp_D{1,2}_T8_v3.tsv (cópias; só o campo pt das strings revisadas muda),
REVISAO_LINGUISTICA_17DEZ.tsv (JP, EN, PT v2, PT v3, larguras, justificativa). Nada oficial é alterado.
"""
import csv
import io
import json
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import t8_dicas_layout_17dez as L  # noqa: E402

AG = AQUI.parent
T8C = AG / "T8_CORRECAO_COMPLETA_17DEZ"
SAI = AG / "T8_REVISAO_LINGUISTICA_17DEZ"
# linhas escolhidas à mão (quebra natural; a DP do E4 deixou "carregando" sozinho numa linha em 2587, texto igual)
MANUAL = {
    (1, "2587"): ["Frase que Akagi soltou ao me ver", "carregando um monte", "de lembrancinhas. Dita por alguém",
                  "que é popular de verdade, soa só", "como ironia. E, nessa conta, não deve estar Manami,",
                  "que foi comigo na viagem."],
    # páginas revisadas em que a DP partia expressão ("pisando em ovos", "por água abaixo", "como manda o figurino", "mulher feita",
    # "fiz de tudo") ou deixava palavra órfã ("profundo.", "não caiu."), ou não cabia (2610/2611 do D2)
    (1, "2533"): ["Uma das atividades que encerram", "os três anos do colegial: um estudo", "de campo de quatro dias e três noites",
                  "por Kyoto. Por que eu tinha esquecido", "completamente, vocês sabem, né? O grande evento da viagem,",
                  "além do contato com a região e da história local, é falar de quem",
                  "a gente gosta com os amigos quando apagam as luzes."],
    (1, "2569"): ["Comentário de Saori sobre o encontro", "arranjado. Ela diz \"esqueça isso\", mas", "o rosto parecia meio triste. Talvez",
                  "haja algum motivo profundo."],
    (1, "2687"): ["Quem nasce homem quer, pelo menos", "uma vez antes de morrer, ter algo", "para se gabar de peito estufado —",
                  "uma namorada. Desta vez, por certos", "motivos, Manami virou minha namorada,", "mas a ficha ainda não caiu."],
    (1, "2700"): ["Segundo Kuroneko, \"quem vive preso", "à ilusão do passado jamais será feliz\".", "A Manami de antes, de quando ainda",
                  "não era minha namorada, sempre", "me trazia paz. Agora é diferente: com a Manami de agora,",
                  "vivo pisando em ovos, e isso me sufoca. Será errado lembrar", "da Manami de antigamente?"],
    (2, "2599"): ["Depois de virar namorado da Kirino,", "fiz de tudo para que aceitassem o nosso", "namoro. Nisso, só agora fui perceber",
                  "o quanto as pessoas à minha volta", "me protegeram. Agora sou eu que tenho que proteger a Kirino",
                  "direito. Pelo menos—uma frase como \"Não tem como", "minha irmã ser tão fofa assim\" eu nunca mais vou poder dizer."],
    (2, "2610"): ["Convidar a Manami, amiga de infância", "e namorada há pouco tempo. Este ano", "nós dois prestamos vestibular... bom,",
                  "eu até que estou na faixa de aprovação,", "e a Manami também parece tranquila. Último verão do colegial,",
                  "e não vai ter outro—não é má ideia criar uma lembrança dele.",
                  "Mas convidar assim, oficialmente, dá uma certa vergonha..."],
    (2, "2611"): ["Enfim na faculdade, graças à gentileza", "do avô da Manami, fomos viajar", "para Kyoto. Eu andava bem aflito",
                  "porque a gente não avançava, então", "topei na hora... —quem diria que era tudo plano do vovô.",
                  "Bom, graças a ele confirmamos o que sentimos um pelo outro...", "então pelo menos um obrigado ele merece."],
    (2, "2614"): ["Convidar a minha namorada, Lovely My", "Angel Ayase-tan. ......Ei, você aí,", "sem essa de \"nojento\". No outono,",
                  "em pleno vestibular, a gente vai", "se ver menos, então o plano é encher este verão de lembranças.",
                  "Bem a calhar, ela avisou por e-mail que o trabalho já vai acabar:",
                  "vou buscá-la e, de quebra, convidar como quem não quer nada."],
    (2, "2622"): ["Já que me dei ao trabalho de entrar,", "neste verão vou dar as caras no clube", "de games. Apesar de tudo, lá é",
                  "bem aconchegante. Mesmo sendo", "vestibulando, se eu me matar de estudar e ficar doente,",
                  "vai tudo por água abaixo. É só pra respirar um pouco. Bom,", "pra quem faz jogos a sério, deve soar um desrespeito..."],
    (2, "2623"): ["A história em que eu me apaixono", "por Akagi Sena, a nova heroína", "conquistável tão aguardada. Fazendo",
                  "jogos juntos, saindo em encontros...", "vendo que, mesmo fujoshi, ela é uma garota até bem normal.",
                  "Nisso—acho que meus valores mudaram bastante. Ah, mas", "me poupe dessa enxurrada de delírios gays, tá?"],
    (2, "2719"): ["A Ayase agora está se esforçando", "pra entender o hobby da Kirino.", "Pensar nos amigos é ótimo...",
                  "mas escolher Akiba pro encontro", "com o namorado, aí já é demais, né?",
                  "Quanto amor pela Kirino, hein... Fiquei muito curioso pra saber",
                  "como ficam eu e a Kirino na lista de prioridades da Ayase."],
    (2, "2660"): ["O eu de verdade que a Saori", "me mostrou. Uma dama tímida, retraída", "e, ainda por cima, recatada",
                  "como manda o figurino. A Saori parecia", "ter vergonha disso, dizendo que é o seu lado mais patético..."],
    (2, "2743"): ["Uma habilidade especial bem comum", "entre os nobres cavalheiros", "pervertidos do mundo. Quem a tem",
                  "enxerga uma menina ainda infantil como", "uma mulher feita. Não, peraí. Eu não sou lolicon; a menina de",
                  "quem eu gostei é que, por acaso, era loli. Não é a aparência, é o",
                  "que ela é por dentro... isso, eu gostei do interior dela! Óbvio, né?"],
}
SO_QUEBRA = {(1, "2587"): "Só a quebra: a DP deixou \"carregando\" sozinho na 2ª linha (quebra não natural). Texto idêntico."}
ESC_TIT = 238 / 360 * 0.82 / 0.7     # unidades (escala 0,7) → px na escala 0,82 do título


def main():
    mat = json.load(open(SAI / "MATERIAL_REVISAO.json", encoding="utf-8"))
    info = {}                                      # (d, token) -> (tipo, entrada)
    for e in mat:
        info[(e["disco"], str(e["token"]))] = ("titulo", e)
        for p in e["paginas"]:
            info[(e["disco"], str(p["token"]))] = ("pagina", e, p)
    diag = {(int(r["disco"]), r["token_pagina"]): r for r in csv.DictReader(open(T8C / "DIAGRAMACAO_DICAS_D1_D2.tsv", encoding="utf-8"),
                                                                             delimiter="\t")}
    env = {d: {r["token"]: r["pt"] for r in csv.DictReader(open(T8C / f"envpsp_D{d}_T8.tsv", encoding="utf-8"), delimiter="\t",
                                                           quoting=csv.QUOTE_NONE)} for d in (1, 2)}
    # o envpsp guarda aspas dobradas dentro de campos entre aspas: ler pelo csv padrão para o texto real
    env = {d: {r["token"]: r["pt"] for r in csv.DictReader(open(T8C / f"envpsp_D{d}_T8.tsv", encoding="utf-8"), delimiter="\t")}
           for d in (1, 2)}
    trocas = defaultdict(list)
    for r in csv.DictReader(open(SAI / "REVISOES_17DEZ.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        trocas[(int(r["disco"]), r["token"])].append(r)
    for k in SO_QUEBRA:
        trocas.setdefault(k, [])
    novos, linhas_out, problemas = {1: {}, 2: {}}, [], []
    for (d, tok), rs in sorted(trocas.items()):
        tipo = info[(d, tok)][0]
        ant = env[d][tok]
        if tipo == "titulo":
            novo = ant
            for r in rs:
                assert novo.count(r["de"]) == 1, (d, tok, r["de"])
                novo = novo.replace(r["de"], r["para"])
            w = L.E4.W(novo)
            larg, nl, estado = f"{w} u ≈ x {55 + w * ESC_TIT:.0f}", 1, "OK" if 55 + w * ESC_TIT <= 292 else "TITULO_LONGO"
        else:
            corrido = ant.replace("_", " ")
            assert "__" not in ant, (d, tok)
            for r in rs:
                assert corrido.count(r["de"]) == 1, (d, tok, r["de"], corrido)
                corrido = corrido.replace(r["de"], r["para"])
            lims = L.LIM_2L if diag[(d, tok)]["linhas_titulo"] == "2" else L.LIM_1L
            nova = MANUAL.get((d, tok)) or L.quebrar(corrido, lims)
            if nova is None:
                nova = []
            assert not nova or " ".join(nova).split() == corrido.split(), (d, tok)
            novo = "_".join(nova)
            estado = "NAO_CABE" if not nova else ("OK" if L.cabe(nova, lims) else "FORA_DO_PERFIL")
            larg, nl = " ".join(str(L.E4.W(x)) for x in nova), len(nova)
        if estado != "OK":
            problemas.append((d, tok, estado))
        novos[d][tok] = novo
        e = info[(d, tok)][1]
        jp = e["jp"] if tipo == "titulo" else info[(d, tok)][2]["jp"]
        en = e["en"] if tipo == "titulo" else " ‖ ".join(e["en_paginas"])
        just = " / ".join(r["justificativa"] for r in rs) or SO_QUEBRA[(d, tok)]
        linhas_out.append([d, e["no"], tok, tipo, jp, en, ant, novo, larg, nl, estado, just])
    SAI.mkdir(parents=True, exist_ok=True)
    with open(SAI / "REVISAO_LINGUISTICA_17DEZ.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["disco", "no", "token", "tipo", "jp", "en_entrada", "pt_v2", "pt_v3", "larguras_u", "n_linhas", "estado",
                    "justificativa"])
        w.writerows(linhas_out)
    for d in (1, 2):                               # mesmo método do gerador v2: edição por linha com round-trip conferido
        bruto = (T8C / f"envpsp_D{d}_T8.tsv").read_bytes().decode("utf-8")
        linhas = bruto.split("\n")
        ip = linhas[0].split("\t").index("pt")
        n = 0
        for k, ln in enumerate(linhas):
            if not ln or "\t" not in ln:
                continue
            campos = next(csv.reader([ln], delimiter="\t"))
            if campos[0] in novos[d]:
                buf = io.StringIO()
                csv.writer(buf, delimiter="\t", lineterminator="").writerow(campos)
                assert buf.getvalue() == ln, campos[0]
                campos[ip] = novos[d][campos[0]]
                buf = io.StringIO()
                csv.writer(buf, delimiter="\t", lineterminator="").writerow(campos)
                linhas[k] = buf.getvalue()
                n += 1
        assert n == len(novos[d]), (d, n, len(novos[d]))
        (SAI / f"envpsp_D{d}_T8_v3.tsv").write_bytes("\n".join(linhas).encode("utf-8"))
    print("strings revisadas:", {d: len(v) for d, v in novos.items()},
          "| títulos:", sum(1 for x in linhas_out if x[3] == "titulo"), "| páginas:", sum(1 for x in linhas_out if x[3] == "pagina"))
    print("problemas:", problemas or "nenhum")
    for x in linhas_out:
        print(f"\nD{x[0]} No{x[1]:02d} {x[2]} {x[3]} [{x[8]}] {x[10]}")
        for ln in x[7].split("_"):
            print("   |", ln)


if __name__ == "__main__":
    main()
