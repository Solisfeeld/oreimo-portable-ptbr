#!/usr/bin/env python3
"""A6 — IMPORTAÇÃO OFICIAL das 2.567 unidades do Disco 2 (autorizada pelo Mike em 06/12/2026, "COMPLEMENTO — AUTORIZAÇÃO DA
IMPORTAÇÃO TEXTUAL"). Autorização de importação ≠ aprovação editorial: as unidades entram com ST: rev1 e o NT registra procedência,
grupo e "aprovação humana: NÃO REGISTRADA", como no inventário.

Mesmo procedimento do ensaio (ag11_ensaio_a6.py; FASE13 §9 / FASE14 §9), agora sobre os arquivos oficiais:
  0  pré-condição: refaz o ensaio numa raiz isolada a partir dos oficiais ATUAIS e exige 0 diferenças de PT em relação à F14;
     confere a procedência do CONSOLIDADO_CANDIDATO_2610.tsv (sha256 do MANIFESTO da F13 e dos hashes da F14).
  1  backup (tar.gz + sha256) de traducao/disco2/cenas, sistema/envpsp.tsv e sistema/album.tsv em
     traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/A6_IMPORTACAO_OFICIAL_06DEZ/ (recusa sobrescrever).
  3  patch das 7 truncadas (aplicar_patch7.py --destino traducao/disco2/cenas --aplicar).
  4  17 alterações editoriais da F13, troca condicionada (só se o PT atual = texto anterior registrado).
  5  importação das 2.567 (ferramentas/humana_disco2.py importar), só chaves vazias; marca NT correta.
  6  sincronizar_envpsp.py --disco 2 + alterações F13 do envpsp (L2 ×2 no 2619); album.tsv da CANDIDATA_RECURSOS da F14.
  7  validação: (a) toda unidade que já tinha PT continua igual, salvo as 7 + 17 listadas; ST das pré-existentes intacto;
     (b) as 2.567 = F14 e = ensaio (PT, ST); (c) cenas oficiais = raiz do ensaio, byte a byte depois de trocar só o rótulo do NT;
     (d) envpsp = ensaio; album = F14; (e) nenhum outro arquivo de traducao/disco2, ferramentas ou nomes.tsv mudou.
Não executa build, não gera ISO.
"""
import csv
import hashlib
import json
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ag11_ensaio_a6 as E  # noqa: E402

sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

D2 = ROOT / "traducao/disco2"
CENAS = D2 / "cenas"
ENV = D2 / "sistema/envpsp.tsv"
ALB = D2 / "sistema/album.tsv"
BK = ROOT / "traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/A6_IMPORTACAO_OFICIAL_06DEZ"
SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/AG11_A6_reprodutibilidade/IMPORTACAO_OFICIAL_06DEZ"
SHA_CONSOL = "2cb09c360a0e34a9c9c87ef787e9c5350c4915f9e72af7adf36f03ba06e13e57"
ROT_ENSAIO = "A6 ENSAIO 06/12 — importação experimental (NÃO é aprovação editorial)"
ROT_OFICIAL = "A6 06/12 — importação oficial autorizada pelo Mike (autorização de importação, NÃO é aprovação editorial)"
ROT_ENSAIO_ED = "A6 ENSAIO 06/12: alteração editorial F13"
ROT_OFICIAL_ED = "A6 06/12 (importação oficial): alteração editorial F13"


