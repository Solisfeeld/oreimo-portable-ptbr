#!/usr/bin/env python3
"""T-8 — investigação pelo depurador do PPSSPP (16/12/2026, noite). Pedido: AG/PROMPT_MIKE_16DEZ_T8_APROVACAO_2LINHAS_INVESTIGACAO_DEPURADOR.md.

Só RAM do PPSSPP isolado (servidor_comandos.py com a ISO entregue do D1, só leitura). Nada é gravado em disco, no EBOOT ou no cartão.
Toda escrita guarda antes os bytes originais em <sessão>/t8_dep_original.json; `restaurar` devolve e confere byte a byte.

Modos:
  modulos                      -> módulos carregados (base do EBOOT na RAM, para converter PC em endereço do ELF)
  bp TEXTO                     -> ponto de parada de LEITURA (2 bytes) na string-mestre TEXTO: PC, RA, registradores e pilha
  bpaddr ADDR [TAM]            -> idem num endereço
  layout                       -> onde estão na RAM os números de layout da página de Dicas (envpsp 2799–2813)
  margem                       -> dados temporários p/ medir o rodapé: descrições 2544 e 2730 com as quebras aprovadas e y da
                                  descrição 80 -> 108 (28 px) em todas as cópias encontradas do layout
  troca TEXTO                  -> controle positivo: 1º espaço -> "_" no lugar (mesmo comprimento)
  lf TEXTO                     -> palavra-chave TEXTO com U+000A logo depois do espaço da quebra aprovada (sonda do `\\n`)
  leitores TEXTO N SEG         -> mantém um ponto de parada de LEITURA no texto da string-mestre e registra até N paradas em SEG s
                                  (PC, RA e pilha de cada uma), retomando o jogo depois de cada parada: quem lê a palavra-chave
  exec ADDR_ELF SEG            -> ponto de parada de EXECUÇÃO no endereço do ELF (+0x08804000) por até SEG s: o código roda nesta tela?
  semtexto                     -> (17/12) escala do título e da descrição das Dicas = 0,0 na cópia do layout (achada na RAM; D1 0x08A9C40C/0x08A9C420):
                                  a página é desenhada SEM texto, para a máscara de tinta (captura − sem texto); restaurar depois
  restaurar | conferir
"""
import json
import struct
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parents[2]
sys.path.insert(0, str(AQUI))
from t8_teste_memoria_16dez import cmd, achar_objeto, u16  # noqa: E402

PROP = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T8_DICAS_TITULOS_LONGOS_15DEZ/proposta_titulo_2linhas_16dez/medidas_proposta_2linhas.json"
QUEBRA_TIT = {"Quanto mais chance de vencer, melhor": "Quanto mais chance ", "Tratar como estranho": "Tratar ",
              "Não tem como minha irmã ser tão fofa assim": "Não tem como minha irmã ser "}
DOADORAS = ["2533", "2613", "2717", "2623"]   # as mesmas do teste de 16/12 (entradas não abertas)


def req(s, ev, **kw):
    return cmd(s, "req " + ev + " " + json.dumps(kw))[0]


def regs(s):
    r = req(s, "cpu.getAllRegs")
    out = {}
    for cat in r.get("categories", []):
        if cat.get("name") == "GPR":
            out = dict(zip(cat["registerNames"], [f"{v:08x}" for v in cat["uintValues"]]))
    return out


def parar_em(s, addr, tam=2, espera=4.0):
    req(s, "memory.breakpoint.add", address=addr, size=tam, enabled=True, log=False, read=True, write=False, change=False)
    t0, hit = time.time(), None
    try:
        while time.time() - t0 < espera:
            st = req(s, "cpu.status")
            if st.get("stepping"):
                hit = {"regs": regs(s)}
                try:
                    hit["pilha"] = req(s, "hle.backtrace").get("frames")
                except Exception as e:  # noqa: BLE001
                    hit["pilha_erro"] = repr(e)[:200]
                break
            time.sleep(0.2)
    finally:
        req(s, "memory.breakpoint.remove", address=addr, size=tam)
        if req(s, "cpu.status").get("stepping"):
            cmd(s, "resume")
    return hit


def guardar(s, reg, end, n):
    if any(x["end"] == end for x in reg.get("bytes", [])):
        return                                   # já guardado: o 1º registro é o original
    reg.setdefault("bytes", []).append({"end": end, "orig": cmd(s, f"read {end:#x} {n}")[0]})


def carregar_reg(s):
    f = s / "t8_dep_original.json"
    return (json.loads(f.read_text()) if f.exists() else {}), f


def gravar_string_em_doadora(s, reg, obj, texto, doadora_txt):
    (c, pc), _ = achar_objeto(s, doadora_txt)
    novo = u16(texto) + b"\0\0"
    assert len(novo) <= 2 * len(doadora_txt) + 2, "doadora curta"
    guardar(s, reg, c, 2 * len(doadora_txt) + 2); guardar(s, reg, obj, 12)
    cmd(s, f"write {c:#x} {novo.hex()}")
    fim = c + 2 * len(texto)
    cmd(s, f"write {obj:#x} {struct.pack('<3I', c, fim, fim + 2).hex()}")


