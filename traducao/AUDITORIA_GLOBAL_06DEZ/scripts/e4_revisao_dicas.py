#!/usr/bin/env python3
"""E4 / AG06 — revisão sistemática das descrições da Lista O.R.E. (D1 80 páginas, D2 77): requebra que respeita o ícone 128.

Perfil do original (medido no JP, LEIA-ME do AG06): linhas 1–4 ≤ 360 unidades (terminam antes do ícone, x≈295), linhas 5–7 ≤ 580,
no máximo 7 linhas. Régua = construir.width (a do build). O texto NÃO muda: só a posição das quebras ("_" do envpsp), exceto nas
páginas listadas em COMPACTAR (reformulação fiel, decidida caso a caso e registrada com justificativa).

Quebra = programação dinâmica com as mesmas penalidades do quebra.py (Layout._lines_dp.ruim): sem preposição/artigo/contração no fim
da linha, sem expressão fixa ou nome composto partido, sem palavra solta abrindo frase no fim da linha, sem última linha de 1–2
palavrinhas; cada linha enche o máximo possível (folga custa), sem equilibrar.

Só leitura dos vigentes. Saída: AG/AG06_dicas_sobre_icone/revisao_E4/REVISAO_DICAS_D1_D2.tsv (+ envpsp_D{1,2}_PROPOSTA.tsv, cópias
do envpsp com SÓ as páginas O.R.E. trocadas, para ensaio de build; NÃO substituem os vigentes).
"""
import csv
import re
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir as c  # noqa: E402
import quebra as q  # noqa: E402

SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/AG06_dicas_sobre_icone/revisao_E4"
LIMS = [360] * 4 + [580] * 3
FAIXAS = {1: (2520, 2732), 2: (2588, 2787)}
# reformulações (disco, token) -> (texto novo, justificativa); preenchido após análise do JP (ver LEIA-ME da revisão)
COMPACTAR = {
    (1, 2533): ("Excursão de estudos, um dos eventos finais dos três anos do colegial: quatro dias e três noites por Kyoto. "
                "Que eu tinha esquecido por completo, vocês sabem, né? O evento principal da viagem, além do contato com a região "
                "e da história do lugar, é falar de quem a gente gosta com os amigos depois do toque de recolher.",
                "野外学習 = 'excursão de estudos' (mais curto que 'atividade de estudo fora da escola'); 締め括りの一つ = 'um dos eventos "
                "finais'; 巡る = 'por Kyoto'; さることながら = 'além do'; nenhuma informação retirada"),
    (2, 2610): ("Convidar a Manami, amiga de infância e namorada há pouco tempo. Este ano somos os dois vestibulandos... bom, eu "
                "estou na faixa de aprovação, e a Manami também parece tranquila. Último verão do colegial, que é um só—não é má "
                "ideia criar agora uma lembrança de verão. Mas convidar assim, todo formal, dá vergonha...",
                "最近付き合い始めた = 'namorada há pouco tempo'; たった一度きりの = 'que é um só'; ひと夏の思い出 = 'lembrança de verão' "
                "(antes omitido); 改めて誘う = 'convidar assim, todo formal'; 'colegial' como na D1 2533"),
    (2, 2611): ("Enfim universitários, graças à gentileza do avô da Manami fomos viajar para Kyoto. Eu, bem aflito com a nossa "
                "relação que não avançava, topei sem pensar duas vezes... —quem diria que o vovô tinha tudo na palma da mão. Bom, "
                "graças a isso cada um confirmou o que sente pelo outro... então ao menos um obrigado eu dou.",
                "晴れて大学生になった = 'enfim universitários'; 少なからず焦り = 'bem aflito' (o 'bem' recupera 少なからず); "
                "全てが爺ちゃんの手のひらの上 = 'o vovô tinha tudo na palma da mão'; 感謝くらいは、しといてやるか = 'ao menos um obrigado eu dou'; お互いの気持ちも再確認 = 'cada um confirmou o que sente pelo outro' (evita 'o que' no fim da linha 6)"),
    (2, 2614): ("Convidar a minha namorada, Lovely My Angel Ayase-tan. ......Ei, você aí, nada de \"nojento\". No outono, em "
                "pleno vestibular, vamos nos ver menos, então o plano é encher este verão de lembranças. Ela avisou por e-mail que "
                "o trabalho já vai acabar: vou buscá-la e aproveito pra convidar como quem não quer nada.",
                "キモいとか言うな = 'nada de \"nojento\"'; 秋からは受験シーズン真っ只中 = 'no outono, em pleno vestibular' ('a partir do "
                "outono' força a quebra dentro do nome Lovely My Angel); 会える時間も減る = 'vamos nos ver menos'; 山ほど思い出を作って"
                "おこうって寸法 = 'o plano é encher este verão de lembranças'; もうすぐ仕事が終わるってメール = 'avisou por e-mail que o trabalho "
                "já vai acabar'"),
    (2, 2700): ("Pelo visto, a própria Manami se dá ao trabalho de carimbar este cartão à mão toda vez que fica feliz. Bom, do meu "
                "ponto de vista é praticamente automático, mesmo... Aliás, já começou com carimbo demais. Assim os pontos enchem "
                "rapidinho e... não, melhor não pensar mais nisso. Não vou conseguir olhar a Manami na cara.",
                "わざわざ手動で押してくれる = 'se dá ao trabalho de carimbar à mão'; ordem direta (sujeito Manami primeiro) elimina a "
                "repetição 'os carimbos... carimbar'; resto idêntico"),
}

