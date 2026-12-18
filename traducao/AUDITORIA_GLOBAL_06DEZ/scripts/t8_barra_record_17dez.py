#!/usr/bin/env python3
"""T-8 (17/12/2026): barra do Record com as 5 palavras-chave de título longo (No. 06, 08, 18, 46, 64 do D1) — só RAM.

Pedido: AG/PROMPT_MIKE_17DEZ_T8_APROVACAO_V2_ENCERRAMENTO.md (pendência do plano de 16/12, DIAGNOSTICO_DEPURADOR_16DEZ.md §4 passo 5).
As janelas reais dessas palavras (AKYO_0045A@162, AKYO_0048A@114, AKYO_0145A@401/FAYA_0000A@59, DSAO_0024A@199, FAYA_0044A@168;
ROTAS_08DEZ/ROTAS_D1_JANELAS.tsv) só aparecem com o Record obtido na própria partida. Por isso o teste usa a janela REAL do checkpoint
(slot 6, BKIR_0058A@81; Record 20 "Tratar como estranho") e o método do 2º ciclo da s07 de 16/12: ANTES de a barra surgir, o objeto
(início, fim, capacidade) da string-mestre "Tratar como estranho" é apontado, só na RAM, para a string-mestre da palavra-chave, tal como
a ISO a carregou (v2: com U+000A; entrega: sem). A barra copia o texto quando surge (a cópia é conferida na RAM) e o desenha pelo
caminho de sempre (0x6d90c → 0x80494 → 0x78c04). Nada é escrito em strings; só os 12 bytes do objeto, guardados e restaurados logo
após a captura. (1ª tentativa da s22: redirecionar o objeto da CÓPIA com a barra já visível não tem efeito — a barra não muda.)

Uso (servidor_comandos rodando, slot 6 carregado, ANTES do círculo):
  t8_barra_record_17dez.py SESSAO ROTULO NO   (NO = 06|08|18|46|64)
  -> redireciona, círculo, esquerda, captura <ROTULO>_barra_NoXX, confere a cópia da barra na RAM, restaura e confere
"""
import json
import struct
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from t8_teste_memoria_16dez import cmd, u16  # noqa: E402

BARRA = "Tratar como estranho"
ALVOS = {  # No.: (texto da entrega, texto da ISO v2)
    "06": ("Cachoeira casamenteira do Kiyomizu-dera", "Cachoeira casamenteira \ndo Kiyomizu-dera"),
    "08": ("Quanto mais chance de vencer, melhor", "Quanto mais chance \nde vencer, melhor"),
    "18": ("Papel absorvente da tradicional loja de washi", "Papel absorvente \nda tradicional loja de washi"),
    "46": ("Nem Buda aguenta mais de três vezes", "Nem Buda aguenta \nmais de três vezes"),
    "64": ("Não tem como minha irmã ser tão fofa assim", "Não tem como minha irmã ser \ntão fofa assim"),
}


def hits(s, texto):
    return [int(h, 16) for h in cmd(s, "findbytes " + (u16(texto) + b"\0\0").hex())[0]]


def objeto_de(s, a, texto):
    out = []
    for p in cmd(s, "findbytes " + struct.pack("<I", a).hex())[0]:
        pa = int(p, 16)
        ini, fim, cap = struct.unpack("<3I", bytes.fromhex(cmd(s, f"read {pa:#x} 12")[0]))
        if ini == a and fim == a + 2 * len(texto) and cap >= fim + 2:
            out.append(pa)
    return out



def main():
    s, rot, no = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    reg = {"no": no}
    h = hits(s, BARRA)
    assert len(h) == 1, f"esperada só a mestre (barra ainda não surgiu): {h}"
    objs = objeto_de(s, h[0], BARRA)
    assert len(objs) == 1, objs
    obj = objs[0]
    orig = cmd(s, f"read {obj:#x} 12")[0]
    texto = None
    for t in ALVOS[no][::-1]:
        hh = hits(s, t)
        if hh:
            texto, a = t, hh[0]
            break
    assert texto is not None, f"No.{no}: string não encontrada na RAM"
    fim = a + 2 * len(texto)
    reg.update(mestre_barra=hex(h[0]), objeto=hex(obj), orig=orig, mestre_alvo=hex(a), hits_alvo=len(hh), texto=texto,
               com_lf="\n" in texto)
    arq = s / f"t8_barra_No{no}_original.json"
    arq.write_text(json.dumps(reg, indent=1, ensure_ascii=False), encoding="utf-8")
    cmd(s, f"write {obj:#x} {struct.pack('<3I', a, fim, fim + 2).hex()}")
    cmd(s, "press circle 4")
    cmd(s, "wait 3")
    cmd(s, "press left 4")
    cmd(s, "wait 2")
    cmd(s, f"shot {rot}_barra_No{no}")
    copias = [x for x in hits(s, texto) if x != a]
    reg["copias_novas_com_o_texto"] = [hex(x) for x in copias]
    cmd(s, f"write {obj:#x} {orig}")
    reg["restaurado"] = cmd(s, f"read {obj:#x} 12")[0] == orig
    arq.write_text(json.dumps(reg, indent=1, ensure_ascii=False), encoding="utf-8")
    if reg["restaurado"]:
        arq.rename(s / f"t8_barra_No{no}_RESTAURADO.json")
    print(json.dumps({k: reg[k] for k in ("no", "com_lf", "copias_novas_com_o_texto", "restaurado")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
