#!/usr/bin/env python3
"""Pré-integração 17/11 — ENSAIO da proteção das 2.610 unidades reservadas do Disco 2 (só em cópias descartáveis).

Situação (conferida): o motivo de cada reserva existe hoje SÓ na coluna `observacoes` de humana/pendentes.tsv (o Mike
retirou a coluna `motivo` de reservadas.tsv em 07/11). Depois da importação das traduções externas, `exportar` regera
pendentes.tsv só com unidades SEM PT → 0 linhas → os 2.610 motivos se perdem (demonstrado na Fase 11).

Duas estratégias, cada uma ensaiada numa raiz descartável (cópia de ferramentas/ + traducao/disco2/, sem a auditoria):
  A  (Fase 11) reservadas.tsv no formato antigo COM a coluna `motivo` (FASE11…/PROPOSTA_MIGRACAO/
     reservadas_com_motivo_PROPOSTA.tsv) — a ferramenta lê nativamente; REVERTE a retirada da coluna feita pelo Mike.
  B  (sem reverter a decisão de 07/11) reservadas.tsv intacto; os motivos vão para um arquivo próprio, só leitura e com
     hash: humana/motivos_reservas_2610.tsv (cena, idx, motivo), extraído com o MESMO decodificador da ferramenta
     (humana_disco2._motivos_historicos), antes de qualquer exportar.
Em cada uma: aplica-se a estratégia → os dados da candidata F14 (cenas, album, envpsp, oreimo_script) entram na cópia
(simula a integração) → rodam-se DE PROPÓSITO `exportar`, `revisao --todas`, `validar todas` e `reservadas` (este regrava reservadas.tsv) → confere-se:
  * os 2.610 motivos continuam recuperáveis e iguais aos originais (texto a texto);
  * as chaves (cena, idx) das reservas não mudam; reservadas.tsv não muda (B) / muda só o que a ferramenta completa (A);
  * o PT das 2.610 unidades nas cenas da cópia continua igual ao da F14 (nenhuma unidade reservada alterada);
  * NENHUM arquivo oficial muda (sha256 antes/depois).
  python3 ensaio_protecao_2610.py"""
import csv, hashlib, importlib, json, shutil, subprocess, sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
F14 = ROOT / "build/fase14/raiz"
PROP = ROOT / "traducao/disco2/auditoria_pre_integracao/FASE11_ENSAIO_IMPORTACAO/PROPOSTA_MIGRACAO/reservadas_com_motivo_PROPOSTA.tsv"
BASE = ROOT / "build/pre_integracao_17nov/ensaio_d2"
OUT = Path(__file__).resolve().parent.parent / "ensaio_2610"
csv.field_size_limit(10 ** 8)


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def oficiais():
    fs = sorted((ROOT / "traducao/disco2/humana").glob("*.tsv")) + sorted((ROOT / "traducao/disco2/cenas").glob("*.txt")) + \
        sorted((ROOT / "traducao/disco2/sistema").glob("*.tsv")) + [ROOT / "ferramentas/humana_disco2.py", ROOT / "ferramentas/oreimo_script.py"]
    return {str(f.relative_to(ROOT)): sha(f) for f in fs}