# ajustes mínimos de redação só para eliminar quebra ruim (preposição/artigo/pronome no fim da linha, linha minguada) que o perfil
# do ícone tornava inevitável com o texto atual; mesmo conteúdo, decidido pelo JP. (disco, token) -> (texto novo, justificativa)
AJUSTES = {
    (1, 2587): ("Frase que Akagi soltou ao me ver carregado de lembrancinhas. Dita por alguém que é popular de verdade, soa só "
                "como ironia. E, nessa conta, não deve estar Manami, que foi comigo na viagem.",
                "大量のお土産を抱える = 'carregado de lembrancinhas' (o 'carregado de' já diz a quantidade); sem isso a linha 2 ficava só "
                "com 'carregando' (100 un.). Alternativa sem mudar texto: quebra 'Frase que Akagi soltou / ao me ver carregando / ...'"),
    (2, 2599): ("Depois de virar namorado da Kirino, lutei para que o nosso namoro fosse aceito. Nisso, finalmente percebi o quanto "
                "as pessoas à minha volta me protegeram. Agora sou eu que tenho que proteger a Kirino direito. Pelo menos—uma frase "
                "como \"Não tem como minha irmã ser tão fofa assim\" eu nunca mais vou poder dizer.",
                "交際を認めてもらうために奔走する = 'lutei para que o nosso namoro fosse aceito' (antes 'corri atrás de fazer aceitarem "
                "o nosso | namoro', com 'nosso' no fim da linha)"),
    (2, 2618): ("Convidar Kanako, que virou minha namorada neste verão. Quando vi, já estava no terceiro ano do ensino médio. Poder "
                "curtir sem preocupação deve durar só até o fim deste verão. Então, namorar à vontade essa garota folgada e "
                "boca-suja, mas esforçada, até que não é má ideia. ......É, vou chamá-la pra praia. É verão, afinal.",
                "一生懸命な = 'esforçada' (antes 'mas que se esforça', que empurrava 'até | que não é má ideia' para duas linhas)"),
    (2, 2678): ("A comunidade de hobbies otaku comandada pela Saori. Foi onde começou a relação entre mim e essa turma. Aliás, se "
                "essa comunidade não existisse, eu nem teria conhecido a Saori e a Kuroneko, e a relação com a minha irmã não seria "
                "como é hoje. Pensando assim—dá até pra dizer que eu sou quem sou graças à Saori.",
                "沙織が運営する = 'comandada pela Saori'; 俺とこいつらとの関係 = 'a relação entre mim e essa turma' (mais literal); "
                "妹との関係 = 'a relação com a minha irmã' (tira o 'minha' repetido); antes 'que a | Saori' no fim da linha 1"),
    (2, 2743): ("Uma habilidade especial bem comum entre os senhores cavalheiros pervertidos do mundo. Quem a tem enxerga uma menina "
                "ainda infantil como uma mulher feita. Não, peraí. Eu não sou lolicon; a menina de quem gostei é que, por acaso, era "
                "loli. Não é a aparência, é o que ela é por dentro... isso, gostei do interior dela! Óbvio, né?",
                "dois 'eu' redundantes omitidos (sujeito claro pelo verbo, como no JP 好きになった); antes 'a menina de |' e 'é o |' "
                "no fim das linhas 5 e 6"),
    (2, 2747): ("O título que a Sena espalhou na escola inteira. Eu juro que nunca cheguei a fazer nada disso! Tá, posso ter falado "
                "uma ou outra coisa do tipo, e teve acidente que dava margem a mal-entendido. Isso eu admito. Mas aquilo que os "
                "boatos da escola dizem, eu nunca— (o resto é só a defesa da minha inocência, então foi cortado)",
                "学校中に広まって = 'espalhou na escola inteira' (antes 'pela | escola inteira', com 'pela' no fim da linha 1)"),
    (2, 2748): ("Por causa de uma frase ambígua da Sena, o nome \"Veterano do Assédio\" se espalhou até no clube de games. Consegui "
                "explicar a situação e escapar, mas... sinceramente, não tenho certeza de que eles ficaram convencidos de verdade. "
                "Droga, se até no clube me chamarem de Veterano do Assédio, eu choro de verdade, hein!?",
                "心から納得してくれたか = 'ficaram convencidos de verdade' (antes 'eles se | convenceram', com 'se' no fim da linha 5)"),
    (2, 2761): ("A Kirino também é assim, mas a energia que essa turma põe no que gosta é absurda, né? Quem vê fica até atordoado. "
                "Parece que não conhece limite... e, ainda por cima, se diverte de verdade. Vendo isso, até alguém como eu tem "
                "vontade de fazer alguma coisa por ela. ......Bom, vou fazer a minha parte também.",
                "見てるこっちが圧倒される = 'quem vê fica até atordoado' (antes 'fica até sem | palavras', com 'sem' no fim da linha 3)"),
}

