#!/usr/bin/env python3
"""Matriz de cobertura D1/D2 — v2 (06/12/2026, depois da importação oficial A6 e da integração do tipo 104). Só leitura.

Reaproveita a varredura de sessões de teste do v1 (matriz_cobertura.py, executado numa saída temporária) e acrescenta, por cena, os
8 níveis pedidos pelo Mike (item 11 da continuidade de 06/12):
  1 inventariado | 2 extraído | 3 traduzido | 4 revisado (ST ok) | 5 integrado nos arquivos oficiais | 6 validado tecnicamente
  | 7 visto em teste (cena CITADA por teste automático; não prova revisão de todas as caixas) | 8 validado integralmente no jogo
O nível 8 nunca é preenchido por script: só com registro do Mike. Parte 3: indicadores por disco com os estados textuais do
complemento de 06/12 (inexistente, aguardando revisão, revisado, preparado aguardando importação, integrado experimentalmente,
integrado oficialmente, validado tecnicamente, aprovado editorialmente, aprovado definitivamente).

Uso: matriz_cobertura_v2.py SAIDA.tsv   (não sobrescreve arquivo existente)
"""
import json
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

V1 = Path(__file__).resolve().parent / "matriz_cobertura.py"
VAL_D2 = AG / "AG11_A6_reprodutibilidade/IMPORTACAO_OFICIAL_06DEZ/VALIDACAO_EM_MEMORIA_OFICIAIS_POS_A6.json"
VAL_104 = AG / "P07_falas_tipo104/integracao_oficial_06dez/RESULTADO_E2B_OFICIAL.json"
ROT_A6 = "A6 06/12 — importação oficial"
ROT_104 = "P07/E2b 06/12"


