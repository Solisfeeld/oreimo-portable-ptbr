#!/usr/bin/env python3
"""T-8 — teste TEMPORÁRIO em memória da diagramação aprovada dos títulos longos das Dicas (D1). 16/12/2026.

Pedido: AG/PROMPT_MIKE_16DEZ_T8_AUTORIZACAO_TESTE_MEMORIA.md + AG/PROMPT_MIKE_16DEZ_T8_RETOMADA_TESTE_MEMORIA.md.
Só RAM do PPSSPP isolado (servidor_comandos.py rodando com a ISO entregue do D1, só leitura). Nada é gravado em disco do jogo.

Estrutura na RAM (medida em 16/12): cada texto do envpsp é uma string UTF-16 terminada em nulo, apontada por um objeto de 3 ponteiros
(início, fim, fim da capacidade; cap = fim + 2). A palavra-chave tem cópia-mestre + cópias montadas para a lista ("．08　…").
  - título: a quebra aprovada troca um espaço por "_" (mesmo comprimento) -> gravado no lugar;
  - descrição: texto da folha aprovada com "_" no início; se não couber, é gravado no espaço de uma string DOADORA (descrição longa
    de outra entrada, que não é aberta no teste) e os 3 ponteiros da descrição passam a apontar para lá.
Todos os bytes originais (strings e ponteiros) são guardados em <sessão>/t8_memoria_original.json antes de qualquer escrita;
`restaurar` grava tudo de volta e confere byte a byte.

Uso: t8_teste_memoria_16dez.py <dir_sessao> aplicar|sonda TEXTO|vazio|restaurar|conferir
"""
import csv
import json
import struct
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parents[2]
sys.path.insert(0, str(AQUI))
import conferencia_textual_06dez as CT  # noqa: E402

TITULOS = {  # token: quebra aprovada (folha 15/12, aprovada visualmente em 16/12)
    "2542": ["Quanto mais chance", "de vencer, melhor"],
    "2578": ["Papel absorvente", "da tradicional loja de washi"],
    "2593": ["Irmão mais velho da Kirino,", "não é?"],
    "2670": ["Nem Buda aguenta", "mais de três vezes"],
    "2728": ["Não tem como minha irmã ser", "tão fofa assim"],
}
OUTRAS_PAGINAS = {"2545", "2581"}  # páginas 2 do No. 08 e do No. 18 (entradas testadas): nunca doadoras
DESCR = {"2542": "2544", "2578": "2580", "2593": "2595", "2670": "2672", "2728": "2730"}


def cmd(sessao, *cs):
    """Protocolo de arquivos do servidor_comandos (o mesmo do cmd.py, sem o corte de 600 caracteres na impressão)."""
    d = Path(sessao) / "cmd"
    n = max([int(f.stem) for f in d.glob("*.txt")] + [0]) + 1
    f = d / f"{n:06d}.txt"
    f.write_text("\n".join(cs) + "\n", encoding="utf-8")
    r = f.with_suffix(".json")
    t0 = time.time()
    while not r.exists():
        if time.time() - t0 > 120:
            raise RuntimeError(f"prazo esgotado: {r}")
        time.sleep(0.1)
    time.sleep(0.05)
    res = json.loads(r.read_text(encoding="utf-8"))
    if len(res) != len(cs) or not all(x["ok"] for x in res):
        raise RuntimeError(json.dumps(res, ensure_ascii=False)[:800])
    return [x["res"] for x in res]


def u16(s):
    return s.encode("utf-16-le")


def achar_objeto(sessao, texto):
    """-> (endereço da string-mestre, endereço do objeto de 3 ponteiros), exigindo exatamente 1 objeto que aponte para uma cópia."""
    hits = cmd(sessao, "findbytes " + (u16(texto) + b"\0\0").hex())[0]
    achados = []
    for h in hits:
        a = int(h, 16)
        ptr = cmd(sessao, "findbytes " + struct.pack("<I", a).hex())[0]
        for p in ptr:
            pa = int(p, 16)
            b = bytes.fromhex(cmd(sessao, f"read {pa:#x} 12")[0])
            ini, fim, cap = struct.unpack("<3I", b)
            if ini == a and fim == a + 2 * len(texto) and cap == fim + 2:
                achados.append((a, pa))
    if len(achados) != 1:
        raise RuntimeError(f"objeto não único para {texto[:30]!r}: {achados} (cópias {hits})")
    return achados[0], hits