def rodar(*args):
    r = subprocess.run([sys.executable, *map(str, args)], cwd=ROOT, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def snapshot_outros():
    """sha de tudo que NÃO pode mudar: traducao/disco2 fora de cenas/envpsp/album, ferramentas/*.py, nomes.tsv"""
    s = E.oficiais()
    return {k: v for k, v in s.items() if not (k.startswith("traducao/disco2/cenas/") or k in (
        "traducao/disco2/sistema/envpsp.tsv", "traducao/disco2/sistema/album.tsv"))}


def main():
    rel = {}
    # 0 — pré-condições
    assert E.sha(E.CONSOL) == SHA_CONSOL, "consolidado diferente do registrado na F13/F14"
    man = (E.F13 / "CANDIDATA_EDITORIAL/MANIFESTO.tsv").read_text(encoding="utf-8")
    f14h = (E.F14 / "hashes/depois.sha256").read_text(encoding="utf-8")
    rel["procedencia_consolidado"] = dict(sha256=SHA_CONSOL, no_manifesto_F13=SHA_CONSOL in man, nos_hashes_F14=SHA_CONSOL in f14h)
    assert SHA_CONSOL in man and SHA_CONSOL in f14h
    rc, out = rodar(Path(__file__).resolve().parent / "ag11_ensaio_a6.py")
    if rc:
        raise SystemExit("ensaio (pré-condição) falhou:\n" + out[-3000:])
    ens = json.loads((E.SAI / "ENSAIO_A6_RESULTADO.json").read_text(encoding="utf-8"))
    cf = ens["conferencia_F14"]
    assert cf["pt_diferente_da_F14"] == 0 and cf["inventario_igual_F14"] == 2567 and ens["oficiais_intactos"], cf
    rel["ensaio_pre_condicao"] = dict(pt_diferente_da_F14=0, inventario_igual_F14=2567, oficiais_intactos=True,
                                      editoriais=ens["passo4_editoriais"]["aplicadas"], importadas=ens["passo5_importacao"]["linhas"])

    # 1 — backup
    BK.mkdir(parents=True, exist_ok=True)
    tgz = BK / "disco2_cenas_envpsp_album_ANTES_A6.tar.gz"
    lst = [f"{E.sha(p)}  {p.relative_to(ROOT)}" for p in sorted(CENAS.glob("*.txt")) + [ENV, ALB]]
    if tgz.exists():
        # backup de uma tentativa anterior interrompida ANTES de qualquer gravação (ex.: trava do patch7): só reaproveito se os
        # oficiais atuais forem exatamente os do backup; senão, recuso
        registrado = (BK / "SHA256_ANTES_A6.txt").read_text(encoding="utf-8").strip().split("\n")
        if registrado != lst or (BK / "SHA256_BACKUP.txt").read_text(encoding="utf-8").split()[0] != E.sha(tgz):
            raise SystemExit(f"backup já existe ({tgz}) e os oficiais atuais NÃO são os dele; não sobrescrevo nem continuo")
        rel["backup_reaproveitado"] = "oficiais atuais = SHA256_ANTES_A6.txt (tentativa anterior parou antes de gravar)"
    else:
        with tarfile.open(tgz, "w:gz") as t:
            for p in (CENAS, ENV, ALB):
                t.add(p, arcname=str(p.relative_to(ROOT)))
        (BK / "SHA256_ANTES_A6.txt").write_text("\n".join(lst) + "\n", encoding="utf-8")
        (BK / "SHA256_BACKUP.txt").write_text(f"{E.sha(tgz)}  {tgz.name}\n", encoding="utf-8")
        tgz.chmod(0o444)
    rel["backup"] = dict(arquivo=str(tgz.relative_to(ROOT)), sha256=E.sha(tgz), arquivos=len(lst))

    outros_antes = snapshot_outros()
    antes = E.pts(CENAS)

    # 3 — patch das 7
    rc, out = rodar(E.PATCH7, "--destino", CENAS, "--aplicar", "--oficial-autorizado")   # autorização do Mike, 06/12
    rel["passo3_patch7"] = dict(rc=rc, saida=out.strip().splitlines()[-9:])
    if rc:
        raise SystemExit("passo 3 falhou (backup em " + str(tgz) + "):\n" + out)
    patch7 = [k for k, e in E.pts(CENAS).items() if e.pt != antes[k].pt]

    # 4 — editoriais F13, troca condicionada
    alt = E.ler(E.ALTER)
    feitas, conflito = [], []
    for r in alt:
        if r["cena"] == "envpsp":
            continue
        c, i = r["cena"], int(r["idx_jp"])
        p = CENAS / f"{c}.txt"
        s, ents = tradfile.parse(p)
        e = next(x for x in ents if x.idx == i)
        if not e.pt or e.pt == r["texto_escolhido_completo"]:
            continue
        if e.pt != r["texto_anterior_completo"]:
            conflito.append((c, i))
            continue
        e.pt = r["texto_escolhido_completo"]
        e.nt = (e.nt + " | " if e.nt else "") + f"{ROT_OFICIAL_ED} {r['origem_decisao']} (troca condicionada)"
        p.write_text(tradfile.render(s, ents), encoding="utf-8")
        feitas.append((c, i, r["origem_decisao"]))
    rel["passo4_editoriais"] = dict(aplicadas=len(feitas), conflitos=conflito, lista=feitas)
    assert not conflito and len(feitas) == 17, rel["passo4_editoriais"]

    # 5 — importação
    inv = {(r["cena"], int(r["idx"])): r for r in E.ler(E.INV)}
    atual = E.pts(CENAS)
    imp = [r for r in E.ler_bruto(E.CONSOL) if not atual[(r["cena"], int(r["idx"]))].pt]
    arq = BK / "importacao_A6_oficial_06dez.tsv"
    with open(arq, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(["cena", "idx", "jp", "pt", "estado", "observacoes"]) + "\n")
        for r in imp:
            campos = [r["cena"], r["idx"], r["jp"], r["pt-br"], "APROVADA",
                      "A6 oficial 06/12: APROVADA aqui = só gatilho técnico do importador, NÃO é aprovação editorial"]
            assert not any("\t" in x or "\n" in x for x in campos)
            f.write("\t".join(campos) + "\n")
    assert len(imp) == 2567 and all((r["cena"], int(r["idx"])) in inv for r in imp)
    rc, out = rodar(ROOT / "ferramentas/humana_disco2.py", "importar", arq)
    rel["passo5_importacao"] = dict(rc=rc, linhas=len(imp), saida=out.strip().splitlines()[-6:])
    if rc:
        raise SystemExit("passo 5 falhou (backup em " + str(tgz) + "):\n" + out[-3000:])
    marcadas = 0
    for p in sorted(CENAS.glob("*.txt")):
        s, ents = tradfile.parse(p)
        mud = False
        for e in ents:
            k = (p.stem, e.idx)
            if k in inv and "tradução humana (importada em" in e.nt:
                g = inv[k]
                e.nt = (f"{ROT_OFICIAL}; procedência: {g['origem']}; grupo: {g['grupo']}; aprovação humana: {g['aprovacao_humana']}")
                mud = True
                marcadas += 1
        if mud:
            p.write_text(tradfile.render(s, ents), encoding="utf-8")
    rel["passo5_marcas_nt"] = marcadas
    assert marcadas == 2567

    # 6 — envpsp e álbum
    rc, out = rodar(ROOT / "ferramentas/sincronizar_envpsp.py", "--disco", "2")
    if rc:
        raise SystemExit("sincronização do envpsp falhou:\n" + out)
    linhas = [l.split("\t") for l in ENV.read_text(encoding="utf-8").split("\n")]
    env_alt = []
    for r in alt:
        if r["cena"] != "envpsp":
            continue
        for l in linhas:
            if l and l[0] == r["idx_jp"] and len(l) > 3:
                if l[3] == r["texto_anterior_completo"]:
                    l[3] = r["texto_escolhido_completo"]
                    env_alt.append((r["idx_jp"], r["origem_decisao"], "trocado"))
                elif l[3] == r["texto_escolhido_completo"]:
                    env_alt.append((r["idx_jp"], r["origem_decisao"], "já igual"))
                else:
                    env_alt.append((r["idx_jp"], r["origem_decisao"], "CONFLITO: não troco"))
    ENV.write_text("\n".join("\t".join(l) for l in linhas), encoding="utf-8")
    (ALB).write_bytes((E.F14 / "CANDIDATA_RECURSOS/album.tsv").read_bytes())
    rel["passo6"] = dict(sincronizacao=out.strip().splitlines()[-2:], alteracoes_F13_envpsp=env_alt)

    # 7 — validação
    fim = E.pts(CENAS)
    f14 = E.pts(E.F14_CENAS)
    ens_c = E.pts(E.RAIZ / "traducao/disco2/cenas")
    previstos = set(patch7) | {(c, i) for c, i, _ in feitas}
    pre = [k for k, e in antes.items() if e.pt]
    alterada_indevida = [k for k in pre if fim[k].pt != antes[k].pt and k not in previstos]
    st_mudou = [k for k in pre if fim[k].st != antes[k].st]
    sobrescritas_inv = [k for k in inv if antes[k].pt]
    inv_dif_f14 = [k for k in inv if fim[k].pt != f14[k].pt or fim[k].st != f14[k].st]
    dif_ens = [k for k in fim if (fim[k].pt, fim[k].st) != (ens_c[k].pt, ens_c[k].st)]
    byte_ens = []
    for p in sorted(CENAS.glob("*.txt")):
        q = E.RAIZ / "traducao/disco2/cenas" / p.name
        a = p.read_text(encoding="utf-8")
        b = q.read_text(encoding="utf-8").replace(ROT_ENSAIO, ROT_OFICIAL).replace(ROT_ENSAIO_ED, ROT_OFICIAL_ED)
        if a != b:
            byte_ens.append(p.name)
    rel["validacao"] = dict(
        unidades=len(fim), com_pt_antes=len(pre), com_pt_depois=sum(1 for e in fim.values() if e.pt),
        vazias_depois=[k for k, e in fim.items() if not e.pt],
        pt_preexistente_alterado_previsto=sorted(previstos), pt_preexistente_alterado_INDEVIDO=alterada_indevida,
        st_preexistente_alterado=st_mudou, inventario_que_ja_tinha_pt=sobrescritas_inv,
        inventario_diferente_da_F14=inv_dif_f14, pt_st_diferente_do_ensaio=dif_ens[:20],
        cenas_diferentes_do_ensaio_apos_rotulo=byte_ens,
        pt_diferente_da_F14_total=sum(1 for k in f14 if fim[k].pt != f14[k].pt),
        envpsp_igual_ensaio=E.sha(ENV) == E.sha(E.RAIZ / "traducao/disco2/sistema/envpsp.tsv"),
        album_igual_F14=E.sha(ALB) == E.sha(E.F14 / "CANDIDATA_RECURSOS/album.tsv"),
        outros_arquivos_intactos=snapshot_outros() == outros_antes)
    v = rel["validacao"]
    ok = (not alterada_indevida and not st_mudou and not sobrescritas_inv and not inv_dif_f14 and not dif_ens and not byte_ens
          and v["pt_diferente_da_F14_total"] == 0 and v["envpsp_igual_ensaio"] and v["album_igual_F14"] and v["outros_arquivos_intactos"]
          and len(previstos) == 24)
    rel["resultado"] = "OK" if ok else "FALHA — restaurar do backup"
    depois = [f"{E.sha(p)}  {p.relative_to(ROOT)}" for p in sorted(CENAS.glob("*.txt")) + [ENV, ALB]]
    SAI.mkdir(parents=True, exist_ok=True)
    (SAI / "SHA256_DEPOIS_A6.txt").write_text("\n".join(depois) + "\n", encoding="utf-8")
    (SAI / "RESULTADO_IMPORTACAO_OFICIAL.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1, default=str),
                                                           encoding="utf-8")
    print(json.dumps({k: v for k, v in rel.items() if k != "passo4_editoriais"}, ensure_ascii=False, indent=1, default=str)[:5000])
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
