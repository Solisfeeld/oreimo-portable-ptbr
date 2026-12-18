#!/usr/bin/env python3
"""Extrai texto dos scripts OBJ/GZIP dentro de RES.DAT (Oreimo PSP).

Somente leitura: nao modifica o RES.DAT original. Python 3 / biblioteca padrao.
Uso: python3 extrair_oreimo_gpda.py /caminho/para/res.dat -o Disco1_JP.csv

Foco: dialogos (opcode 100), escolhas (105), avisos (302) e titulos (700).
Outras strings de dados/interface requerem auditoria separada.
"""
import argparse
import csv
import gzip
import mmap
import os
import struct
from collections import Counter

FIELDS = ["cena", "arquivo_obj", "registro", "offset_obj_hex", "opcode", "tipo", "indice_campo", "id_opcao", "texto_origem", "traducao_ptbr"]


def u32(buf, offset):
    return struct.unpack_from('<I', buf, offset)[0]


def gpda_entries(mm, base):
    if mm[base:base+4] != b'GPDA':
        raise ValueError(f'GPDA invalido em 0x{base:X}')
    size, unused, count = struct.unpack_from('<III', mm, base+4)
    if count > 100000 or base+size > len(mm) or base+16+16*count > len(mm):
        raise ValueError(f'Cabecalho GPDA invalido em 0x{base:X}')
    result = []
    for i in range(count):
        offset, _, size_field, nameoff = struct.unpack_from('<IIII', mm, base+16+i*16)
        length = u32(mm, base+nameoff)
        if length > 1000 or base+nameoff+4+length > len(mm):
            raise ValueError(f'Nome GPDA invalido em 0x{base:X}, item {i}')
        name = mm[base+nameoff+4:base+nameoff+4+length].decode('cp932', 'replace')
        result.append((name, base+offset, size_field))
    return result


def obj_records(blob):
    expected = u32(blob, 0)
    pos = 0x30  # cabecalho binario, com data de compilacao
    for rec_id in range(expected):
        if pos+16 > len(blob):
            raise ValueError(f'OBJ incompleto no registro {rec_id}')
        block_size = u32(blob, pos)
        if block_size < 16 or block_size % 16 or pos + block_size > len(blob):
            raise ValueError(f'Tamanho de registro incorreto em 0x{pos:X}: {block_size}')
        opcode = struct.unpack_from('<H', blob, pos+4)[0]
        yield rec_id, pos, block_size, opcode
        pos += block_size
    if pos != len(blob):
        raise ValueError(f'OBJ possui {len(blob)-pos} bytes nao interpretados')


def get_text(blob, start, length, block_end):
    if length > 100000 or start+length*2 > block_end:
        raise ValueError(f'Comprimento de texto invalido em 0x{start:X}: {length}')
    return blob[start:start+2*length].decode('utf-16le', 'strict')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('res_dat', help='RES.DAT extraido de uma ISO do jogo')
    parser.add_argument('-o', '--output', default='oreimo_textos.csv', help='CSV em UTF-8 com BOM')
    args = parser.parse_args()
    count_by_type = Counter()
    with open(args.res_dat, 'rb') as f, open(args.output, 'w', newline='', encoding='utf-8-sig') as dest:
        writer = csv.DictWriter(dest, fieldnames=FIELDS)
        writer.writeheader()
        mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
        try:
            sections = gpda_entries(mm, 0)
            scripts = next(e for e in sections if e[0].lower() == 'script')
            scenes = gpda_entries(mm, scripts[1])
            for scene_name, scene_base, _ in scenes:
                groups = gpda_entries(mm, scene_base)
                group0 = next(e for e in groups if e[0] == '000')
                assets = gpda_entries(mm, group0[1])
                obj = next(e for e in assets if e[0].lower().endswith('.obj.gz'))
                filename, offset, size = obj
                blob = gzip.decompress(mm[offset:offset+size])
                for rec_id, pos, rec_size, opcode in obj_records(blob):
                    stop = pos+rec_size
                    items = []
                    if opcode == 100:  # Falas e textos da cena
                        items = [('dialogo', 0, '', get_text(blob, pos+15, u32(blob, pos+11), stop))]
                    elif opcode == 105:  # Alternativas de menus/escolhas
                        n = u32(blob, pos+6)
                        cur = pos+10
                        for i in range(n):
                            if cur+8 > stop:
                                raise ValueError(f'Alternativa incompleta em {scene_name}, 0x{pos:X}')
                            item_id, nchars = struct.unpack_from('<II', blob, cur)
                            cur += 8
                            txt = get_text(blob, cur, nchars, stop)
                            items.append(('opcao', i, item_id, txt))
                            cur += 2*nchars+4  # terminador e alinhamento do formato
                    elif opcode == 302:  # Mensagens de sistema
                        items = [('aviso', 0, '', get_text(blob, pos+10, u32(blob, pos+6), stop))]
                    elif opcode == 700:  # Titulo da cena
                        items = [('titulo', 0, '', get_text(blob, pos+10, u32(blob, pos+6), stop))]
                    for kind, field_idx, option_id, txt in items:
                        writer.writerow({
                            'cena': scene_name, 'arquivo_obj': filename,
                            'registro': rec_id, 'offset_obj_hex': f'0x{pos:X}',
                            'opcode': opcode, 'tipo': kind, 'indice_campo': field_idx,
                            'id_opcao': option_id, 'texto_origem': txt, 'traducao_ptbr': ''
                        })
                        count_by_type[kind] += 1
            print(f'Cenas: {len(scenes)}')
            print(f'Linhas exportadas: {sum(count_by_type.values())}')
            for k, v in count_by_type.items():
                print(f'  {k}: {v}')
            print(f'CSV salvo: {os.path.abspath(args.output)}')
        finally:
            mm.close()


if __name__ == '__main__':
    main()
