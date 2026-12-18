"""Avaliação da estratégia en_pt_revisao_jp: rascunho (EN→PT) e final (após a revisão pelo JP), unidade a unidade.

AVALIADOR: Claude (IA, nesta sessão), leitura contra o JP — NÃO é revisão humana; conferir.
Formato: AV3[execução][chave] = (rascunho, final), cada um "" (sem problema) ou "códigos nota"
(S sentido, R registro, O omissão, A acréscimo, T termo, C código, N naturalidade; "-" = pendente).
A classificação em 4 situações sai daqui, não do modelo:
  mantido_correto | corrigido | corrigido_parcial | estragado | nao_corrigido  (+ pendente)
"""
from __future__ import annotations

AVALIADOR = "Claude (IA) 07/11/2026 — a conferir por humano"
AV3: dict[str, dict[str, tuple[str, str]]] = {}


# rascunhos EN→PT (TranslateGemma) das 14 unidades — iguais nas 4 execuções de 14
_R14 = {
    "_AKYO_0000A|11": "S 我が→'nosso' (herdado do EN 'our')",
    "_AKYO_0000A|62": "S 'conhecê-la' (gênero do ouvinte inventado)",
    "_AKYO_0000A|75": "R っつーの→'não precisa se preocupar' (suavizado)",
    "_BKIR_0004T|82": "",
    "AKYO_0039A|132": "S 喚いてた→'choramingando'",
    "AKYO_0010A|35": "S 'eles'; アンタの部屋→'meu quarto'",
    "AKYO_0010A|43": "",
    "AKYO_0010A|59": "",
    "AKYO_0010A|91": "",
    "AKYO_0010A|103": "",
    "AKYO_0035A|17": "",
    "AKYO_0035A|89": "S 口だけは達者→'finja ser' (EN 'pretend'); 'habilidoso' (fala a Kirino)",
    "AKYO_0039A|70": "",
    "AKYO_0039A|74": "S 'eles' (três garotas)",
}
_F = {
    # 1ª versão: o revisor reescrevia a frase (pt_final usado direto)
    "enpt14_semraciocinio_reescrita": {
        "_AKYO_0000A|11": "S 'nosso' mantido (citação descartada por aspas diferentes)",
        "_AKYO_0000A|62": "S 'conhecê-la' mantido", "_AKYO_0000A|75": "R suavizado; só acrescentou 'né?'",
        "_BKIR_0004T|82": "", "AKYO_0039A|132": "S 'quieto' (Kirino, feminino)",
        "AKYO_0010A|35": "S 'meu quarto' mantido", "AKYO_0010A|43": "",
        "AKYO_0010A|59": "S 'ele… um cara' (Kuroneko)", "AKYO_0010A|91": "",
        "AKYO_0010A|103": "S 'minha irmãzinha' (o rascunho estava certo)", "AKYO_0035A|17": "SN 'cebo' no lugar de 'isca'",
        "AKYO_0035A|89": "S 'finja' mantido", "AKYO_0039A|70": "", "AKYO_0039A|74": "S 'eles' mantido"},
    "enpt14_raciocinio_reescrita": {
        "_AKYO_0000A|11": "A corrigiu 'meu'; acrescentou '(Destiny Record)'", "_AKYO_0000A|62": "",
        "_AKYO_0000A|75": "R suavizado", "_BKIR_0004T|82": "-C pendente (raciocínio esgotou os tokens)",
        "AKYO_0039A|132": "", "AKYO_0010A|35": "S 'você se reuniu' (singular)", "AKYO_0010A|43": "N 'por ter intrudido'",
        "AKYO_0010A|59": "S 'ele… um sujeito' (Kuroneko)", "AKYO_0010A|91": "", "AKYO_0010A|103": "",
        "AKYO_0035A|17": "N '…desvantagem, direito?'", "AKYO_0035A|89": "S 'finja', 'habilidoso' mantidos",
        "AKYO_0039A|70": "N 'Pessoas, há alguma objeção?'", "AKYO_0039A|74": "S 'eles' mantido"},
    # 2ª versão: correções pontuais aplicadas pelo programa
    "enpt14_semraciocinio_pontual": {
        "_AKYO_0000A|11": "S 'nosso'→'seu' (continua errado)", "_AKYO_0000A|62": "", "_AKYO_0000A|75": "R suavizado",
        "_BKIR_0004T|82": "", "AKYO_0039A|132": "S 'chorando'", "AKYO_0010A|35": "S não corrigido",
        "AKYO_0010A|43": "", "AKYO_0010A|59": "SN 'Um cara problemático'; 'A primeira'; 'línga'",
        "AKYO_0010A|91": "", "AKYO_0010A|103": "", "AKYO_0035A|17": "", "AKYO_0035A|89": "SN 'Embora minha finja'",
        "AKYO_0039A|70": "", "AKYO_0039A|74": "S 'eles'"},
    "enpt14_raciocinio_pontual": {
        "_AKYO_0000A|11": "", "_AKYO_0000A|62": "S 'conhecê-la' mantido", "_AKYO_0000A|75": "R suavizado",
        "_BKIR_0004T|82": "", "AKYO_0039A|132": "SN 'choramingando'; 'não é?.'", "AKYO_0010A|35": "-C pendente (tokens)",
        "AKYO_0010A|43": "T 'Kiririn-san' (氏 = -shi)", "AKYO_0010A|59": "", "AKYO_0010A|91": "",
        "AKYO_0010A|103": "N 'as amigas da amigas da irmãzinha'", "AKYO_0035A|17": "",
        "AKYO_0035A|89": "SN 'aos minha pés'; 'habilidoso'", "AKYO_0039A|70": "", "AKYO_0039A|74": "S 'eles'"},
}
for _ex, _fin in _F.items():
    AV3[_ex] = {k: (_R14[k], _fin[k]) for k in _R14}


