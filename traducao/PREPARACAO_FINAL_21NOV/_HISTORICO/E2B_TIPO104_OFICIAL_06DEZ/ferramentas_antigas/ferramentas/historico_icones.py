#!/usr/bin/env python3
"""Arquivo histórico das artes PT-BR (pedido do Mike, 25/10): todas as versões que ainda EXISTEM de cada gráfico traduzido.

Fonte = os RES.DAT de builds anteriores que sobraram em build/saida* e a ISO de entrega atual. Cada gráfico que difere do
original (RES.DAT da ISO EN) é guardado no formato do jogo (.gim, bytes exatos) + .png para ver, por recurso e por data
(uma vez por versão — o md5 do GIM decide; acumulativo: o que já foi guardado não sai). Nada é reconstruído: versão que não sobrou em nenhum build não aparece aqui
(o LEIA-ME.md registra as que se perderam). Só lê as fontes.

    build/venv/bin/python ferramentas/historico_icones.py   # -> traducao/disco1/sistema/historico_icones_ptbr/
"""
import datetime
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import imagens as img_mod  # noqa: E402
import isofs  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "traducao" / "disco1" / "sistema" / "historico_icones_ptbr"
ISO = ROOT / "entrega" / "Oreimo_Disco1_PTBR.iso"


def grupo(nome):
    n = nome.lower()
    if n.startswith(("orn", "cut_orn", "os_icon")):
        return "icones_ore"
    if n.startswith("cut_pcut"):
        return "cutins_conversa"
    if n.startswith("s2_t"):
        return "carimbos"
    if n.startswith("tk"):
        return "baloes_replica"
    if n.startswith("bd_"):
        return "minigame"
    if n.startswith(("sg_", "et_", "fl_", "al_", "om_", "op_")):
        return "interface"
    return "outros"


def gims(res):
    """{chave "pasta/NOME" (cópias por cena: "script/NOME"): bytes} — 1ª ocorrência de cada chave."""
    out = {}
    for cam, gim in img_mod.percorrer(res):
        partes = cam.split("/")
        chave = f"{partes[0]}/{partes[-1]}"
        out.setdefault(chave, gim)
    return out


def _ja_guardadas(alvo):
    """md5 das versões já guardadas na pasta do recurso (o arquivo, não o nome, decide)"""
    return {hashlib.md5(f.read_bytes()).hexdigest() for f in alvo.glob("*.gim")} if alvo.exists() else set()


def main():
    """Acumulativo: as versões já guardadas ficam (os builds antigos podem ter sido sobrescritos); só entra versão nova.
    O índice é refeito a partir de TODOS os arquivos guardados, marcando a versão que está na ISO atual."""
    original = gims((ROOT / "build" / "extraido" / "disco1_en" / "RES.DAT").read_bytes())
    fontes = []
    for d in sorted((ROOT / "build").glob("saida*")):
        r = d / "RES.DAT"
        if r.exists():
            fontes.append((datetime.datetime.fromtimestamp(r.stat().st_mtime), d.name, r.read_bytes()))
    fontes.append((datetime.datetime.fromtimestamp(ISO.stat().st_mtime), "ISO_entrega",
                   isofs.read_file(str(ISO), "/PSP_GAME/INSDIR/RES.DAT")))
    fontes.sort(key=lambda f: f[0])
    atuais = gims(fontes[-1][2]) if fontes[-1][1] == "ISO_entrega" else {}
    md5_atual = {k: hashlib.md5(v).hexdigest() for k, v in atuais.items()}
    novas = 0
    for data, nome_build, res in fontes:
        conteudo = gims(res)
        for chave, gim in conteudo.items():
            if chave not in original or original[chave] == gim:
                continue
            h = hashlib.md5(gim).hexdigest()
            pasta, nome = chave.split("/", 1)
            if pasta == "script" and any(hashlib.md5(v).hexdigest() == h for k, v in conteudo.items()
                                         if k != chave and k.split("/", 1)[1] == nome):
                continue                                      # cópia por cena idêntica à da pasta principal
            alvo = DEST / grupo(nome) / f"{pasta}@{nome}"
            if h in _ja_guardadas(alvo):
                continue
            alvo.mkdir(parents=True, exist_ok=True)
            base = f"{data:%Y-%m-%d_%H%M}_{nome_build}_{h[:8]}"
            (alvo / f"{base}.gim").write_bytes(gim)
            try:
                (alvo / f"{base}.png").write_bytes(img_mod.png(gim)[0])
            except Exception as e:                       # noqa: BLE001
                print("sem PNG:", chave, e)
            novas += 1
    linhas = []
    for f in sorted(DEST.glob("*/*@*/*.gim")):
        chave = f.parent.name.replace("@", "/", 1)
        data, hora, build = f.stem.split("_", 3)[:3]
        h = hashlib.md5(f.read_bytes()).hexdigest()
        linhas.append((f.parent.parent.name, chave, f"{data} {hora[:2]}:{hora[2:]}", build, h,
                       "SIM" if md5_atual.get(chave) == h else "não", str(f.with_suffix("").relative_to(DEST))))
    with open(DEST / "indice.tsv", "w", encoding="utf-8") as fh:
        fh.write("grupo\trecurso\tdata do build\tbuild\tmd5 do GIM\tna ISO atual\tarquivo (sem extensão)\n")
        for l in sorted(linhas):
            fh.write("\t".join(l) + "\n")
    print(novas, "versões novas;", len(linhas), "versões no arquivo,", len({l[1] for l in linhas}), "recursos ->", DEST)


if __name__ == "__main__":
    main()