# quebra escolhida à mão quando o texto não precisa mudar (mesmas palavras; larguras conferidas pelo script)
QUEBRA_MANUAL = {
    (1, 2523): ["O prêmio de segundo lugar", "que ganhamos foi o \"artbook oficial\"", "de Siscaly e \"autógrafos",
                "dos dubladores\". Aliás, o de primeiro", "lugar, pelo visto, era \"um disco especial em que os dubladores",
                "dizem o nome do vencedor dentro do jogo\"... Isso já seria", "uma humilhação e tanto, viu?"],
}


def W(s):
    return c.width(s, False)


def quebrar(texto):
    words = texto.replace("_", " ").split()
    n = len(words)
    INF = float("inf")

    def ruim(j):
        w = words[j - 1]
        nxt = words[j] if j < n else ""
        cst = 0.0
        if q._base(w) in q.FRACAS and not re.search(r"[,.;:!?…—]", w):
            cst += 150.0                     # Dicas: 7 linhas de larguras diferentes dão mais opções; quebra ruim pesa mais
        if q._expressao_cruza(words, j - 1):
            cst += 150.0
        cst += 3 * q._aspas(words, j - 1)
        cap = lambda x: x[:1].isupper()
        if cap(w) and not re.search(r"[,.;:!?…—]", w) and j >= 2 and not q._FIM_FRASE.search(words[j - 2]) and \
                (cap(nxt) or (q._base(nxt) in ("no", "de", "da", "do") and j + 1 < n and cap(words[j + 1]))):
            cst += 60.0
        if j >= 2 and q._FIM_FRASE.search(words[j - 2]) and not q._FIM_FRASE.search(w):
            cst += 30.0
        if q._base(w) in q.CONJ and not re.search(r"[,.;:!?…—]", w):
            cst += 6.0
        if q._FIM_FRASE.search(w):
            cst -= 1.0
        if j < n and W(" ".join(words[j:])) < q.CAUDA_CURTA and not re.search(r"[,.;:!?…—]", w):
            cst += 40.0
        return cst

    @lru_cache(maxsize=None)
    def best(i, linha):
        """menor custo para words[i:] começando na linha `linha` (0-based) -> (custo, cortes)"""
        if linha >= len(LIMS):
            return INF, ()
        if W(" ".join(words[i:])) <= LIMS[linha]:
            return 0.0, ()
        res = (INF, ())
        for j in range(i + 1, n):
            wd = W(" ".join(words[i:j]))
            if wd > LIMS[linha]:
                break
            cst = (LIMS[linha] - wd) / 10.0 * (len(LIMS) + 1 - linha) / 3.0 + ruim(j) + 20.0   # linhas de cima pesam mais (como no quebra.py, ×1–3)
            if wd < 0.55 * LIMS[linha] and not re.search(r"[,.;:!?…—]", words[j - 1]):
                cst += 80.0                  # linha minguada sem pausa (como LINHA_CURTA do quebra.py, proporcional ao limite)
            sub = best(j, linha + 1)
            if cst + sub[0] < res[0]:
                res = (cst + sub[0], (j,) + sub[1])
        return res

    cost, cuts = best(0, 0)
    if cost == INF:
        return None
    out, prev = [], 0
    for k in cuts + (n,):
        out.append(" ".join(words[prev:k]))
        prev = k
    return out


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    linhas = []
    for disco, (t0, t1) in FAIXAS.items():
        arq = ROOT / f"traducao/disco{disco}/sistema/envpsp.tsv"
        with open(arq, encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f, delimiter="\t"))
        h = rows[0]
        ij, ie, ip = h.index("jp"), h.index("en"), h.index("pt")
        for r in rows[1:]:
            if not r[0].isdigit() or not (t0 <= int(r[0]) < t1) or r[ij].count("_") < 2 or not r[ip].strip():
                continue
            ant = r[ip]
            texto = ant
            motivo = []
            chave = (disco, int(r[0]))  # disco é int (FAIXAS)
            if chave in COMPACTAR:
                texto, just = COMPACTAR[chave]
                motivo.append("reformulação compacta: " + just)
            elif chave in AJUSTES:
                texto, just = AJUSTES[chave]
                motivo.append("ajuste de redação para a quebra: " + just)
            if chave in QUEBRA_MANUAL:
                nova = QUEBRA_MANUAL[chave]
                assert " ".join(nova).split() == texto.replace("_", " ").split(), chave
                assert all(W(x) <= LIMS[k] for k, x in enumerate(nova)) and len(nova) <= len(LIMS), chave
                motivo.append("quebra escolhida à mão (texto igual): evita 'de' no fim da linha 2; parte \"autógrafos | dos dubladores\" "
                              "dentro das aspas, como o JP parte 『…』")
            elif texto == ant and len(ant.split("_")) <= len(LIMS) and \
                    all(W(x) <= LIMS[k] for k, x in enumerate(ant.split("_"))):
                nova = ant.split("_")            # já respeita o perfil do ícone: a quebra original fica (intervenção mínima)
                motivo.append("já respeitava o perfil; quebra original mantida")
            else:
                nova = quebrar(texto)
            wa = [W(x) for x in ant.split("_")]
            inv = sum(1 for k, x in enumerate(wa[:4]) if x > 360)
            if nova is None:
                estado, rev, wn = "NÃO CABE EM 7 LINHAS — precisa reformulação", "", []
            else:
                rev = "_".join(nova)
                wn = [W(x) for x in nova]
                estado = ("SEM ALTERAÇÃO (já respeita o perfil)" if rev == ant else
                          "PROPOSTA (reformulação; aguarda o Mike)" if chave in COMPACTAR else
                          "PROPOSTA (ajuste de redação; aguarda o Mike)" if chave in AJUSTES else "PROPOSTA (requebra; aguarda o Mike)")
                if inv:
                    motivo.insert(0, f"{inv} linha(s) entre a 1ª e a 4ª invadiam o ícone (>{360} un.)")
                elif len(wa) > 7 or max(wa[4:] or [0]) > 580:
                    motivo.insert(0, "linhas 5–7 acima do limite")
                else:
                    motivo.insert(0, "sem invasão; quebra refeita no mesmo perfil")
            mesmo_texto = rev.replace("_", " ").split() == ant.replace("_", " ").split()
            linhas.append([disco, r[0], r[ij], r[ie], ant, rev, len(wa), len(wn), max(wa[:4]), max(wa[4:] or [0]),
                           max(wn[:4]) if wn else "", max(wn[4:] or [0]) if wn else "", " ".join(map(str, wn)),
                           "sim" if mesmo_texto else "NÃO (reformulado)", "; ".join(motivo), estado])
    cab = ["disco", "token", "jp", "en", "pt_anterior", "pt_revisado", "linhas_antes", "linhas_depois", "max_1a4_antes", "max_5a7_antes",
           "max_1a4_depois", "max_5a7_depois", "larguras_depois", "mesmas_palavras", "motivo", "estado"]
    with open(SAI / "REVISAO_DICAS_D1_D2.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cab)
        w.writerows(linhas)
    import collections
    print(collections.Counter((l[0], l[15]) for l in linhas))
    for l in linhas:
        if l[15].startswith("NÃO"):
            print("NAO CABE:", l[0], l[1])


def propostas_envpsp():
    """cópias do envpsp com SÓ o campo pt das páginas revisadas trocado (edição por linha crua, resto byte a byte igual)"""
    rev = {}
    with open(SAI / "REVISAO_DICAS_D1_D2.tsv", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            rev[(int(r["disco"]), r["token"])] = (r["pt_anterior"], r["pt_revisado"])
    for disco in FAIXAS:
        arq = ROOT / f"traducao/disco{disco}/sistema/envpsp.tsv"
        bruto = arq.read_bytes().decode("utf-8")
        linhas = bruto.split("\n")
        ip = linhas[0].split("\t").index("pt")
        trocadas = 0
        import io

        def serial(campos):
            buf = io.StringIO()
            csv.writer(buf, delimiter="\t", lineterminator="").writerow(campos)
            return buf.getvalue()

        for k, ln in enumerate(linhas):
            if not ln or "\t" not in ln:
                continue
            campos = next(csv.reader([ln], delimiter="\t"))
            chave = (disco, campos[0])
            if chave in rev:
                ant, novo = rev[chave]
                assert campos[ip] == ant, chave          # o campo lido é o pt_anterior da tabela
                assert serial(campos) == ln, chave       # round-trip: a linha original volta byte a byte
                campos[ip] = novo
                linhas[k] = serial(campos)
                trocadas += 1
        assert trocadas == sum(1 for c_ in rev if c_[0] == disco)
        (SAI / f"envpsp_D{disco}_PROPOSTA.tsv").write_bytes("\n".join(linhas).encode("utf-8"))
        print(f"D{disco}: {trocadas} páginas trocadas na cópia de proposta")


if __name__ == "__main__":
    main()
    propostas_envpsp()