# benchmark completo, estratégia B (revisor qwen3:8b sem raciocínio, correções pontuais) — (rascunho, final)
AV3["enpt50"] = {
    "_AKYO_0000A|11": ("SA 我が→'nosso' (EN); 'conhecido como' (EN)", "SA 'nosso'→'seu' (continua errado)"),
    "_AKYO_0000A|12": ("S 狭間→'vale' (EN 'valley')", "S 'vale' mantido"),
    "_AKYO_0000A|13": ("", ""),
    "_AKYO_0000A|39": ("N 'Okayokayokay~' (inglês no PT)", "N 'Okayokayokay~'"),
    "_AKYO_0000A|45": ("", ""),
    "_AKYO_0000A|47": ("", ""),
    "_AKYO_0000A|50": ("O 妖精 (fada) omitido", "ON 'o sua destino' (introduzido pela revisão)"),
    "_AKYO_0000A|56": ("", ""),
    "_AKYO_0000A|62": ("S 'conhecê-la' (gênero inventado)", "N 'conhecê-te' (gênero corrigido, forma errada)"),
    "_AKYO_0000A|73": ("", ""),
    "_AKYO_0000A|75": ("R っつーの suavizado", "R suavizado"),
    "_AKYO_0000A|81": ("", ""),
    "_BKIR_0004T|82": ("", ""),
    "_BKIR_0004T|136": ("", ""),
    "_BKIR_0011A|107": ("-C rascunho repetiu segmento", "-C pendente"),
    "_BKIR_0016A|66": ("", ""),
    "_BKIR_0018A|190": ("AC blocos multiplicados", "-C pendente"),
    "_BKIR_0019A|232": ("", ""),
    "_BKIR_0020T|25": ("SC 'ｎａ――'", "-C pendente"),
    "_BKIR_0032A|227": ("", ""),
    "AKYO_0000A|83": ("O 体よく omitido", "O 体よく omitido"),
    "AKYO_0030A|60": ("", ""),
    "AKYO_0030A|106": ("R pergunta retórica (だぜ？) virou afirmação", "R idem"),
    "AKYO_0035A|228": ("T 'o Kiririn-shi'; 【】 ausente", "-C pendente: 【】"),
    "AKYO_0038T|96": ("", ""),
    "AKYO_0038T|109": ("", ""),
    "AKYO_0039A|132": ("S 喚いてた→'choramingando'", "S idem"),
    "AKYO_0045A|72": ("", "-C pendente: 【】"),
    "AKYO_0010A|33": ("", ""),
    "AKYO_0010A|35": ("S 'eles'; アンタの部屋→'meu quarto'", "S 'meu quarto' mantido ('eles'→'vocês' corrigido)"),
    "AKYO_0010A|43": ("", ""),
    "AKYO_0010A|59": ("", ""),
    "AKYO_0010A|63": ("N 'uma garota que eu meio que me importo'", "N idem"),
    "AKYO_0010A|72": ("", ""),
    "AKYO_0010A|74": ("N 'Não estava meu quarto bom o suficiente?' (decalque do EN)", "SN 'minha quarto', 'eu fez' (introduzido)"),
    "AKYO_0010A|84": ("", ""),
    "AKYO_0010A|91": ("", ""),
    "AKYO_0010A|103": ("", "S 'amigas da minha irmãzinha' (introduzido; o rascunho estava certo)"),
    "AKYO_0035A|17": ("", ""),
    "AKYO_0035A|37": ("", ""),
    "AKYO_0035A|38": ("", ""),
    "AKYO_0035A|64": ("S 始まってる→'Já vai começar'", "S idem"),
    "AKYO_0035A|89": ("S 'finja ser habilidoso' (EN)", "SN 'aos minhaus pés' (introduzido)"),
    "AKYO_0035A|91": ("S 邪気眼電波女→'garota maliciosa e delirante' (EN)", "S idem"),
    "AKYO_0035A|94": ("", ""),
    "AKYO_0039A|23": ("S 疲れる→'parceiros tão irritantes' (EN 'annoying')", "S idem"),
    "AKYO_0039A|36": ("N '\"se\"' (decalque do EN)", "N idem"),
    "AKYO_0039A|70": ("", ""),
    "AKYO_0039A|72": ("S あるっちゃある→'existe uma'", "S idem"),
    "AKYO_0039A|74": ("S 'eles' (três garotas)", "S idem"),
}

