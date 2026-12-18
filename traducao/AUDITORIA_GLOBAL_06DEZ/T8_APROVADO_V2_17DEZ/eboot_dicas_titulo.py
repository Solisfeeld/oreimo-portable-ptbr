#!/usr/bin/env python3
"""T-8 (17/12/2026): título das Dicas O.R.E. em 2 linhas — patch LOCALIZADO no EBOOT do Disco 1 (só ISO de TESTE até a aprovação do Mike).

NÃO está ligado ao construir.py: só `ferramentas/../AG/scripts/t8_iso_teste_17dez.py` o usa. Diagnóstico e provas:
traducao/AUDITORIA_GLOBAL_06DEZ/T8_DICAS_TITULOS_LONGOS_15DEZ/DIAGNOSTICO_DEPURADOR_16DEZ.md e T8_CORRECAO_COMPLETA_17DEZ/.

Mecanismo (endereços do ELF; na RAM o módulo começa em 0x08804000, mesma premissa do eboot_pt.py):
* 0x6b9f8 (`jal 0x80494`, chamada EXCLUSIVA do título da página de Dicas, provada no jogo) passa a chamar AREA. A relocação R_MIPS_26
  que já existe nessa posição continua somando a base (o alvo novo é gravado sem base, como o original).
* AREA procura U+000A na string da palavra-chave (objeto: início em +12, fim em +16).
  - sem U+000A: grava y da descrição = y_base (global 0x08A9C41C, lida uma vez e guardada) e salta para 0x80494 com os registradores
    intactos -> as palavras-chave sem U+000A ficam exatamente como antes;
  - com U+000A: desenha [início, LF) em y e [LF+1, fim) em y + 28 (mesma escala 0,82, cores, sombra e argumentos), mudando só início/fim
    do objeto durante cada chamada e devolvendo os valores originais; depois grava y da descrição = y_base + 28.
  O laço da descrição (0x6bac8) relê a global a cada linha e só é alcançável depois do título (único leitor: 0x6bae8).
* AREA = 0x21b150: códigos de erro do middleware CRI ("E2010022303"…) na faixa 0x21b148–0x21b7b8, que NENHUMA relocação referencia
  (nem ponteiro, nem par HI16/LO16, nem R_MIPS_32) e sem posição de relocação dentro (o carregador não altera o código novo)
  — prova estática em AG/scripts/t8_area_eboot_17dez.py; prova no jogo (leitura/execução da faixa) no relatório do T-8.
"""
import hashlib
import struct

ELF_OFF = 0xC0
BASE = 0x08804000
PONTO = 0x6b9f8
JAL_ORIGINAL = 0x0C020125            # jal 0x80494
DESENHO = 0x80494
AREA = 0x21b150
FAIXA = (0x21b148, 0x21b7b8)
FAIXA_SHA256 = "4d0ac46b19ef6fa2"    # prefixo do sha256 dos bytes originais da faixa (EBOOT EN decifrado e EBOOT do D1 entregue)
Y_DESC = 0x08A9C41C                 # global do y da descrição (envpsp 2808 no D1; 80) na RAM
PASSO = 28

R = {n: i for i, n in enumerate("zero at v0 v1 a0 a1 a2 a3 t0 t1 t2 t3 t4 t5 t6 t7 s0 s1 s2 s3 s4 s5 s6 s7 t8 t9 k0 k1 gp sp fp ra".split())}


def _i(op, rs, rt, imm):
    return (op << 26) | (R[rs] << 21) | (R[rt] << 16) | (imm & 0xFFFF)


def _r(rs, rt, rd, funct):
    return (R[rs] << 21) | (R[rt] << 16) | (R[rd] << 11) | funct


def _hi_lo(addr):
    lo = addr & 0xFFFF
    lo_s = lo - 0x10000 if lo >= 0x8000 else lo
    return ((addr - lo_s) >> 16) & 0xFFFF, lo_s


