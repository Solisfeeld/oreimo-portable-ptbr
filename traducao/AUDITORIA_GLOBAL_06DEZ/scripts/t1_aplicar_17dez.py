#!/usr/bin/env python3
"""T-1 (17/12/2026) — aplica a alternativa D APROVADA pelo Mike (PROMPT_MIKE_17DEZ_T1_APROVACAO_D_T2.md) no arquivo de cena do D2
`_JDAI_0001A`, sem ISO:
  @168 PT: "E o mais difícil de tudo é que esta guerra＿não pode ser revelada."  (quebra forçada: "não pode ser revelada" inteiro)
  @169 PT: "A quem?"      @171: intacta.
Passos: (1) OBJ da cena montado EM MEMÓRIA com o construtor oficial (base JP do D2) ANTES; (2) backup do arquivo de cena (recusa
sobrescrever) em PF/_HISTORICO/T1_JDAI_0001A_17DEZ/; (3) troca exata das 2 linhas PT (+ NT de aprovação; ST ok nas 2 unidades);
(4) OBJ DEPOIS; validação: mesmo nº de blocos, mesmos tipos, blocos não textuais (vozes, comandos, saltos) byte a byte iguais, e só
os 2 blocos de texto de @168/@169 diferentes, relidos com o texto aprovado; @171 igual. Falha → restaura o backup.
Saída: AG/T1_JDAI_0001A_169_17DEZ/RESULTADO_T1_APLICACAO.json."""
import hashlib, json, shutil, subprocess, sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); CENA = ROOT / "traducao/disco2/cenas/_JDAI_0001A.txt"
BK = ROOT / "traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/T1_JDAI_0001A_17DEZ"; OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T1_JDAI_0001A_169_17DEZ"
NOVO = {"168": ("E o mais difícil de tudo é que ninguém pode saber desta guerra.", "E o mais difícil de tudo é que esta guerra＿não pode ser revelada."),
        "169": ("Ninguém quem?", "A quem?")}
NT = "T-1 17/12: alternativa D APROVADA pelo Mike (PROMPT_MIKE_17DEZ_T1_APROVACAO_D_T2.md); antes: \"{}\""

CODE = r"""
import sys, json, hashlib
sys.path.insert(0, 'ferramentas')
import construir, tradfile, oreimo_script as osc
from pathlib import Path
construir.SEM_INGLES = True
rd = osc.ResDat.load('build/extraido/disco2_jp/RES.DAT')
names = construir.load_names(disco='2')
p = Path('traducao/disco2/cenas/_JDAI_0001A.txt')
rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[], nome_sem_traducao=set())
ob = construir.build_scene(rd.obj(p.stem), tradfile.parse(p)[1], names, rep)
o = osc.parse_obj(ob)
print(json.dumps(dict(sha=hashlib.sha256(ob).hexdigest(), caixas_extras=rep['caixas_extras'], fallback_jp=rep['fallback_jp'],
     blocos=[[b.type, b.raw.hex(), b.text if hasattr(b, 'text') else None] for b in o.blocks])))
"""


def obj():
    p = subprocess.run([str(ROOT / "build/venv/bin/python"), "-c", CODE], cwd=ROOT, capture_output=True, text=True)
    if p.returncode:
        raise SystemExit(p.stderr[-3000:])
    return json.loads(p.stdout.strip().splitlines()[-1])


def editar(txt):
    linhas = txt.split("\n"); bloco = None; feitos = set()
    for i, l in enumerate(linhas):
        if l.startswith("@"):
            bloco = l.split()[0][1:]
        elif bloco in NOVO:
            velho, novo = NOVO[bloco]
            if l == "PT: " + velho:
                linhas[i] = "PT: " + novo; feitos.add(bloco + "pt")
            elif l.startswith("NT: ") and bloco + "pt" in feitos and bloco + "nt" not in feitos:
                linhas[i] = l + " | " + NT.format(velho); feitos.add(bloco + "nt")
            elif l.startswith("ST: ") and bloco + "nt" in feitos and bloco + "st" not in feitos:
                linhas[i] = "ST: ok"; feitos.add(bloco + "st")
    assert feitos == {"168pt", "168nt", "168st", "169pt", "169nt", "169st"}, feitos
    return "\n".join(linhas)


def main():
    OUT.mkdir(parents=True, exist_ok=True); BK.mkdir(parents=True, exist_ok=True)
    bk = BK / "_JDAI_0001A.txt"; assert not bk.exists(), bk
    antes_txt = CENA.read_text(encoding="utf-8"); antes = obj()
    shutil.copy2(CENA, bk)
    CENA.write_text(editar(antes_txt), encoding="utf-8")
    depois = obj()
    A, D = antes["blocos"], depois["blocos"]
    mud = [i for i, (x, y) in enumerate(zip(A, D)) if x[1] != y[1]]
    rel = dict(cena=str(CENA.relative_to(ROOT)), backup=str(bk.relative_to(ROOT)), obj_sha_antes=antes["sha"], obj_sha_depois=depois["sha"],
               blocos=(len(A), len(D)), tipos_iguais=[x[0] for x in A] == [y[0] for y in D], caixas_extras=(antes["caixas_extras"], depois["caixas_extras"]),
               fallback_jp=(antes["fallback_jp"], depois["fallback_jp"]), blocos_mudados=mud,
               tipos_dos_mudados=[D[i][0] for i in mud], textos_antes=[A[i][2] for i in mud], textos_depois=[D[i][2] for i in mud],
               sha256_cena_antes=hashlib.sha256(antes_txt.encode()).hexdigest(), sha256_cena_depois=hashlib.sha256(CENA.read_bytes()).hexdigest())
    ok = (len(A) == len(D) and rel["tipos_iguais"] and len(mud) == 2 and antes["caixas_extras"] == depois["caixas_extras"]
          and antes["fallback_jp"] == depois["fallback_jp"]
          and any("A quem?" in (t or "") for t in rel["textos_depois"]) and any("não pode ser revelada" in (t or "") for t in rel["textos_depois"]))
    rel["resultado"] = "OK" if ok else "FALHA — restaurado do backup"
    if not ok:
        shutil.copy2(bk, CENA)
    (OUT / "RESULTADO_T1_APLICACAO.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in rel.items()}, ensure_ascii=False, indent=1)[:3000])
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