def main():
    sessao, modo = Path(sys.argv[1]), sys.argv[2]
    arq = sessao / "t8_memoria_original.json"
    env = {r["token"]: r for r in csv.DictReader(open(ROOT / "traducao/disco1/sistema/envpsp.tsv", encoding="utf-8"), delimiter="\t")}
    rev = {r["token"]: r for r in csv.DictReader(open(CT.REV, encoding="utf-8"), delimiter="\t") if r["disco"] == "1"}
    if modo == "aplicar":
        if arq.exists():
            raise SystemExit(f"{arq} já existe: restaure antes de aplicar de novo")
        reg = {"itens": [], "doadoras": []}
        usados = set()
        for t, qb in TITULOS.items():
            tit = env[t]["pt"]
            assert " ".join(qb) == tit, (t, qb, tit)
            novo_t = "_".join(qb)
            (a, pa), copias = achar_objeto(sessao, tit)
            reg["itens"].append({"token": t, "tipo": "titulo", "end": a, "obj": pa, "orig": tit, "novo": novo_t,
                                 "copias_lista": [c for c in copias if int(c, 16) != a]})
            d = DESCR[t]
            ent = env[d]["pt"]
            assert ent == rev[d]["pt_anterior"], d
            novo_d = "_" + rev[d]["pt_revisado"]
            (b, pb), _ = achar_objeto(sessao, ent)
            reg["itens"].append({"token": d, "tipo": "descricao", "end": b, "obj": pb, "orig": ent, "novo": novo_d})
            usados.add(d)
        # doadoras: descrições longas de entradas fora do teste (não abertas), maiores que cada descrição nova
        precisa = [i for i in reg["itens"] if i["tipo"] == "descricao" and len(i["novo"]) > len(i["orig"])]
        cand = sorted((r for r in env.values() if r["token"].isdigit() and 2516 <= int(r["token"]) <= 2745
                       and r["pt"] and r["token"] not in usados and r["token"] not in TITULOS
                       and int(r["token"]) not in range(2534, 2539) and r["token"] not in OUTRAS_PAGINAS), key=lambda r: -len(r["pt"]))
        for it in precisa:
            for r in cand:
                if len(r["pt"]) >= len(it["novo"]) and r["token"] not in {x["token"] for x in reg["doadoras"]}:
                    try:
                        (c, pc), _ = achar_objeto(sessao, r["pt"])
                    except RuntimeError:
                        continue
                    reg["doadoras"].append({"token": r["token"], "end": c, "obj": pc, "orig": r["pt"], "para": it["token"]})
                    it["doadora"] = r["token"]
                    break
            else:
                raise RuntimeError("sem doadora para " + it["token"])
        # guardar bytes originais (strings + objetos) ANTES de escrever
        for x in reg["itens"] + reg["doadoras"]:
            x["obj_bytes"] = cmd(sessao, f"read {x['obj']:#x} 12")[0]
            x["str_bytes"] = cmd(sessao, f"read {x['end']:#x} {2 * len(x['orig']) + 2}")[0]
        arq.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
        doad = {x["token"]: x for x in reg["doadoras"]}
        for it in reg["itens"]:
            novo = u16(it["novo"]) + b"\0\0"
            if len(it["novo"]) <= len(it["orig"]):
                cmd(sessao, f"write {it['end']:#x} {novo.hex()}")
                fim = it["end"] + 2 * len(it["novo"])
                cmd(sessao, f"write {it['obj']:#x} {struct.pack('<3I', it['end'], fim, fim + 2).hex()}")
            else:
                dd = doad[it["doadora"]]
                cmd(sessao, f"write {dd['end']:#x} {novo.hex()}")
                fim = dd["end"] + 2 * len(it["novo"])
                cmd(sessao, f"write {it['obj']:#x} {struct.pack('<3I', dd['end'], fim, fim + 2).hex()}")
        print(json.dumps({"aplicado": [(i["token"], i["tipo"], i.get("doadora")) for i in reg["itens"]]}, ensure_ascii=False))
    elif modo == "sonda":
        # SONDA do mecanismo (não é proposta): troca, no lugar, o 1º espaço de uma palavra-chave exibida na barra da janela de Record
        # por "_" (mesmo comprimento), para ver se a barra quebra a linha. Registrada no mesmo JSON e desfeita pelo "restaurar".
        texto = sys.argv[3]
        reg = json.loads(arq.read_text())
        (a, pa), _ = achar_objeto(sessao, texto)
        novo = texto.replace(" ", "_", 1)
        x = {"token": "sonda:" + texto, "tipo": "sonda", "end": a, "obj": pa, "orig": texto, "novo": novo,
             "obj_bytes": cmd(sessao, f"read {pa:#x} 12")[0], "str_bytes": cmd(sessao, f"read {a:#x} {2 * len(texto) + 2}")[0]}
        reg["itens"].append(x)
        arq.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
        hexnovo = (u16(novo) + bytes(2)).hex()
        cmd(sessao, f"write {a:#x} {hexnovo}")
        print(json.dumps({"sonda": novo}, ensure_ascii=False))
    elif modo == "vazio":
        # só depois de "aplicar": deixa título e descrição das páginas testadas SEM TEXTO (string vazia), para a máscara de tinta
        # (captura com texto − captura vazia, mesmo fundo e mesmo ícone). Desfazer = "restaurar" (bytes e ponteiros originais).
        reg = json.loads(arq.read_text())
        for it in reg["itens"]:
            o = cmd(sessao, f"read {it['obj']:#x} 12")[0]
            ini = struct.unpack("<3I", bytes.fromhex(o))[0]
            cmd(sessao, f"write {ini:#x} 0000", f"write {it['obj']:#x} {struct.pack('<3I', ini, ini, ini + 2).hex()}")
        print(json.dumps({"vazio": [i["token"] for i in reg["itens"]]}))
    elif modo in ("restaurar", "conferir"):
        reg = json.loads(arq.read_text())
        dif = []
        for x in reg["itens"] + reg["doadoras"]:
            if modo == "restaurar":
                cmd(sessao, f"write {x['end']:#x} {x['str_bytes']}", f"write {x['obj']:#x} {x['obj_bytes']}")
            o = cmd(sessao, f"read {x['obj']:#x} 12", f"read {x['end']:#x} {len(x['str_bytes']) // 2}")
            if o[0] != x["obj_bytes"] or o[1] != x["str_bytes"]:
                dif.append(x["token"])
        print(json.dumps({"modo": modo, "conferidos": len(reg["itens"]) + len(reg["doadoras"]), "diferentes": dif}))
        if modo == "restaurar" and not dif:
            arq.rename(arq.with_name("t8_memoria_original_RESTAURADO.json"))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