def codigo():
    """-> lista de palavras do código novo (endereço AREA) e o deslocamento da palavra de dado (y_base guardado)"""
    c = []
    rotulos, pend = {}, []
    ram = lambda off: BASE + AREA + 4 * off
    NOP = 0
    lw = lambda rt, off, rs: _i(0x23, rs, rt, off)
    sw = lambda rt, off, rs: _i(0x2B, rs, rt, off)
    lwc1 = lambda ft, off, rs: (0x31 << 26) | (R[rs] << 21) | (ft << 16) | (off & 0xFFFF)
    swc1 = lambda ft, off, rs: (0x39 << 26) | (R[rs] << 21) | (ft << 16) | (off & 0xFFFF)
    addiu = lambda rt, rs, imm: _i(0x09, rs, rt, imm)
    lui = lambda rt, imm: _i(0x0F, "zero", rt, imm)
    orr = lambda rd, rs, rt: _r(rs, rt, rd, 0x25)
    addu = lambda rd, rs, rt: _r(rs, rt, rd, 0x21)
    lhu = lambda rt, off, rs: _i(0x25, rs, rt, off)
    jal_abs = lambda alvo: (3 << 26) | (((BASE + alvo) >> 2) & 0x3FFFFFF)
    j_abs = lambda alvo: (2 << 26) | (((BASE + alvo) >> 2) & 0x3FFFFFF)

    def br(op, rs, rt, rot):
        pend.append((len(c), rot))
        c.append(_i(op, rs, rt, 0))

    def rot(n):
        rotulos[n] = len(c)

    def sety(extra_reg):  # y da descrição = y_base + extra (y_base lido da global na 1ª vez e guardado em DADO)
        pend.append((len(c), "DADO_HI")); c.append(lui("at", 0))
        pend.append((len(c), "DADO_LO_LW")); c.append(lw("v0", 0, "at"))
        nome = f"Y_OK{len(c)}"                                    # rótulo único por cópia
        br(0x05, "v0", "zero", nome)
        c.append(lui("v1", _hi_lo(Y_DESC)[0]))                    # delay: executa nos dois caminhos
        c.append(lw("v0", _hi_lo(Y_DESC)[1], "v1"))
        pend.append((len(c), "DADO_LO_SW")); c.append(sw("v0", 0, "at"))
        rot(nome)
        c.append(addu("v0", "v0", extra_reg))
        c.append(sw("v0", _hi_lo(Y_DESC)[1], "v1"))

    c += [lw("v0", 12, "a1"), lw("v1", 16, "a1")]
    rot("LACO")
    br(0x04, "v0", "v1", "SEM_LF"); c.append(NOP)
    c += [lhu("at", 0, "v0"), addiu("at", "at", -10)]
    br(0x04, "at", "zero", "COM_LF"); c.append(NOP)
    br(0x04, "zero", "zero", "LACO"); c.append(addiu("v0", "v0", 2))
    rot("SEM_LF")
    c.append(orr("t9", "zero", "zero"))
    sety("t9")
    c += [j_abs(DESENHO), NOP]
    rot("COM_LF")
    c += [addiu("sp", "sp", -64), sw("ra", 40, "sp"), sw("s0", 44, "sp"), sw("s1", 48, "sp"), sw("s2", 52, "sp"), sw("s3", 56, "sp"),
          sw("a0", 4, "sp"), sw("a2", 8, "sp"), sw("a3", 12, "sp"), sw("t0", 16, "sp"), sw("t1", 20, "sp"), swc1(12, 24, "sp"),
          swc1(13, 28, "sp"), sw("t2", 32, "sp"), sw("t3", 36, "sp"), sw("zero", 0, "sp"),
          orr("s0", "a1", "zero"), lw("s1", 12, "a1"), lw("s2", 16, "a1"), orr("s3", "v0", "zero"),
          sw("s3", 16, "s0"),                                     # linha 1 = [início, LF)
          jal_abs(DESENHO), NOP,
          addiu("t9", "s3", 2), sw("t9", 12, "s0"), sw("s2", 16, "s0"),   # linha 2 = [LF+1, fim)
          lw("a0", 4, "sp"), orr("a1", "s0", "zero"), lw("a2", 8, "sp"), lw("a3", 12, "sp"), lw("t0", 16, "sp"),
          addiu("t0", "t0", PASSO), lw("t1", 20, "sp"), lwc1(12, 24, "sp"), lwc1(13, 28, "sp"), lw("t2", 32, "sp"), lw("t3", 36, "sp"),
          jal_abs(DESENHO), sw("zero", 0, "sp"),
          sw("s1", 12, "s0"), sw("s2", 16, "s0"),                 # objeto devolvido como estava
          addiu("t9", "zero", PASSO)]
    sety("t9")
    c += [lw("ra", 40, "sp"), lw("s0", 44, "sp"), lw("s1", 48, "sp"), lw("s2", 52, "sp"), lw("s3", 56, "sp"),
          _r("ra", "zero", "zero", 0x08), addiu("sp", "sp", 64)]
    dado = len(c)
    c.append(0)
    hi, lo = _hi_lo(ram(dado))
    for pos, nome in pend:
        if nome == "DADO_HI":
            c[pos] |= hi
        elif nome.startswith("DADO_LO"):
            c[pos] |= lo & 0xFFFF
        else:
            delta = rotulos[nome] - (pos + 1)
            c[pos] |= delta & 0xFFFF
    return c, dado


def aplicar(eboot: bytes) -> bytes:
    d = bytearray(eboot)
    if struct.unpack_from("<I", d, PONTO + ELF_OFF)[0] != JAL_ORIGINAL:
        raise ValueError("0x6b9f8 não tem o jal 0x80494 esperado")
    a, b = FAIXA
    if not hashlib.sha256(bytes(d[a + ELF_OFF:b + ELF_OFF])).hexdigest().startswith(FAIXA_SHA256):
        raise ValueError("faixa da área diferente da analisada")
    c, _ = codigo()
    if AREA + 4 * len(c) > b:
        raise ValueError("código maior que a faixa")
    for k, w in enumerate(c):
        struct.pack_into("<I", d, AREA + 4 * k + ELF_OFF, w)
    struct.pack_into("<I", d, PONTO + ELF_OFF, (3 << 26) | (AREA >> 2))   # relocação R_MIPS_26 existente soma a base
    return bytes(d)


if __name__ == "__main__":
    import sys
    sys.path.insert(0, __import__("os").path.dirname(__file__))
    import mipsdis
    c, dado = codigo()
    print(f"{len(c)} palavras ({4 * len(c)} B) em {AREA:#x}–{AREA + 4 * len(c):#x}; dado em +{4 * dado:#x}")
    for k, w in enumerate(c):
        print(f"{AREA + 4 * k:06x}: {w:08x}  {mipsdis.dis(w, BASE + AREA + 4 * k)}")