def main():
    saida = Path(sys.argv[1])
    if saida.exists():
        raise SystemExit(f"{saida} já existe: não sobrescrevo")
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "v1.tsv"
        r = subprocess.run([sys.executable, str(V1), str(tmp)], capture_output=True, text=True)
        if r.returncode:
            raise SystemExit(r.stderr)
        v1 = tmp.read_text(encoding="utf-8").split("\n")
    i2 = next(i for i, l in enumerate(v1) if l.startswith("# PARTE 2"))
    ses = {}
    for l in v1[2:i2]:
        c = l.split("\t")
        if len(c) >= 11:
            ses[(int(c[0]), c[1])] = (int(c[9]), c[10])
    parte2 = v1[i2:]

    v104 = json.loads(VAL_104.read_text(encoding="utf-8"))
    d1_dif_ref = set(v104["obj_d1"]["diferentes_da_ref"])          # D1: OBJ montado ≠ entrega (correção M7 posterior)
    d2_dif_ref = set(v104["obj_d2"]["diferentes_da_ref"])          # D2: OBJ montado ≠ F14 (só _AKYO_0000A, os 18 blocos 104)

    linhas, ind = [], {1: defaultdict(int), 2: defaultdict(int)}
    for disco in (1, 2):
        for arq in sorted((ROOT / f"traducao/disco{disco}/cenas").glob("*.txt")):
            cena = arq.stem
            txt = [e for e in tradfile.parse(arq)[1] if e.jp.strip()]
            n = len(txt)
            pt = sum(1 for e in txt if e.pt.strip())
            ok = sum(1 for e in txt if e.st == "ok")
            rev1 = sum(1 for e in txt if e.st == "rev1")
            duv = sum(1 for e in txt if e.st == "duvida")
            a6 = sum(1 for e in txt if ROT_A6 in e.nt)
            t104 = sum(1 for e in txt if e.type == 104)
            t104_pt = sum(1 for e in txt if e.type == 104 and e.pt.strip())
            sem_pt = n - pt
            dep = cena.lstrip("_") == "AASTARTPOINT"
            for k, v in (("unidades", n), ("com_pt", pt), ("ok", ok), ("rev1", rev1), ("duvida", duv), ("a6", a6),
                         ("t104", t104), ("t104_pt", t104_pt), ("sem_pt", sem_pt), ("sem_pt_depuracao", sem_pt if dep else 0)):
                ind[disco][k] += v
            ns, lista = ses.get((disco, cena), (0, ""))
            if disco == 1:
                tec = ("OBJ montado em memória = entrega" if cena not in d1_dif_ref else
                       "OBJ montado ≠ entrega (correção M7 de 17/11, posterior à entrega; ver E2/AG14)")
            else:
                tec = ("OBJ montado em memória = F14 e 22NOV_ap" if cena not in d2_dif_ref else
                       "OBJ em memória: só os 18 blocos 104 mudam (validado; ainda não em ISO)")
            linhas.append([
                disco, cena, n, pt, ok, rev1, duv, a6, t104,
                "sim",                                                          # 1 inventariado
                "sim" if n or dep else "sim (0 unidades)",                      # 2 extraído
                "sim" if pt == n else f"{pt}/{n}" + (" (depuração)" if dep else ""),   # 3 traduzido
                "sim" if ok == n and n else f"{ok}/{n} ok",                      # 4 revisado
                "sim" if pt == n else f"{pt}/{n}",                              # 5 integrado (arquivo oficial)
                tec,                                                            # 6 validado tecnicamente
                f"citada em {ns} sessão(ões)" if ns else "não citada",          # 7 visto em teste
                "não registrado",                                               # 8 validado integralmente no jogo
                lista])
    cab = ["disco", "cena", "unidades", "com_pt", "st_ok", "st_rev1", "st_duvida", "importadas_A6", "tipo104",
           "n1_inventariado", "n2_extraido", "n3_traduzido", "n4_revisado_st_ok", "n5_integrado_oficial", "n6_validado_tecnicamente",
           "n7_visto_em_teste", "n8_validado_no_jogo", "sessoes_teste"]
    with open(saida, "w", encoding="utf-8") as f:
        f.write("# PARTE 1 — cenas, 8 níveis (automática; v2 de 06/12 pós-A6 e tipo 104; n7 = cena citada por teste, n8 = só com o Mike)\n")
        f.write("\t".join(cab) + "\n")
        for l in linhas:
            f.write("\t".join(map(str, l)) + "\n")
        f.write("\n".join(parte2).rstrip("\n") + "\n")
        f.write("# PARTE 3 — indicadores textuais por disco (estados do complemento de 06/12; unidades de texto das cenas)\n")
        f.write("disco\testado\tunidades\tobservacao\n")
        for d in (1, 2):
            I = ind[d]
            reg = [
                ("total de unidades extraídas", I["unidades"], "inclui o tipo 104 desde 06/12" if d == 2 else "o tipo 104 não ocorre em cenas jogáveis do D1"),
                ("inexistente (sem PT)", I["sem_pt"], f"{I['sem_pt_depuracao']} na cena de depuração _AASTARTPOINT" if d == 2 else ""),
                ("integrado oficialmente (PT no arquivo de cena)", I["com_pt"], ""),
                ("  dos quais importados pela A6 em 06/12", I["a6"], "autorização de importação, NÃO aprovação editorial" if d == 2 else ""),
                ("  dos quais falas 104 novas", I["t104_pt"], "tradução nova revisada pelo Claude; revisão do Mike pendente" if d == 2 else ""),
                ("revisado (ST ok)", I["ok"], "o D2 não usa ST ok: as revisões das Fases 8–14 (auditorias, F13 editorial: G1 1.628 das 2.567 "
                 "revisadas JP×PT pela IA, G2 665 só verificação objetiva, G3 260 reservadas a revisão humana, G4 14 aguardam o Mike) estão "
                 "nos relatórios de fase e no INVENTARIO_A6_2567.tsv" if d == 2 else ""),
                ("aguardando revisão (ST rev1)", I["rev1"], "inclui as importadas pela A6 e as 104" if d == 2 else ""),
                ("dúvida registrada (ST duvida)", I["duvida"], ""),
                ("preparado aguardando importação", 0, "nada pendente de importação depois da A6 de 06/12" if d == 2 else ""),
                ("validado tecnicamente (OBJ em memória)", I["com_pt"],
                 "OBJ = F14/22NOV_ap, salvo os 18 blocos 104 (validados em memória, não em ISO)" if d == 2 else "OBJ = entrega, salvo 4 cenas (M7)"),
                ("aprovado editorialmente pelo Mike", "não registrado por unidade", "ST ok ≠ aprovação do Mike; registros do Mike nos relatórios de fase"),
                ("aprovado definitivamente", "D1 entregue (entrega/Oreimo_Disco1_PTBR.iso, md5 53eab298)" if d == 1 else "não", "D1: pendências só registradas (AG14, A1, Records)" if d == 1 else ""),
            ]
            for e, v, o in reg:
                f.write(f"{d}\t{e}\t{v}\t{o}\n")
    for d in (1, 2):
        print(f"D{d}:", dict(ind[d]))


if __name__ == "__main__":
    main()