def objetos(s, texto):
    """todos os objetos (string, objeto de 3 ponteiros) que apontam para uma cópia exata de TEXTO (ex.: mestre + cópia da janela)"""
    out = []
    for h in cmd(s, "findbytes " + (u16(texto) + b"\0\0").hex())[0]:
        a = int(h, 16)
        for p in cmd(s, "findbytes " + struct.pack("<I", a).hex())[0]:
            pa = int(p, 16)
            ini, fim, cap = struct.unpack("<3I", bytes.fromhex(cmd(s, f"read {pa:#x} 12")[0]))
            if ini == a and fim == a + 2 * len(texto) and cap >= fim + 2:
                out.append((a, pa))
    return out


def main():
    s, modo = Path(sys.argv[1]), sys.argv[2]
    env = {}
    import csv
    for r in csv.DictReader(open(ROOT / "traducao/disco1/sistema/envpsp.tsv", encoding="utf-8"), delimiter="\t"):
        env[r["token"]] = r["pt"]
    if modo == "modulos":
        print(json.dumps(req(s, "hle.module.list"), ensure_ascii=False)[:3000])
    elif modo in ("bp", "bpaddr"):
        if modo == "bp":
            (a, pa), copias = achar_objeto(s, sys.argv[3]); tam = 2
        else:
            a, pa, copias, tam = int(sys.argv[3], 16), None, [], int(sys.argv[4]) if len(sys.argv) > 4 else 4
        hit = parar_em(s, a, tam)
        print(json.dumps({"alvo": hex(a), "obj": hex(pa) if pa else None, "copias": copias, "hit": hit}, ensure_ascii=False))
    elif modo == "leitores":
        (a, pa), copias = achar_objeto(s, sys.argv[3])
        n, seg = int(sys.argv[4]), float(sys.argv[5])
        req(s, "memory.breakpoint.add", address=a, size=2, enabled=True, log=False, read=True, write=False, change=False)
        t0, hits = time.time(), []
        try:
            while time.time() - t0 < seg and len(hits) < n:
                if req(s, "cpu.status").get("stepping"):
                    r = regs(s)
                    try:
                        pilha = [f"{f['entry'] - 0x8804000:#x}@{f['pc'] - 0x8804000:#x}" for f in (req(s, "hle.backtrace").get("frames") or [])][:8]  # endereços do ELF
                    except Exception as e:  # noqa: BLE001
                        pilha = [repr(e)[:80]]
                    hits.append({"t": round(time.time() - t0, 2), "pc": r.get("pc"), "ra": r.get("ra"), "pilha": pilha})
                    cmd(s, "resume")
                else:
                    time.sleep(0.1)
        finally:
            req(s, "memory.breakpoint.remove", address=a, size=2)
            if req(s, "cpu.status").get("stepping"):
                cmd(s, "resume")
        print(json.dumps({"alvo": hex(a), "obj": hex(pa), "copias": copias, "paradas": hits}, ensure_ascii=False))
    elif modo == "exec":
        addr, seg = 0x08804000 + int(sys.argv[3], 16), float(sys.argv[4])
        req(s, "cpu.breakpoint.add", address=addr, enabled=True)
        t0, hit = time.time(), None
        try:
            while time.time() - t0 < seg:
                st = req(s, "cpu.status")
                if st.get("stepping"):
                    fr = req(s, "hle.backtrace").get("frames") or []
                    hit = {"pc": hex(st.get("pc", 0)), "pilha": [f"{f['entry'] - 0x8804000:#x}@{f['pc'] - 0x8804000:#x}" for f in fr][:6]}
                    break
                time.sleep(0.2)
        finally:
            req(s, "cpu.breakpoint.remove", address=addr)
            if req(s, "cpu.status").get("stepping"):
                cmd(s, "resume")
        print(json.dumps({"ponto_elf": sys.argv[3], "segundos": seg, "parou": hit}, ensure_ascii=False))
    elif modo == "layout":
        seq = struct.pack("<6I", 296, 40, 128, 128, 55, 42)
        hits = cmd(s, "findbytes " + seq.hex())[0]
        out = []
        for h in hits:
            a = int(h, 16)
            out.append({"end": h, "valores": cmd(s, f"read {a - 16:#x} 80")[0]})
        # também a forma "solta" (só x/y do título e a escala 0,82)
        alt = cmd(s, "findbytes " + struct.pack("<2If", 55, 42, 0.82).hex())[0]
        print(json.dumps({"seq_icone_titulo": out, "x_y_escala_titulo": alt}, ensure_ascii=False))
    elif modo == "margem":
        reg, f = carregar_reg(s)
        if f.exists():
            raise SystemExit("restaure antes")
        prop = {r["descricao_token"]: r["descricao"] for r in json.load(open(PROP))}
        doad = iter(DOADORAS)
        for tok in ("2544", "2730"):
            texto = "_".join(prop[tok])                 # linha vazia ("") vira "__" (parágrafo do No. 64)
            assert texto.replace("_", " ").split() == env[tok].replace("_", " ").split(), tok
            (b, pb), _ = achar_objeto(s, env[tok])
            gravar_string_em_doadora(s, reg, pb, texto, env[next(doad)])
        # y da descrição: 80 -> 108 nas cópias do layout (seq. 296,40,128,128,55,42,<0,82>,?,?,56,80)
        seq = struct.pack("<6I", 296, 40, 128, 128, 55, 42)
        alvos = []
        for h in cmd(s, "findbytes " + seq.hex())[0]:
            a = int(h, 16)
            blk = bytes.fromhex(cmd(s, f"read {a:#x} 64")[0])
            for k in range(24, 60, 4):
                if struct.unpack_from("<I", blk, k)[0] == 56 and struct.unpack_from("<I", blk, k + 4)[0] == 80:
                    alvos.append(a + k + 4)
        for y in alvos:
            guardar(s, reg, y, 4); cmd(s, f"write {y:#x} {struct.pack('<I', 108).hex()}")
        reg["y_desc"] = [hex(y) for y in alvos]
        f.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
        print(json.dumps({"margem": "aplicada", "y_desc": reg["y_desc"]}))
    elif modo == "lf":
        reg, f = carregar_reg(s)
        t = sys.argv[3]
        novo = QUEBRA_TIT[t] + "\n" + t[len(QUEBRA_TIT[t]):]
        (a, pa), _ = achar_objeto(s, t)
        usadas = {x.get("doadora") for x in reg.get("lf", [])}
        dtok = next(d for d in reversed(DOADORAS) if d not in usadas)
        gravar_string_em_doadora(s, reg, pa, novo, env[dtok])
        reg.setdefault("lf", []).append({"texto": t, "novo": novo, "doadora": dtok})
        f.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
        print(json.dumps({"lf": novo}, ensure_ascii=False))
    elif modo in ("lftodos", "trocatodos"):   # o mesmo em TODOS os objetos (mestre + cópias que a tela montou ao abrir)
        reg, f = carregar_reg(s)
        t = sys.argv[3]
        obs = objetos(s, t)
        usadas = {x.get("doadora") for x in reg.get("lf", [])}
        livres = [d for d in DOADORAS if d not in usadas]
        for k, (a, pa) in enumerate(obs):
            if modo == "lftodos":
                novo = QUEBRA_TIT[t] + "\n" + t[len(QUEBRA_TIT[t]):]
                gravar_string_em_doadora(s, reg, pa, novo, env[livres[k]])
                reg.setdefault("lf", []).append({"texto": t, "novo": novo, "doadora": livres[k], "obj": hex(pa)})
            else:
                novo = t.replace(" ", "_", 1)
                guardar(s, reg, a, 2 * len(t) + 2)
                cmd(s, f"write {a:#x} {(u16(novo) + bytes(2)).hex()}")
        f.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
        print(json.dumps({modo: [hex(pa) for a, pa in obs]}, ensure_ascii=False))
    elif modo == "troca":      # controle positivo: troca no lugar, mesmo comprimento (ex.: 1º espaço -> "_")
        reg, f = carregar_reg(s)
        t = sys.argv[3]; novo = t.replace(" ", "_", 1)
        (a, pa), _ = achar_objeto(s, t)
        guardar(s, reg, a, 2 * len(t) + 2)
        cmd(s, f"write {a:#x} {(u16(novo) + bytes(2)).hex()}")
        f.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
        print(json.dumps({"troca": novo}, ensure_ascii=False))
    elif modo == "semtexto":
        reg, f = carregar_reg(s)
        hits = cmd(s, "findbytes " + struct.pack("<6I", 296, 40, 128, 128, 55, 42).hex())[0]   # cópia do layout (D1 0x08A9C3F4)
        assert len(hits) == 1, hits
        base = int(hits[0], 16)
        for end, esperado in ((base + 0x18, 0.82), (base + 0x2C, 0.7)):
            v = struct.unpack("<f", bytes.fromhex(cmd(s, f"read {end:#x} 4")[0]))[0]
            assert abs(v - esperado) < 1e-6, (hex(end), v)
            guardar(s, reg, end, 4)
            cmd(s, f"write {end:#x} 00000000")
        f.write_text(json.dumps(reg))
        print(json.dumps({"semtexto": "escalas 0,82/0,7 -> 0,0", "areas": len(reg["bytes"])}))
    elif modo in ("restaurar", "conferir"):
        reg, f = carregar_reg(s)
        dif = []
        for x in reversed(reg.get("bytes", [])):
            if modo == "restaurar":
                cmd(s, f"write {x['end']:#x} {x['orig']}")
        for x in reg.get("bytes", []):
            if cmd(s, f"read {x['end']:#x} {len(x['orig']) // 2}")[0] != x["orig"]:
                dif.append(hex(x["end"]))
        print(json.dumps({"modo": modo, "areas": len(reg.get("bytes", [])), "diferentes": dif}))
        if modo == "restaurar" and not dif:
            f.rename(f.with_name("t8_dep_original_RESTAURADO.json"))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
