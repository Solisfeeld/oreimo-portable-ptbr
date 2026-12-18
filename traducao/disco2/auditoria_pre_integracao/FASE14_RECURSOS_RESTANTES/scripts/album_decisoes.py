#!/usr/bin/env python3
"""Fase 14: títulos do Álbum do Disco 2 (Claude, revisão automatizada — não humana).

Base de cada decisão: título JP, EN da ISO inglesa (2d_ALBUM_71.tsv), cenas onde a CG aparece (_trabalho/album_mapa.json +
blocos 212 dos OBJ: índice da CG em image_event), terminologia já adotada nessas cenas (títulos de cena e falas PT da raiz
isolada), proposta de 09/11.
Critério de conteúdo (RELATORIO_GERAL §4, refinado na Fase 13): romance é lido; fica PENDENTE (sem PT, o título JP
permanece) o título cujo texto ou cuja CG é de conteúdo sexual/sugestivo envolvendo menores (maiô/banho de personagens
do ensino fundamental/médio, cena do afrodisíaco, busto da Sena, Tamaki). Personagens da rota Manami do Disco 2 já são
universitários (_EMAN_0001A @127; @175), portanto adultos.
Limite: ≤ 44 caracteres (o maior título do Disco 1, exibido inteiro no jogo); cp932 + acentos remapeados (eboot_pt.MAPA).
Saída: _trabalho/album_decisoes.json e CANDIDATA_RECURSOS/album.tsv (formato de traducao/disco2/sistema/album.tsv).
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
import eboot_pt  # noqa: E402

F14 = Path(__file__).resolve().parents[1]
P = "PENDENTE"
# n: (PT ou None, fundamento)
D = {
    0: ("Caça-níquel: crônica da queda de Yamineko",
        "paródia de 賭博堕天録カイジ (Kaiji): スロット (caça-níquel) + 堕天録 (crônica da queda; 堕天 ecoa o 堕天聖 da Kuroneko) + 闇猫 "
        "(Yamineko, IYAM_0003T @33); CG200 em _IYAM_0002A/_IYAM_0004A (COMPLETA); mantém a ordem do JP"),
    1: ("Kanako, enterrada", "埋まる = ficar enterrada; o JP não diz onde (CG201: _KIFK_0000A/0002A, _FAYA_0024A)"),
    2: ("O pedido dengoso da namorada",
        "おねだり = pedido manhoso; 彼女 = namorada (rota Kirino; CG202 em _BKIR_0010A/0015A/0019A, oficiais, e _BKIR_0026A); romance"),
    3: ("O curso de noiva da Kanako", "花嫁修業 = 'curso de noiva' (_BKIR_0033A @79/@106/@108)"),
    4: ("O trabalho de Kurusu Kanata", "ordem de nome JP (como no título de cena _DSAO_0018A 'Makishima Kaori'); CG204 em _KIFK_0005A"),
    5: ("Do que a idol Kanako é capaz", "実力 = capacidade real; 'idol' (GLOSSARIO); CG205 em _KIFK_0003A"),
    6: ("Palavras de despedida para a aluna",
        "CG206A só em _KIFK_0038E (bloco 212 @50): a Manami ('Mestra', 師匠 @53) fala à Kanako, de quem foi professora de culinária "
        "(KIFK_0019T), '――幸せになりなさい、加奈子ちゃん' (@67): 教え子 = a aluna (feminino com base na cena); 贈る言葉 = palavras de "
        "despedida (EN 'Parting Words'). Estava como DECISÃO HUMANA em 09/11"),
    7: ("A prova de que gosta",
        "『好き』の証拠: a cena _KIFK_0007A ('愛の証拠' → 'Prova de amor'; @52 'mostra uma prova de que você gosta da Kanako') usa "
        "'prova' e 'gostar'; o JP omite quem gosta e o PT também"),
    8: ("A continuação do sonho que ela teve", "彼女 = ela (pode ser 'namorada'; 'ela' não decide); CG208 em _KIFK_0039E (final da Kanako)"),
    9: ("Retrato: Kanako bancando a fofa no “aaah”",
        "ぶりっ子 = bancar a fofa/inocente; 『あ～ん』 = o 'aaah' de dar comida na boca (_KIFK_0013A @50–65 'Abre a boquinha~', 'A-aaah'); "
        "〜の図 = 'retrato de…'; aspas “ ” (cp932) porque o \" é o delimitador do AlbumList"),
    10: ("Papo de garotas, cada uma do seu jeito", "三者三様 = cada um do seu jeito; CG210 em _KIFK_0017A"),
    11: ("O beijo para acordar", "お目覚めのキス; CG211 em _KIFK_0023A (romance, COMPLETA na Fase 13)"),
    12: (None, P + ": CG de maiô da Kirino (ensino médio) — conteúdo sugestivo envolvendo menor; critério de conteúdo"),
    13: ("Retrato: “O Kousaka-kun é lindo demais!”",
         "CG213A em _BKIR_0007A @112 e _DSAO_0020A @191/@252 (as amigas da Kanako dão nota à foto do Kyousuke; かっこいい → 'bonito' "
         "nessa cena); 〜んですけど！ = ênfase; o PT não marca o gênero de quem fala. Estava como DECISÃO HUMANA em 09/11"),
    14: ("A distância em que o sentimento chega", "想いが伝わる距離; CG214 em _BKIR_0008A (oficial)"),
    15: ("Um beijo de surpresa", "不意打ちのキス; CG215 em _BKIR_0026A (romance)"),
    16: ("Minha irmã e namorada é tão fofa assim",
         "eco do título da série sem わけがない (GLOSSARIO l.185: 'Não tem como minha irmã ser tão fofa assim'); 恋人な妹 = irmã que é "
         "namorada; CG216 em _BKIR_0015A @107/@151 (romance)"),
    17: ("Um mundo que gira feliz sem parar", "幸せに回り続ける世界; CG217 em _BKIR_0035A (oficial)"),
    18: (None, P + ": 'o maiô pra valer da modelo' (Kirino/Ayase, menores) — sugestivo envolvendo menor"),
    19: ("Saori leva um tombo", "すってんころりん = onomatopeia de tombo; CG219 em _BKIR_0010A ('A reação exagerada da Saori!', oficial)"),
    20: ("Casamento feliz com a irmã", "ハッピーシスターウェディング (inglês em katakana): traduzido como os demais títulos; CG220 em _BKIR_0034A (oficial)"),
    21: ("A determinação de ser feliz", "幸せになる覚悟; CG221 em _BKIR_0031A (COMPLETA)"),
    22: ("Uma declaração única na vida", "一世一代 = uma vez na vida; 告白 = declaração; CG222 em _IYAM_0007E"),
    23: ("A descida de Kamineko!?", "= título PT da cena _CKUR_0003A (神猫降臨！？ → 'A descida de Kamineko!?')"),
    24: ("Uma história do futuro com mais um gato",
         "猫が増えた未来: a família da Kuroneko com um filho (CG224 em _CKUR_0024E/F, _IYAM_0008E); 'mais um gato' mantém a imagem do JP"),
    25: (None, P + ": maiô das irmãs Gokou (ensino médio e primário) — _CKUR_0000A reservada (sexualização de criança)"),
    26: ("Lembrança em purikura que ninguém pode ver",
         "プリシー = purikura (CKUR_0009T @24–25); 思い出の = de lembrança; 人に見せられない = que não dá pra mostrar aos outros; "
         "CG226 em _CKUR_0010A (romance; CG226B '大好き'). Estava como DECISÃO HUMANA em 09/11"),
    27: (None, P + ": CG227A só em _CKUR_0018A (bloco 212 @83), cena do afrodisíaco reservada como conteúdo sexual; o título "
                 "(paródia do 'Caped Crusader') não é traduzido sem examinar a cena"),
    28: (None, P + ": 'a sedução da Kuroneko' — _CKUR_0018A/B, conteúdo sexual"),
    29: ("A família dos gatos ri de novo hoje",
         "猫の親子 = pais e filho(a) gatos (CG229 em _CKUR_0024E/F e _IYAM_0008E: Kuroneko, Kyousuke e a filha); 今日も = hoje também"),
    30: ("A sós com a Kuroneko no parque à beira-mar", "海浜公園 = 'parque à beira-mar' (_CKUR_0012A @19); ふたり = a sós"),
    31: ("A distância certa para os dois de agora", "今のふたりに相応しい距離; CG231 em _CKUR_0021A–0023A (oficiais), _IYAM_0005A"),
    32: ("O esforço máximo de uma tímida",
         "恥ずかしがり屋 = a Saori (CG232 em _DSAO_0004A/0006A/0018A/0028A, oficiais): feminino com base nas cenas; 精一杯 = o máximo que consegue"),
    33: (None, P + ": 'grande revelação do maiô da senhorita' (Saori, 1º ano do EM) — _DSAO_0008A/0009A/0017A reservadas"),
    34: ("Bajeena, feito peixe na água, em Akihabara", "水を得た(魚); 'Bajeena' (34 ocorrências nas cenas); CG234 em _DSAO_0011A/0013A"),
    35: ("Um passeio elegante", "優雅にお散歩; a rota usa 'feriado elegante' (_DSAO_0017A); título neutro"),
    36: ("Kyousuke encara a maior provação", "京介、最大の試練に挑む; título neutro"),
    37: ("A bênção das amigas queridas",
         "CG237 em _DSAO_0027A, título 'ともだち' → 'Amigas' (Kirino e Kuroneko comemoram com a Saori): 友達 = amigas (feminino com "
         "base na cena); 祝福 → 'bênção', como nas cenas (BKIR_0010A @374, BKIR_0031A @30). Estava como DECISÃO HUMANA em 09/11"),
    38: ("A minha “arqui-inimiga” de toda a vida",
         "CG238 em _DSAO_0033A ('姉妹喧嘩' → 'Briga de irmãs'): わたくし = a Saori; 宿敵 = a irmã (Kaori) → feminino com base na "
         "cena; 'arqui-inimiga' como em _KIFK_0034A @115. Estava como DECISÃO HUMANA em 09/11"),
    39: ("A derrota da irmã mais velha perfeita", "完全無欠 = sem nenhum defeito; 姉 = irmã mais velha; CG239 em _DSAO_0032A"),
    40: ("Os mesmos dias de sempre que ela amava", "彼女の愛した、変わらない日々; CG240 em _DSAO_0034A (epílogo)"),
    41: ("O que aproxima os dois", "ふたりの距離を縮めるもの (o que encurta a distância entre os dois)"),
    42: ("O vovô animadíssimo entra em cena!", "参上 = entrada teatral; a rota usa 'vovô'"),
    43: ("Um acidente em dois sentidos",
         "ハプニング; CG243 em _EMAN_0007A 'Acidentes em Kiyomizu' (termo da cena); 二重の意味で = em dois sentidos; personagens universitários"),
    44: ("Minha amiga de infância é moça do povo nata",
         "paródia do título da série; 町娘 = 'moça do povo' (_EMAN_0020A); にしか見えない = não parece outra coisa ('nata'); ≤ 44"),
    45: ("A Manami vem de maiô esfregar as costas",
         "麻奈美 (grafia do JP) = Manami; 背中を流しに来た件 = (o caso em que) vem lavar as costas; CG245 em _EMAN_0025A (oficial, "
         "sem reserva); personagens universitários (adultos); o JP não diz de quem são as costas e o PT também não"),
    46: ("Beijo: de amiga de infância a namorada", "幼馴染が恋人に変わるキス; CG246 em _EMAN_0025A; ≤ 44"),
    47: ("A família Tamura em peso vem receber", "総出でお出迎え = todos saem para receber; CG247 em _EMAN_0028A"),
    48: ("Os dois de molho na fonte termal mista",
         "混浴温泉 = fonte termal mista; CG248 em _EMAN_0027A: os dois universitários (adultos); a reserva dessa cena é uma "
         "lembrança de infância no diálogo, não o título nem a CG"),
    49: ("Uma felicidade comum e natural", "普通で当たり前な幸せ; CG249 em _EMAN_0029E (final da Manami, casados)"),
    50: ("Um beijo de namorados", "恋人同士のキス; CG250 em _FAYA_0000A (romance, COMPLETA)"),
    51: (None, P + ": 'tão esperado? o cosplay de Thanatos da Ayase' — fantasia reveladora (_FAYA_0006G reservada)"),
    52: ("Disfarçando a vergonha num golpe fatal", "JÁ TEM PT (Disco 1, mesmo JP) — mantido"),
    53: ("Ayase do Lado Sombrio!?", "ダークサイド・あやせ！？; CG253 em _FAYA_0001A"),
    54: ("Momento doce com a cabeça no colo",
         "膝枕 = deitar a cabeça no colo (_FAYA_0012A @139, _FAYA_0014A); スイートタイム = momento doce; CG254 em _FAYA_0014A (COMPLETA)"),
    55: (None, P + ": 'Ayase de maiô + bronzeador = o de sempre' — sugestivo envolvendo menor (_FAYA_0027A reservada)"),
    56: (None, P + ": 'a noite de tempestade em que a Ayase avança' — _FAYA_0029A reservada (Ayase alcoolizada na pousada)"),
    57: ("Hora de sonhar", "夢見る時間; CG257 em _FAYA_0032A (romance)"),
    58: ("O final feliz perfeito da Ayase", "パーフェクトハッピーエンド; CG258 em _FAYA_0033E"),
    59: (None, P + ": 'o sonho dos homens — não, um acidente!' — _GSEN_0000A (incidente com o busto da Sena)"),
    60: ("O clube no terceiro ano do ensino médio",
         "高校 = ensino médio (GLOSSARIO); 部活風景 = cenas do clube; 'terceiro' por extenso (º não existe em cp932); título neutro"),
    61: (None, P + ": 'contagem regressiva dos seios' (Sena) — sugestivo envolvendo menor"),
    62: ("Desenvolvendo o jogo", "ゲーム制作中; título neutro"),
    63: ("O dia a dia da família Akagi...... será?", "赤城家の日常……なのか？ (…… → '......', GLOSSARIO); título neutro"),
    64: ("Sena e o café de mordomos", "執事喫茶 = 'café de mordomos' (a rota)"),
    65: ("A batalha final contra o Akagi", "赤城との最終決戦"),
    66: (None, P + ": 'a continuação daquele beijo' — CG266 em _GSEN_0021G ('Seios se aproximando × Lábios à espera') e "
                 "_GSEN_0028A, reservadas (sugestivo envolvendo menor)"),
    67: ("Caminhando com os companheiros", "仲間と歩く道; grupo misto (Sena, Akagi, Makabe; _GSEN_0029E): masculino genérico"),
    68: ("Entrada na empresa: final feliz pra Sena", "瀬菜的に = do ponto de vista da Sena; 入社 = entrar na empresa (_GSEN_0027E @19); ≤ 44"),
    69: (None, P + ": Tamaki (criança) — _LTAM_0003A reservada (conteúdo sugestivo/romântico envolvendo crianças)"),
    70: ("Família Oreimo completa!", "俺妹ファミリーコンプリート！ (俺妹 = Oreimo)"),
}


def main():
    src = list(csv.DictReader(open(ROOT / "traducao/disco2/auditoria_pre_integracao/AUDITORIA_LINGUISTICA_09NOV/2d_ALBUM_71.tsv",
                                   encoding="utf-8"), delimiter="\t"))
    base = list(csv.DictReader(open(ROOT / "build/fase14/raiz/traducao/disco2/sistema/album.tsv", encoding="utf-8"), delimiter="\t"))
    assert len(src) == len(base) == len(D) == 71
    out, linhas = {}, []
    for r, b in zip(src, base):
        n = int(r["n"])
        assert b["jp"] == r["jp"]
        pt, fund = D[n]
        if pt:
            assert len(pt) <= 44, (n, pt, len(pt))
            eboot_pt.codificar(pt)            # levanta erro se algum caractere não existir em cp932 nem no remapeamento
            assert '"' not in pt
        out[n] = {"jp": r["jp"], "en": r["en (ISO EN, referência)"], "pt_atual": b["pt"], "proposta_0911": r["proposta_pt"],
                  "estado_0911": r["estado"], "pt": pt, "caracteres": len(pt) if pt else 0, "fundamento": fund}
        linhas.append({"n": b["n"], "jp": b["jp"], "pt": pt or b["pt"], "nota": b["nota"]})
    (F14 / "_trabalho/album_decisoes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    dest = F14 / "CANDIDATA_RECURSOS/album.tsv"
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["n", "jp", "pt", "nota"], delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(linhas)
    print(sum(1 for v in out.values() if v["pt"]), "com PT;", sum(1 for v in out.values() if not v["pt"]), "pendentes;",
          "maior:", max(v["caracteres"] for v in out.values()))


if __name__ == "__main__":
    main()
