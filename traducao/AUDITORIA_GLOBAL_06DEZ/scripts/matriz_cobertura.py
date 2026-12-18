#!/usr/bin/env python3
"""Matriz de cobertura D1/D2 (auditoria global, etapa D, 06/12/2026). Só leitura.

Parte 1 (automática), uma linha por cena de cada disco:
  disco, cena, rota (prefixo), unidades de texto, com PT, ST ok/rev1/duvida/vazio, sessões de teste em que o nome da cena aparece
  (logs, relatórios e nomes de capturas em testes/visuais; D2 = nomes com "_" inicial, D1 = sem) e o nº dessas sessões.
  "visto_em_teste" significa só que a cena foi CITADA por um teste automático (oráculo, checkpoint, captura). Não prova revisão
  visual de todas as caixas, e a ausência não prova que a cena nunca foi vista pelo Mike.
Parte 2 (manual, abaixo): telas e funções de interface, com a evidência desta etapa.

Uso: matriz_cobertura.py SAIDA.tsv
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

ROTAS = {"AKYO": "comum/prólogo (Kyousuke)", "BKIR": "Kirino", "CKUR": "Kuroneko", "DSAO": "Saori", "EMAN": "Manami",
         "FAYA": "Ayase", "GSEN": "Sena", "GIFG": "Conversa a Dois / extra", "IYAM": "Yamato/extra", "JDAI": "Daisuke/extra",
         "KIFK": "Kanako/extra", "LTAM": "Tamura/extra", "HKYM": "extra", "IYAN": "extra", "JROC": "extra", "LAKA": "extra",
         "MGIM": "extra", "AASTARTPOINT": "depuração (inacessível)"}

TELAS = [
    # (disco, tela/função, como chegar, evidência desta etapa, estado)
    ("2", "Título / menu inicial", "boot", "s12–s19 (sw1x e OpenGL 2×)", "visto"),
    ("2", "Carregar (lista de slots, Carregar?)", "Continuar", "s16 (OpenGL 2×), s19 (JP)", "visto"),
    ("2", "Sistema › Salvar (Salvar?, Dados salvos.)", "START no jogo", "s18 (software 1×), slot 05", "visto"),
    ("2", "Diálogo + caixa de texto", "jogo", "s12–s18", "visto"),
    ("2", "Janela de Record (ESCOLHA/USAR?/USOU!!)", "janelas 175, 215, 946, 172", "s12, s13, s16, s18", "visto"),
    ("2", "Histórico (△)", "△ no jogo", "s18 (ramo B do P07)", "visto"),
    ("2", "Lista O.R.E. (L) e Dicas", "L › ○", "s12 (PT), s19 (JP)", "visto"),
    ("2", "Cut-in de Record obtido", "obter Record", "s12/s13 (ORN149)", "visto"),
    ("2", "Indicadores modo pular/auto (sg_auto_skip)", "R / modo auto", "P11 por medida; PPSSPP não", "NÃO VISTO nesta etapa"),
    ("2", "Avisos Autossalvar/Pular/Auto (sg_systex)", "sistema", "medida (P11 §6); PPSSPP não", "NÃO VISTO nesta etapa"),
    ("2", "Mensagens de leitura de saves de jogos anteriores", "Novo jogo › janela 215 SIM", "s18", "visto"),
    ("2", "Opções", "título › Opções", "—", "NÃO VISTO nesta etapa"),
    ("2", "Extras (álbum, Records, fluxograma)", "título › Extras", "—", "NÃO VISTO nesta etapa"),
    ("2", "Conexão de dados", "título", "—", "NÃO VISTO nesta etapa"),
    ("2", "Instalar", "título", "—", "NÃO VISTO nesta etapa"),
    ("2", "Finais / créditos", "fim de rota", "—", "NÃO VISTO (exige percorrer rotas)"),
    ("1", "Disco 1 (entregue)", "—", "sem sessão nesta etapa; auditoria por arquivo (os_icon, sg_auto_skip, Dicas)", "registro"),
]


def main():
    saida = Path(sys.argv[1])
    # sessões e textos onde procurar
    textos = defaultdict(set)     # nome de cena -> sessões
    vis = ROOT / "testes/visuais"
    padrao = re.compile(r"[A-Z]{4}_\d{4}[A-Z]|AASTARTPOINT")

    def eh_d2(t, i):
        """D2 = nome com "_" inicial que não está colado a letra/número (ex.: "_GSEN_0011A"); "conv19_CKUR_0175T" é D1."""
        return i >= 1 and t[i - 1] == "_" and (i == 1 or not t[i - 2].isalnum())
    arquivos = [(f, f.relative_to(vis)) for f in vis.rglob("*")]
    arquivos += [(f, Path("checkpoint:" + f.parent.name) / f.name) for f in (ROOT / "build/checkpoints").glob("*/META.md")]
    for f, rel in arquivos:
        if not f.is_file():
            continue
        sessao = "/".join(rel.parts[:2]) if rel.parts[0] in ("etapaD_06dez", "disco2") and len(rel.parts) > 2 else rel.parts[0]
        sessao_d2 = bool(re.search(r"(^|/)(disco2|d2_)|_d2_|_d2JP|D2_", sessao))   # sessão do Disco 2 pelo nome da pasta
        nomes = [f.name]
        if f.suffix in (".txt", ".log", ".md", ".json", ".tsv", ".csv") and f.stat().st_size < 5_000_000:
            try:
                nomes.append(f.read_text(encoding="utf-8", errors="ignore"))
            except OSError:
                pass
        for t in nomes:
            for m in padrao.finditer(t):
                d2 = True if sessao_d2 else eh_d2(t, m.start())
                textos[(d2, m.group(0))].add(sessao)
    linhas = []
    for disco in (1, 2):
        for arq in sorted((ROOT / f"traducao/disco{disco}/cenas").glob("*.txt")):
            cena = arq.stem
            _, ents = tradfile.parse(arq)
            txt = [e for e in ents if e.jp.strip()]
            st = defaultdict(int)
            for e in txt:
                st[e.st or "vazio"] += 1
            base = cena.lstrip("_")
            pref = re.match(r"[A-Z]+", base).group(0)[:4] if base != "AASTARTPOINT" else "AASTARTPOINT"
            ses = sorted(textos.get((disco == 2, base), set()))
            linhas.append([disco, cena, ROTAS.get(pref, pref), len(txt), sum(1 for e in txt if e.pt.strip()), st["ok"], st["rev1"],
                           st["duvida"], st["vazio"], len(ses), "; ".join(ses[:6]) + (" …" if len(ses) > 6 else "")])
    with open(saida, "w", encoding="utf-8") as f:
        f.write("# PARTE 1 — cenas (automática; ver cabeçalho do script para o significado de visto_em_teste)\n")
        f.write("disco\tcena\trota\tunidades\tcom_pt\tst_ok\tst_rev1\tst_duvida\tst_vazio\tn_sessoes_teste\tsessoes_teste\n")
        for l in linhas:
            f.write("\t".join(map(str, l)) + "\n")
        f.write("# PARTE 2 — telas e funções (manual, etapa D)\n")
        f.write("disco\ttela_funcao\tcomo_chegar\tevidencia\testado\n")
        for t in TELAS:
            f.write("\t".join(t) + "\n")
    for d in (1, 2):
        L = [l for l in linhas if l[0] == d]
        print(f"D{d}: {len(L)} cenas | unidades {sum(l[3] for l in L)} | com PT {sum(l[4] for l in L)} | ok {sum(l[5] for l in L)} | "
              f"rev1 {sum(l[6] for l in L)} | dúvida {sum(l[7] for l in L)} | cenas citadas em testes {sum(1 for l in L if l[9])}")


if __name__ == "__main__":
    main()
