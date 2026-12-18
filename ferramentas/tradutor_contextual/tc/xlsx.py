"""XLSX mínimo com a biblioteca padrão (zipfile + XML), só para revisão visual.

Todas as células são gravadas como texto (inlineStr): identificadores como "0012" ou "1e3" não viram número.
A leitura aceita planilhas simples (uma aba, strings compartilhadas ou inline). O formato oficial continua
sendo o TSV; o XLSX é uma cópia de conferência.
"""
from __future__ import annotations

import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

from .planilha import gravar_atomico

_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
_INVALIDO = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f￾￿]")


def _col(n: int) -> str:
    s = ""
    n += 1
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def _cel(ref: str, texto: str, estilo: int) -> str:
    if _INVALIDO.search(texto):
        raise ValueError(f"célula {ref}: caractere de controle não representável em XLSX")
    esp = ' xml:space="preserve"' if texto != texto.strip() else ""
    return f'<c r="{ref}" t="inlineStr" s="{estilo}"><is><t{esp}>{escape(texto)}</t></is></c>'


def gravar(caminho, cabecalho: list[str], linhas: list[list[str]], larguras: dict[str, int] | None = None,
           destaque: dict[int, int] | None = None) -> Path:
    """destaque: {índice da linha de dados: 2 (amarelo = traduzida automaticamente) | 3 (vermelho = pendente)}"""
    larguras = larguras or {}
    destaque = destaque or {}
    cols = "".join(f'<col min="{i + 1}" max="{i + 1}" width="{larguras.get(c, 14)}" customWidth="1"/>'
                   for i, c in enumerate(cabecalho))
    rows = ['<row r="1">' + "".join(_cel(f"{_col(i)}1", c, 1) for i, c in enumerate(cabecalho)) + "</row>"]
    for n, lin in enumerate(linhas):
        r = n + 2
        est = destaque.get(n, 0)
        rows.append(f'<row r="{r}">' + "".join(_cel(f"{_col(i)}{r}", v, est) for i, v in enumerate(lin)) + "</row>")
    ultima = f"{_col(len(cabecalho) - 1)}{len(linhas) + 1}"
    sheet = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
             f'<worksheet xmlns="{_NS}"><sheetViews><sheetView workbookViewId="0">'
             f'<pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>'
             f'<cols>{cols}</cols><sheetData>{"".join(rows)}</sheetData>'
             f'<autoFilter ref="A1:{ultima}"/></worksheet>')
    styles = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="{_NS}">'
              '<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font>'
              '<font><b/><sz val="11"/><name val="Calibri"/></font></fonts>'
              '<fills count="5"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
              '<fill><patternFill patternType="solid"><fgColor rgb="FFDDDDDD"/></patternFill></fill>'
              '<fill><patternFill patternType="solid"><fgColor rgb="FFFFF2CC"/></patternFill></fill>'
              '<fill><patternFill patternType="solid"><fgColor rgb="FFF4CCCC"/></patternFill></fill></fills>'
              '<borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs>'
              '<cellXfs count="4">'
              '<xf fontId="0" fillId="0" applyAlignment="1"><alignment wrapText="1" vertical="top"/></xf>'
              '<xf fontId="1" fillId="2" applyFont="1" applyFill="1"/>'
              '<xf fontId="0" fillId="3" applyFill="1" applyAlignment="1"><alignment wrapText="1" vertical="top"/></xf>'
              '<xf fontId="0" fillId="4" applyFill="1" applyAlignment="1"><alignment wrapText="1" vertical="top"/></xf>'
              '</cellXfs></styleSheet>')
    arquivos = {
        "[Content_Types].xml": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
        '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
        '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
        '</Types>',
        "_rels/.rels": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
        '</Relationships>',
        "xl/workbook.xml": f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="{_NS}" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        '<sheets><sheet name="traducao" sheetId="1" r:id="rId1"/></sheets>'
        '<definedNames><definedName name="_xlnm._FilterDatabase" localSheetId="0" hidden="1">'
        f'traducao!$A$1:${_col(len(cabecalho) - 1)}${len(linhas) + 1}</definedName></definedNames></workbook>',
        "xl/_rels/workbook.xml.rels": '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
        '</Relationships>',
        "xl/worksheets/sheet1.xml": sheet,
        "xl/styles.xml": styles,
    }
    import io
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for nome, conteudo in arquivos.items():
            z.writestr(nome, conteudo)
    return gravar_atomico(caminho, buf.getvalue())


def _texto(el) -> str:
    return "".join(t.text or "" for t in el.iter(f"{{{_NS}}}t"))


def ler(caminho) -> tuple[list[str], list[list[str]]]:
    with zipfile.ZipFile(caminho) as z:
        compart = []
        if "xl/sharedStrings.xml" in z.namelist():
            raiz = ET.fromstring(z.read("xl/sharedStrings.xml"))
            compart = [_texto(si) for si in raiz.findall(f"{{{_NS}}}si")]
        nomes = sorted(n for n in z.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", n))
        if not nomes:
            raise ValueError(f"{caminho}: nenhuma aba encontrada")
        raiz = ET.fromstring(z.read(nomes[0]))
    tabela: list[list[str]] = []
    for row in raiz.iter(f"{{{_NS}}}row"):
        vals: dict[int, str] = {}
        for c in row.findall(f"{{{_NS}}}c"):
            ref = c.get("r", "")
            letras = re.match(r"[A-Z]+", ref).group(0)
            idx = 0
            for ch in letras:
                idx = idx * 26 + ord(ch) - 64
            t = c.get("t")
            if t == "inlineStr":
                v = _texto(c)
            elif t == "s":
                v = compart[int(c.findtext(f"{{{_NS}}}v"))]
            else:
                v = c.findtext(f"{{{_NS}}}v") or ""
            vals[idx - 1] = v
        tabela.append([vals.get(i, "") for i in range(max(vals) + 1)] if vals else [])
    if not tabela:
        raise ValueError(f"{caminho}: aba vazia")
    cab = tabela[0]
    while cab and cab[-1] == "":
        cab.pop()
    linhas = [(lin + [""] * len(cab))[:len(cab)] for lin in tabela[1:] if any(lin)]
    return cab, linhas