# teste controlado (EN errado de propósito): B = (rascunho, final); A = só final (estratégia direta)
AV3["controle_B"] = {
    "_AKYO_0000A|11": ("S 'nosso'", "S 'seu'"),
    "_AKYO_0000A|75": ("R 'Por favor, não se preocupe'", "R idem"),
    "_BKIR_0004T|82": ("S 'Eu corrigi!'", "S idem"),
    "AKYO_0010A|35": ("S 'todo mundo nesse quarto'", "SN 'vocês nesse quarto está'"),
    "AKYO_0010A|72": ("S 'ela está'", "SN 'você está no seu quarto dele'"),
    "AKYO_0010A|84": ("S 'ela está me chutando'", "SN 'eu está me chutando'"),
    "AKYO_0010A|91": ("A 'já te falei duas vezes'", "A idem"),
    "AKYO_0010A|103": ("S 'Ele trouxe… quarto dele'", "SN 'quarto dvocê' (bug de substituição, corrigido depois)"),
    "AKYO_0035A|89": ("S 'está quase no meu nível' (negação perdida)", "S idem"),
    "AKYO_0039A|23": ("T 'gente normal'", "T idem"),
}
CONTROLE_A = {
    "_AKYO_0000A|11": "S 'nosso'", "_AKYO_0000A|75": "R 'Não se preocupe com essas coisinhas, tá' (parcial)",
    "_BKIR_0004T|82": "S 'Corrigi!' (seguiu o EN)", "AKYO_0010A|35": "S 'quarto dela'",
    "AKYO_0010A|72": "", "AKYO_0010A|84": "S 'ela está me chutando' (seguiu o EN)", "AKYO_0010A|91": "",
    "AKYO_0010A|103": "", "AKYO_0035A|89": "A 'quase' (do EN), negação mantida", "AKYO_0039A|23": "",
}


def situacao(ras: str, fin: str) -> str:
    if fin.startswith("-"):
        return "pendente"
    r_ok, f_ok = ras.strip() == "", fin.strip() == ""
    if r_ok and f_ok:
        return "mantido_correto"
    if not r_ok and f_ok:
        return "corrigido"
    if r_ok and not f_ok:
        return "estragado"
    # os dois com problema: piorou se o final tem mais categorias de problema
    cr, cf = set(ras.split(" ")[0]), set(fin.split(" ")[0])
    if "S" in cr and "S" not in cf:
        return "corrigido_parcial"       # o erro de sentido saiu; sobrou problema menor
    if "S" not in cr and "S" in cf:
        return "estragado"
    return "nao_corrigido" if len(cf) <= len(cr) else "estragado"


def resumo(execucao: str) -> dict:
    import collections
    c = collections.Counter()
    for ras, fin in AV3[execucao].values():
        c[situacao(ras, fin)] += 1
        c["rascunhos_com_problema"] += ras.strip() != ""
        c["finais_com_problema"] += fin.strip() not in ("",) and not fin.startswith("-")
        c["finais_com_erro_de_sentido"] += "S" in fin.split(" ")[0] and not fin.startswith("-")
    return dict(c)


if __name__ == "__main__":
    for e in AV3:
        print(e, resumo(e))
    print("controle_A (estratégia direta):", sum(v == "" for v in CONTROLE_A.values()), "de", len(CONTROLE_A),
          "sem problema;", sum("S" in v.split(" ")[0] for v in CONTROLE_A.values()), "com erro de sentido")