def montar(nome):
    raiz = BASE / nome
    if raiz.exists(): shutil.rmtree(raiz)
    raiz.mkdir(parents=True)
    shutil.copytree(ROOT / "ferramentas", raiz / "ferramentas", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(ROOT / "traducao/disco2", raiz / "traducao/disco2",
                    ignore=shutil.ignore_patterns("auditoria_pre_integracao", "cenas_backup_candidata", "__pycache__"))
    for extra in ("traducao/nomes.tsv", "GLOSSARIO.md", "FORMATOS.md"):
        if (ROOT / extra).exists():
            (raiz / extra).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(ROOT / extra, raiz / extra)
    return raiz


def aplicar_f14(raiz):
    for f in (F14 / "traducao/disco2/cenas").glob("*.txt"):
        shutil.copy2(f, raiz / "traducao/disco2/cenas" / f.name)
    for f in ("album.tsv", "envpsp.tsv"):
        shutil.copy2(F14 / "traducao/disco2/sistema" / f, raiz / "traducao/disco2/sistema" / f)
    shutil.copy2(F14 / "ferramentas/oreimo_script.py", raiz / "ferramentas/oreimo_script.py")


def rodar(raiz, *args):
    r = subprocess.run([sys.executable, str(raiz / "ferramentas/humana_disco2.py"), *args], cwd=raiz, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip().splitlines()[-3:]


def ler_ferramenta(raiz):
    sys.path.insert(0, str(raiz / "ferramentas"))
    for m in ("humana_disco2", "tradfile"):
        sys.modules.pop(m, None)
    h = importlib.import_module("humana_disco2")
    sys.path.pop(0)
    return h


def pt_reservadas(raiz, chaves):
    sys.path.insert(0, str(raiz / "ferramentas")); sys.modules.pop("tradfile", None)
    import tradfile
    sys.path.pop(0)
    out = {}
    for cena in sorted({c for c, _ in chaves}):
        for e in tradfile.parse(raiz / "traducao/disco2/cenas" / f"{cena}.txt")[1]:
            if (cena, str(e.idx)) in chaves: out[(cena, str(e.idx))] = e.pt
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    antes = oficiais()
    # motivos originais (o decodificador da própria ferramenta, sobre o pendentes.tsv OFICIAL, só leitura)
    h = ler_ferramenta(ROOT)
    motivos = {(c, str(i)): m for (c, i), m in h._motivos_historicos().items()}
    prop = {(r["cena"], r["idx"]): r["motivo"] for r in csv.DictReader(open(PROP, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
    res_oficial = [(r["cena"], r["idx"]) for r in csv.DictReader(open(ROOT / "traducao/disco2/humana/reservadas.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)]
    rel = {"motivos_no_pendentes_oficial": len(motivos), "chaves_reservadas_oficial": len(set(res_oficial)),
           "motivos_iguais_a_proposta_F11": sum(1 for k in prop if motivos.get(k) == prop[k]), "proposta_F11_linhas": len(prop),
           "chaves_motivos_iguais_reservadas": set(motivos) == set(res_oficial)}
    # arquivo da estratégia B (vai para a pasta da pré-integração; é o artefato a integrar)
    arq_b = OUT / "motivos_reservas_2610.tsv"
    with open(arq_b, "w", encoding="utf-8", newline="") as fh:
        fh.write("cena\tidx\tmotivo\n")
        for (c, i) in res_oficial: fh.write(f"{c}\t{i}\t{motivos[(c, i)]}\n")
    rel["motivos_reservas_2610.tsv_sha256"] = sha(arq_b)
    pt_f14 = pt_reservadas(F14, set(res_oficial))
    rel["F14_reservadas_com_PT"] = sum(1 for v in pt_f14.values() if v.strip())
    for nome in ("A_reservadas_com_motivo", "B_arquivo_de_motivos"):
        raiz = montar(nome)
        if nome.startswith("A"):
            shutil.copy2(PROP, raiz / "traducao/disco2/humana/reservadas.tsv")
        else:
            shutil.copy2(arq_b, raiz / "traducao/disco2/humana/motivos_reservas_2610.tsv")
        sha_res_antes = sha(raiz / "traducao/disco2/humana/reservadas.tsv")
        aplicar_f14(raiz)
        passos = {}
        for args in (("exportar",), ("revisao", "--todas"), ("validar", "todas"), ("reservadas",)):
            passos[" ".join(args)] = rodar(raiz, *args)
        hr = ler_ferramenta(raiz)
        if nome.startswith("A"):
            mot_depois = {(c, str(i)): m for (c, i), m in hr._reservadas().items()}
        else:
            mot_depois = {(r["cena"], r["idx"]): r["motivo"] for r in csv.DictReader(open(raiz / "traducao/disco2/humana/motivos_reservas_2610.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
        pend = list(csv.DictReader(open(raiz / "traducao/disco2/humana/pendentes.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
        res_depois = [(r["cena"], r["idx"]) for r in csv.DictReader(open(raiz / "traducao/disco2/humana/reservadas.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)]
        pt_depois = pt_reservadas(raiz, set(res_oficial))
        rel[nome] = {
            "passos": passos,
            "pendentes.tsv_linhas_depois": len(pend),
            "motivos_recuperaveis_depois": sum(1 for k in res_oficial if mot_depois.get(k, "").strip()),
            "motivos_iguais_aos_originais": sum(1 for k in res_oficial if mot_depois.get(k) == motivos[k]),
            "chaves_reservadas_iguais": res_depois == res_oficial,
            "reservadas.tsv_inalterado_pelos_passos": sha(raiz / "traducao/disco2/humana/reservadas.tsv") == sha_res_antes,
            "PT_das_2610_igual_F14": sum(1 for k in res_oficial if pt_depois.get(k) == pt_f14.get(k)),
        }
    depois = oficiais()
    rel["oficiais_inalterados"] = antes == depois
    rel["oficiais_conferidos"] = len(antes)
    json.dump(rel, open(OUT / "RESULTADO_ENSAIO_2610.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(rel, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
