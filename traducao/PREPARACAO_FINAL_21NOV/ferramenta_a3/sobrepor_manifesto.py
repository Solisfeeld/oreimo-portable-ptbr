#!/usr/bin/env python3
"""A3 — FERRAMENTA DE SOBREPOSIÇÃO de imagens, interface e fonte a partir do MANIFESTO (21/11).

Desenvolvida e testada ISOLADA: o modo padrão é SIMULAÇÃO (nada é gravado além do relatório); nenhuma ISO oficial é tocada.
Não aplicar definitivamente enquanto as imagens pendentes não forem resolvidas (decisão do Mike, 21/11).

Destinos suportados (um por forma de "recurso" no manifesto):
  * RES.DAT  (/PSP_GAME/INSDIR/RES.DAT): "X.gim", "pasta/X.gim" (chave qualificada), "X.gim.gz", "a / b", "a + b"
             → PNG codificado no formato GIM da textura JP (imagens_pt._formatos/encode_to_gim) em TODAS as entradas da chave
               (global + cópias por cena; .gz recomprimido); depois o seekmap do first.dat é regenerado (seekmap.update_for);
  * first.dat (/PSP_GAME/USRDIR/first.dat): "first.dat:logo/tt_cesa.gim" (first_raiz.trocar_first);
  * first.dat, PNG inteiro (22/11): "first.dat:save/ICON0.PNG", "first.dat:save/ICON1.PNG", "first.dat:save/PIC1.PNG" → troca a
    entrada pelo PNG candidato SEM recodificar (caminho exato, 1 só ocorrência; dimensões = JP; destino = o PNG JP mais próximo;
    destino-irmão na raiz da ISO com o mesmo JP byte a byte tem de receber a mesma candidata; releitura e recuperação conferidas);
  * raiz da ISO: "ISO:PSP_GAME/<arq>.PNG" (arquivo inteiro; confere tamanho em pixels e DESTINO contra os originais JP);
  * fonte: "FONTE.PGF (...)" → /PSP_GAME/INSDIR/FONTE.PGF (arquivo inteiro; mesmo tamanho em bytes);
  * interface: --hud aplica os 2 registros int32 do quebra-blocos em USRDIR/envpsp.dat (PATCHES_BINARIOS.tsv, 17/11).

Conferências (qualquer divergência → ABORTA; na simulação, lista tudo e sai com código 2):
  manifesto com o sha256 esperado; disco pedido = PARAM.SFO DISC_ID e UMD_DATA.BIN da ISO-base; arquivo candidato existe e
  md5+sha256 = manifesto; estado de aprovação (pendente não entra, salvo --incluir-pendentes, só para teste); chave duplicada
  entre linhas; textura original existe no RES.DAT/first.dat JP; dimensões = JP; codificação sem quantização; ciclo
  PNG→GIM→PNG com 0 px visíveis diferentes; toda chave encontra ≥ 1 entrada na ISO-base; nenhuma outra entrada muda (lista de
  caminhos e bytes de todas as folhas GPDA conferidos); destino da raiz coerente com o original JP; recuperação reconstrói a
  base byte a byte (teste em memória).

Modos:
  simular (padrão)  → relatório TSV/JSON em --relatorio (padrão: ferramenta_a3/execucoes/<data>_D<n>_simulacao/); sem ISO.
  --aplicar --saida build/iso_teste/<novo>.iso → grava uma ISO NOVA de teste (nunca em entrega/, nunca sobre arquivo existente,
                      nunca sobre a ISO-base nem sobre os originais) + pasta <saida>_recuperacao/ com as entradas substituídas.
  --restaurar DIR --iso X --saida Y → reconstrói a versão anterior a partir da pasta de recuperação (confere os hashes).

  build/venv/bin/python traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/sobrepor_manifesto.py --disco 2 --iso-base <ISO>
"""
import argparse, csv, datetime, gzip, hashlib, io, json, re, shutil, struct, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs  # noqa: E402
import first_raiz  # noqa: E402
from imagens_pt import _chave, gpda, peek_format  # noqa: E402
from oreimo_core import iso_grow, seekmap  # noqa: E402
from oreimo_core.scene_images import encode_to_gim  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402

AQUI = Path(__file__).resolve().parent
# manifestos conhecidos (somente leitura) — o padrão é o mais recente; 22/11 = 21/11 + correção de destinos (ICON0 → INSDIR; PIC1 nos 2 lugares)
MANIFESTOS = {"21NOV": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_21NOV.tsv",
                        "2173fd53e643204124c09a4a22d4a8b967bcf60dc8c49cd39bc55b95caadb57d"),
              "22NOV": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV.tsv",
                        "40889531d6b8e9d5e9e91e981a1b20f1fbb9add9a6d8fd51d55cacc6c5a5b9e0"),
              "22NOV_b": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_b.tsv",      # + D1 CG201A aprovada
                          "3666e1b7ba8bbd5fb5b3879e5fa43b1ac8261df9e1535b5ddcf9af1dac9b210f"),
              "22NOV_c": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_c.tsv",      # + ícones finais e selos V4
                          "808b874cdfa2e1bc1e1aefa00b69e29ddf02515b7ad96fa8ab99845c5084e6d6"),
              "22NOV_d": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_d.tsv",      # + PIC1 aprovado (3 destinos)
                          "88fc71462bd9d3a6c086295e42b524d9133c068ec7d0318d91cb61e95b55f186"),
              "22NOV_e": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_e.tsv",      # = d + texto corrigido da linha 520 (et_bg D2)
                          "6acc336f473c4daa8cc68d3ba0c6801d3cb0f41f321ca2609b6726d94fb6f654"),
              "22NOV_f": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_f.tsv",      # = e + 8 linhas dos ícones 144×80 com o círculo 'Disc' original (aprovado 22/11)
                          "1d8c4218105756e6020e08392b71d8149d9279b751420c87c9ced2d083d6070a"),
              "22NOV_g": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_g.tsv",      # = f + estado administrativo do et_bg D1 corrigido (APROVADO; 29/11)
                          "ffd6aaacce39482583ebe67ed3c4388d219ea237af16692e0a47b418e90375ae"),
              "22NOV_h": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_h.tsv",      # = g + D2 image_main/ORN199 ('CUIDADO!' reusado do D1 ORN99; 29/11)
                          "42e4c48afb7c27816c0f2ecb6ca5e4b96c49d15031cac71095e9003da47a435d"),   # ATENÇÃO: linha ORN199 = reuso REJEITADO (29/11); não usar
              "22NOV_i": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_i.tsv",      # = h com ORN199 D2 → candidata v2 (base JP D2), PENDENTE
                          "74df6f08697d711291c563cd5d3252aac276ccbdb8067b4f25a26bffdad51f05"),
              "22NOV_j": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_j.tsv",      # = i + ORN199 D2 V13 APROVADA + D1 ORN99 (mesma V13)
                          "ddf103237823e34f939f6abaf63eabf9bb4b174e0fff33db39657b05a1b3a507"),
              "22NOV_k": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_k.tsv",      # = j + et_bg D1, et_bg D2 e et_bg2 D2 APROVADOS (acabamento do EN, 30/11)
                          "177259857186ef405e02b7676120c91373a4e64d4e473ce18cefd7e8ae7627b1"),
              "22NOV_l": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_l.tsv",      # = k + 'Pegou!' lote final (117; 108 aprovados) + CUT_ORN100/101 pendentes
                          "827b374a487ea9267be1cce100a5ab0c8f8a1faf6955cdc4a54575b1070d3dca"),
              "22NOV_m": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_m.tsv",      # = l + SIM/NÃO encerrados (ORN100/101 grande e pequeno + CUT_ORN100/101)
                          "52f3a9075204260d807b52312c5e986a3999510ac8ed9aaf30df0960db04b1d9"),
              "22NOV_n": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_n.tsv",      # = m + PIC1 "Disco" V2 aprovado (6 destinos)
                          "81c542f4a46c921579509c311f194c48f59915cfc9010c3583d6361dec4a41a9"),
              "22NOV_o": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_o.tsv",      # = n + selos sg_title_disc V5b aprovados (D1, D2)
                          "60a34a7128fd770c45e0162a83287f5716e4620a03745cfd266637b639168ff6"),
              "22NOV_p": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_p.tsv",      # = o + base do olho do 'e' simétrica em todos os cut-ins + ORN123 aprovado
                          "01002ab61a2828d345832c4d651007f66c443c424eda11c05bcc6ae95aaebd9c"),
              "22NOV_q": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_q.tsv",      # = p + Record ORN124 aprovado
                          "203c9a2867813d5bdc574f06c8a072c649f222ee40c50e8c2fe06e3a9a39bbe6"),
              "22NOV_r": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_r.tsv",      # = q com o texto do image_main/ORN124 corrigido (o q o deixava pendente) — usar r, não q
                          "0bce1fc43856b163bd05399dbbfc265ccdc8a17e9381f4c068f4c04b0ae7a836"),
              "22NOV_s": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_s.tsv",      # = r + Record ORN146 aprovado
                          "fcaa44cf9f51e15ba91dbefd69ab6cf97b867e0624174fb7f016bbe1e2d3be16"),
              "22NOV_t": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_t.tsv",      # = s + Record ORN155 aprovado (sombra do JP; arquivos novos)
                          "bc4586c56118f3e175171967326dff6e9fec15fbcea2f4b2fa4e9b55372723ee"),
              "22NOV_u": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_u.tsv",      # = t + CG201C aprovado
                          "eedd7ee5d5054b3caeac26157e9d59af78a644161447165cfb56582bf86a1283"),
              "22NOV_v": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_v.tsv",      # KIFK_0028TD aprovado + contorno dos balões D2 aprovados completo (Mike, 30/11)
                          "a0cbffb07affd9f25dcbaeec532cd20661a27d4e1e4eebf7b634aeccf1379ade"),
              "22NOV_w": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_w.tsv",      # tt_cesa 20/11 aprovado nos dois discos (Mike, 30/11)
                          "6f25a89f13d4ae78644740ac1590c94adf12265d5cceceb3a361373a099cb4e1"),
              "22NOV_x": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_x.tsv",      # fl_info2 D2 sem halo aprovado (Mike, 01/12)
                          "718cba087a4d54d651f6318d79b61fd1a5bd6276476d7fecbe6fd328f2766520"),
              "22NOV_y": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_y.tsv",      # linha nova D2 fl_info sem halo aprovado (Mike, 01/12)
                          "13a0a4dd0c06765ff6f3aecf56cbdb7fae4165b5215ea06585b5d8ac1938b16f"),
              "22NOV_z": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_z.tsv",      # linha nova D2 bd_tbg V3 aprovado (Mike, 01/12)
                          "f049b264b12831dd6ae99dd14e6b402a4a2a89e233af0a6d624ffe856b9201f2"),
              "22NOV_aa": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_aa.tsv",      # 8 letreiros de missão aprovados — D1 V3b, D2 V2 (Mike, 01/12)
                          "2ae654e2ad35d5c825106b71cfe4bfc57f62e67d72ec70aabe9140d5437e8a1b"),
              "22NOV_ab": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ab.tsv",      # glifo Á agudo 2 px aprovado (D1 e D2)
                          "9a2f4e4444bd38816a8bb9063c28617c0423dadb26b2c17ea98f18f2b48b8091"),
              "22NOV_ac": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ac.tsv",      # CKUR_0016TA V2 + anel contínuo em 9 balões D2 aprovados
                          "dcd1618a5f7e25036dfca8435beca82851686fe857ba4df5333df7738d648ad9"),
              "22NOV_ad": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ad.tsv",      # CKUR_0016TB V2 (acabamento branco)
                          "4f20b831b45be79fd737f6ee4f62aa6cb5af351227cee7574fdacdf43015a654"),
              "22NOV_ae": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ae.tsv",      # faixa branca corrigida em 81 balões D2 aprovados
                          "c721447038ba3d76fcea3ad24eb2113a6479cdb5e22b3ddddd781017fd4e898e"),
              "22NOV_af": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_af.tsv",      # CKUR_0016TC V3
                          "83a08cd650551758c43bc2eb9f9c2e4e712db81e04f062e55c7043ae3eb5cb33"),
              "22NOV_ag": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ag.tsv",      # degradê do fundo em 56 balões D2 + CKUR_0020TB V3
                          "5ab1ee7aa5b92d90a5db1add86374fb9c62388063d5093c85752bd21ab90b9b0"),
              "22NOV_ah": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ah.tsv",      # CKUR_0020TC V3
                          "7d8a61d077c2dc68d4dc424476c9212e4bca1bc8a8c72461f749b51cfad9b662"),
              "22NOV_ai": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ai.tsv",      # FAYA_0005TC V2
                          "13b3bc0470ffe238540c661b8f8a16eb2d4a0a9d1c14e0ce5077823ad83bdea0"),
              "22NOV_aj": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_aj.tsv",      # GSEN_0001TC V4
                          "31658ea3d3c6a313a3c5a4aa115b8f43b686bab102a1895c37c052d81d0f02bf"),
              "22NOV_ak": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ak.tsv",      # acabamento final de 88 balões D2 + GSEN_0005TA
                          "739d33c32ae4f8ddb3dcdc2f403a9002b67df92feb929bfd426c7736d4b1df79"),
              "22NOV_al": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_al.tsv",      # KIFK_0028TD final + KIFK_0030TA
                          "b4ac11bc4105a2d61fd3eefb7ac6e6136e6b7c4002c59fd61b61af0f1e0a13c2"),
              "22NOV_am": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_am.tsv",      # 02/12: Records ORN102 (leve −6%) e ORN103 (moderada −25%) — ícone, pequeno e cut-in
                          "46616ba4ca187856df58991676ebf8adfb6f3441bc6c27d06c8dcddb8a75f3a3"),
              "22NOV_an": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_an.tsv",      # 02/12: = am com o texto de aprovação de image_main/CUT ORN102/103 no padrão (am os deixava pendentes)
                          "6767f39faba9bad011cccd50a5554ece5f187c6210dabc8602f6e0d749015019"),
              "22NOV_ao": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv",      # 03/12: Record ORN149 (PODRE) — matriz J, pequeno e cut-in A aprovados definitivamente (Mike, 03/12)
                          "fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d"),
              "22NOV_ap": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv",      # 04/12: Record ORN149 (PODRE) — matriz A27m4, pequeno e cut-in A aprovados definitivamente (Mike, 04/12); substitui a J (só linhas 482/550/551)
                          "293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b")}
PADRAO = "22NOV_ap"
MANIFESTO, MANIFESTO_SHA256 = MANIFESTOS[PADRAO]
DISC_ID = {"1": "NPJH50568", "2": "NPJH50569"}
JP_EXTRAIDO = {d: ROOT / f"build/extraido/disco{d}_jp" for d in "12"}
JP_ISO = {d: ROOT / f"Ore no Imouto (Japan) Disc {d}" / f"Ore no Imouto (Japan) Disc {d}.iso" for d in "12"}
RES, FIRST, ENVPSP, FONTE, SFO, UMD = ("/PSP_GAME/INSDIR/RES.DAT", "/PSP_GAME/USRDIR/first.dat", "/PSP_GAME/USRDIR/envpsp.dat",
                                     "/PSP_GAME/INSDIR/FONTE.PGF", "/PSP_GAME/PARAM.SFO", "/UMD_DATA.BIN")
# HUD do quebra-blocos (PATCHES_BINARIOS.tsv, 17/11): vidas 452,176,16,20 → 452,176,24,20; contador azul 422,… → 423,… (D1 e D2)
HUD_ANTES = struct.pack("<9i", 452, 176, 16, 20, 422, 164, 10, 12, 10)
HUD_DEPOIS = struct.pack("<9i", 452, 176, 24, 20, 423, 164, 10, 12, 10)
# única mudança de dimensão permitida: textura das vidas alargada junto com o registro do HUD (16→24 px de largura visível)
DIMENSAO_EXCECOES = {"bd_zano.gim": ("16x120", "32x120", "RETOMADA_CORRECOES_15NOV/patches/envpsp_hud_vidas_v13.md")}

# Lista dos itens pendentes de 21/11 (IMAGENS_PENDENTES_21NOV.tsv: 19 itens / 40 arquivos) + D2 et_bg (17/11, achado de 21/11).
# bd_thelp01 (D1/D2) está na lista mas NÃO tem linha no manifesto (o PT atual vem do construtor) → não há o que sobrepor.
_REC = [f"{p}ORN{n}.gim" for n in (123, 124, 146, 126, 155) for p in ("image_ornament/", "image_main/", "CUT_")]
PENDENTES_LISTA = {("2", r) for r in _REC + ["image_main/ORN120.gim", "image_main/ORN102.gim", "image_main/ORN103.gim",
                                             "image_main/ORN149.gim", "CG201C.gim", "KIFK_0028TD.gim", "et_bg2.gim.gz",
                                             "fl_info2.gim + fl_info2.gim.gz", "et_bg.gim.gz"]}
PENDENTES_LISTA |= {(d, r) for d in "12" for r in ("bd_mstart.gim", "bd_mclear.gim", "bd_mlost.gim", "bd_mcomp.gim",
                                                   "first.dat:logo/tt_cesa.gim", "ISO:PSP_GAME/PIC1.PNG", "FONTE.PGF (glifo Á)",
                                                   "first.dat:save/PIC1.PNG")}      # save/PIC1: só depois do PIC1 completo aprovado
PENDENTES_LISTA.add(("1", "et_bg.gim.gz"))
# 22/11: PIC1 completo APROVADO pelo Mike → sai da lista (nos manifestos antigos as linhas do PIC1 seguem pendentes pelo texto "CANDIDATA")
PENDENTES_LISTA -= {(d, r) for d in "12" for r in ("ISO:PSP_GAME/PIC1.PNG", "first.dat:save/PIC1.PNG")}
# 29/11: et_bg D1 = aprovação visual de 20/11 formalizada em 22/11 (mesmo hash); estado corrigido no 22NOV_g (autorização do Mike) → sai da lista
# (nos manifestos antigos a linha 522 segue pendente pelo texto "CANDIDATA"). O et_bg do D2 continua na lista.
PENDENTES_LISTA.discard(("1", "et_bg.gim.gz"))
# 30/11: et_bg D2 e et_bg2 D2 APROVADOS definitivamente pelo Mike (série *_acabamentoEN_halo_sombra_aa_30nov, manifesto 22NOV_k) → saem da lista
# (nos manifestos até o 22NOV_j as linhas 519/520 seguem pendentes pelo texto "CANDIDATA").
PENDENTES_LISTA -= {("2", "et_bg.gim.gz"), ("2", "et_bg2.gim.gz")}
# 30/11 (22NOV_l): CUT_ORN100/101 do D2 trazem o 'Sim/Não' antigo, REJEITADO — pendentes até os PNGs do SIM/NÃO do Figma (o 22NOV_k os marcava aprovados)
PENDENTES_LISTA |= {("2", "CUT_ORN100.gim"), ("2", "CUT_ORN101.gim")}
# 30/11 (22NOV_m): SIM/NÃO encerrados — CUT_ORN100/101 aprovados (saem da lista)
PENDENTES_LISTA -= {("2", "CUT_ORN100.gim"), ("2", "CUT_ORN101.gim")}
# 30/11 (22NOV_p): Record ORN123 aprovado nos três formatos (sai da lista)
PENDENTES_LISTA -= {("2", "image_ornament/ORN123.gim"), ("2", "image_main/ORN123.gim"), ("2", "CUT_ORN123.gim")}
# 30/11 (22NOV_am): 02/12: Records ORN102 (leve −6%) e ORN103 (moderada −25%) — ícone, pequeno e cut-in — saem da lista
PENDENTES_LISTA -= {('2', 'image_main/ORN102.gim'), ('2', 'image_main/ORN103.gim')}
# 30/11 (22NOV_ab): glifo Á agudo 2 px aprovado (D1 e D2) — saem da lista
PENDENTES_LISTA -= {('1', 'FONTE.PGF (glifo Á)'), ('2', 'FONTE.PGF (glifo Á)')}
# 01/12 (22NOV_aa): 8 letreiros de missão aprovados — D1 V3b, D2 V2 (Mike, 01/12) — saem da lista
PENDENTES_LISTA -= {('1', 'bd_mstart.gim'), ('1', 'bd_mclear.gim'), ('1', 'bd_mlost.gim'), ('1', 'bd_mcomp.gim'), ('2', 'bd_mstart.gim'), ('2', 'bd_mclear.gim'), ('2', 'bd_mlost.gim'), ('2', 'bd_mcomp.gim')}
# 01/12 (22NOV_x): fl_info2 D2 sem halo aprovado (Mike, 01/12) — saem da lista
PENDENTES_LISTA -= {('2', 'fl_info2.gim + fl_info2.gim.gz')}
# 30/11 (22NOV_w): tt_cesa 20/11 aprovado nos dois discos (Mike, 30/11) — saem da lista
PENDENTES_LISTA -= {('1', 'first.dat:logo/tt_cesa.gim'), ('2', 'first.dat:logo/tt_cesa.gim')}
# 30/11 (22NOV_v): KIFK_0028TD aprovado + contorno dos balões D2 aprovados completo (Mike, 30/11) — saem da lista
PENDENTES_LISTA -= {('2', 'KIFK_0028TD.gim')}
# 30/11 (22NOV_u): = t + CG201C aprovado — saem da lista
PENDENTES_LISTA -= {('2', 'CG201C.gim')}
# 30/11 (22NOV_t): = s + Record ORN155 aprovado (sombra do JP; arquivos novos) — saem da lista
PENDENTES_LISTA -= {('2', 'image_ornament/ORN155.gim'), ('2', 'image_main/ORN155.gim'), ('2', 'CUT_ORN155.gim')}
# 30/11 (22NOV_s): = r + Record ORN146 aprovado — saem da lista
PENDENTES_LISTA -= {('2', 'image_ornament/ORN146.gim'), ('2', 'image_main/ORN146.gim'), ('2', 'CUT_ORN146.gim')}
# 30/11 (22NOV_q): = p + Record ORN124 aprovado — saem da lista
PENDENTES_LISTA -= {('2', 'image_ornament/ORN124.gim'), ('2', 'image_main/ORN124.gim'), ('2', 'CUT_ORN124.gim')}
# 03/12 (22NOV_ao): Record ORN149 (PODRE) aprovado nos três formatos (matriz J, pequeno, cut-in A) — sai da lista (ornament e CUT já não estavam nela)
PENDENTES_LISTA -= {('2', 'image_main/ORN149.gim')}
RECURSOS_DO_DISCO = set()
TEXTO_PENDENTE = re.compile(r"CANDIDATA|aguarda|conferir|pendente|derivado")


def sha(b):
    return hashlib.sha256(b).hexdigest()


class Divergencia(Exception):
    pass


# ---------------------------------------------------------------- identidade do disco
def disc_id(sfo: bytes) -> str:
    assert sfo[:4] == b"\0PSF", "PARAM.SFO inválido"
    kt, dt, n = struct.unpack_from("<III", sfo, 8)
    for i in range(n):
        ko, _fmt, ln, _mx, do = struct.unpack_from("<HHIII", sfo, 20 + 16 * i)
        k = sfo[kt + ko:sfo.index(b"\0", kt + ko)].decode()
        if k == "DISC_ID":
            return sfo[dt + do:dt + do + ln].rstrip(b"\0").decode()
    raise Divergencia("PARAM.SFO sem DISC_ID")


# ---------------------------------------------------------------- GPDA
def folhas(blob: bytes, caminho="", out=None) -> dict:
    """{caminho completo: bytes armazenados} de todas as folhas (ordem preservada)"""
    out = {} if out is None else out
    for x in gpda.parse_gpda(blob):
        d = blob[x.data_offset:x.data_offset + x.data_size]; c = f"{caminho}/{x.name.strip()}" if caminho else x.name.strip()
        if d[:4] == b"GPDA":
            folhas(d, c, out)
        else:
            if c in out:
                raise Divergencia(f"caminho repetido no GPDA: {c}")
            out[c] = d
    return out


def trocar(blob: bytes, novos_gim: dict, caminho="", rep=None) -> bytes:
    """= imagens_pt._trocar (mesma lógica de chave/gzip), devolvendo também os caminhos trocados"""
    itens, mudou = [], False
    for x in gpda.parse_gpda(blob):
        d = blob[x.data_offset:x.data_offset + x.data_size]; c = f"{caminho}/{x.name.strip()}" if caminho else x.name.strip()
        if d[:4] == b"GPDA":
            nd = trocar(d, novos_gim, c, rep)
        elif _chave(c, novos_gim):
            k = _chave(c, novos_gim); nd = gzip.compress(novos_gim[k], 9, mtime=0) if d[:2] == b"\x1f\x8b" else novos_gim[k]; rep.append((c, k))
        else:
            nd = d
        mudou |= nd is not d; itens.append((x.name, nd))
    return gpda.build_gpda(itens) if mudou else blob


def trocar_por_caminho(blob: bytes, armazenados: dict, caminho="") -> bytes:
    """recuperação: devolve a cada caminho completo os bytes ARMAZENADOS originais (sem recomprimir)"""
    itens, mudou = [], False
    for x in gpda.parse_gpda(blob):
        d = blob[x.data_offset:x.data_offset + x.data_size]; c = f"{caminho}/{x.name.strip()}" if caminho else x.name.strip()
        nd = trocar_por_caminho(d, armazenados, c) if d[:4] == b"GPDA" else armazenados.get(c, d)
        mudou |= nd is not d; itens.append((x.name, nd))
    return gpda.build_gpda(itens) if mudou else blob


def bruto(d: bytes) -> bytes:
    return gzip.decompress(d) if d[:2] == b"\x1f\x8b" else d


def gim_rgba(gim: bytes) -> np.ndarray:
    with gim2png(gim, SimpleNamespace(verbose=False)) as im:
        return np.array(im.convert("RGBA"))


# ---------------------------------------------------------------- first.dat: PNG inteiros
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
RAIZ_PNG = ("/PSP_GAME/ICON0.PNG", "/PSP_GAME/INSDIR/ICON0.PNG", "/PSP_GAME/PIC1.PNG", "/PSP_GAME/INSDIR/PIC1.PNG")


def png_rgba(b: bytes) -> np.ndarray:
    im = Image.open(io.BytesIO(b)); im.verify()
    return np.array(Image.open(io.BytesIO(b)).convert("RGBA"))


def trocar_first_png(base: bytes, itens, sel, png_jp, jp_raiz, log, falha, disco):
    """troca entradas PNG do first.dat pelo PNG candidato (bytes inteiros, sem recodificar); confere destino, irmãos, releitura e recuperação"""
    if not itens:
        return base, []
    fb = folhas(base); troca = {}; infos = {}
    for it in itens:
        k = it["chaves"][0]; r = it["row"]
        info = dict(linha=it["linha"], disco=disco, recurso=r["recurso"], estado=it["estado"], destino="first.dat (PNG)", chave=k,
                    candidato=r["candidata_escolhida"], md5_ok=it["md5_ok"], sha256_ok=it["sha_ok"])
        achados = [c for c in fb if c == k]
        if len(achados) != 1:
            falha(it, f"first.dat:{k}: {len(achados)} entradas com esse caminho exato na ISO-base (esperado 1)"); info["resultado"] = "FALHA: destino"; log.append(info); continue
        if bruto(fb[k])[:8] != PNG_MAGIC or k not in png_jp:
            falha(it, f"first.dat:{k}: a entrada original não é PNG (ou não existe no JP)"); info["resultado"] = "FALHA: não é PNG"; log.append(info); continue
        try:
            pt = png_rgba(it["bytes"])
        except Exception as e:  # noqa: BLE001
            falha(it, f"first.dat:{k}: candidato não é PNG válido ({e})"); info["resultado"] = "FALHA: PNG inválido"; log.append(info); continue
        j = png_rgba(png_jp[k]); info.update(dim_jp=f"{j.shape[1]}x{j.shape[0]}", dim_pt=f"{pt.shape[1]}x{pt.shape[0]}")
        if j.shape != pt.shape:
            falha(it, f"first.dat:{k}: dimensões {info['dim_pt']} ≠ JP {info['dim_jp']}"); info["resultado"] = "FALHA: dimensões"; log.append(info); continue
        difs = {}
        for c, b in png_jp.items():
            o = png_rgba(b)
            if o.shape == pt.shape:
                difs[c] = int((o != pt).any(-1).sum())
        info["px_diferentes_do_JP"] = json.dumps(difs, ensure_ascii=False)
        outros = {c: v for c, v in difs.items() if c != k}
        # margem: save/ICON0 e save/ICON1 do JP só diferem na legenda (toda nova no PT) → contagem quase igual; só acusa com folga clara.
        # Os casos ambíguos são resolvidos pelas regras exatas abaixo (irmão byte a byte na raiz; candidatos distintos para JP distintos).
        if outros and min(outros.values()) < difs[k] * 0.95 - 16:
            falha(it, f"DESTINO DIVERGENTE: o candidato parte do JP first.dat:{min(outros, key=outros.get)} ({min(outros.values())} px diferentes), "
                      f"não do first.dat:{k} do manifesto ({difs[k]} px)")
        # irmão na raiz da ISO (mesmo PNG JP byte a byte): tem de receber a MESMA candidata, com o mesmo estado
        for c_r, b_r in jp_raiz.items():
            if b_r != png_jp[k]:
                continue
            irma = [x for x in sel if x["tipo"] == "raiz" and x["chaves"][0].upper() == c_r.upper()]
            if irma and (irma[0]["row"]["md5"] != r["md5"] or irma[0]["entra"] != it["entra"]):
                falha(it, f"destino-irmão {c_r} com candidata ou estado diferente — os dois lugares têm de receber o mesmo arquivo")
            elif not irma and f"ISO:{c_r[1:]}" in RECURSOS_DO_DISCO:
                falha(it, f"o irmão {c_r} (mesmo PNG JP) existe no manifesto mas ficou fora do filtro --recursos — selecionar os dois")
            elif not irma:
                falha(it, f"o mesmo PNG JP também está em {c_r}, sem linha no manifesto — decidir se troca os dois")
            else:
                info["obs"] = f"irmão {c_r} coberto (mesma candidata)"
        if k in troca:
            falha(it, f"first.dat:{k}: duas linhas para o mesmo destino"); continue
        for k2, i2 in infos.items():
            if png_jp[k2] != png_jp[k] and i2.get("md5_candidato") == r["md5"]:
                falha(it, f"mesmo candidato para PNGs JP diferentes (first.dat:{k2} e first.dat:{k}) — destino trocado?")
        info["md5_candidato"] = r["md5"]
        troca[k] = gzip.compress(it["bytes"], 9, mtime=0) if fb[k][:2] == b"\x1f\x8b" else it["bytes"]
        info.update(sha256_antes=sha(fb[k]), sha256_depois=sha(troca[k]), ja_igual=fb[k] == troca[k]); infos[k] = info
    if not troca:
        return base, []
    novo = trocar_por_caminho(base, troca); fn = folhas(novo)
    if list(fb) != list(fn):
        falha(None, "first.dat (PNG): a lista de entradas mudou")
    for c in fb:
        if c not in troca and fb[c] != fn.get(c):
            falha(None, f"first.dat (PNG): entrada não pedida mudou: {c}")
    ents = []
    for k, b in troca.items():
        lido = bruto(fn.get(k, b""))
        ok_leitura = lido == bruto(b) and png_rgba(lido).shape == png_rgba(png_jp[k]).shape
        if not ok_leitura:
            falha(None, f"first.dat:{k}: a releitura depois da reconstrução NÃO devolveu o candidato")
        infos[k].update(releitura_ok=ok_leitura, resultado="PRONTO" if ok_leitura else "FALHA: releitura"); log.append(infos[k])
        ents.append(dict(entrada=k, chave=k, gzip=fb[k][:2] == b"\x1f\x8b", sha256_antes=sha(fb[k]), sha256_depois=sha(fn[k]), ja_igual=fb[k] == fn[k], antes=fb[k],
                         linha=infos[k]["linha"]))
    if trocar_por_caminho(novo, {e["entrada"]: e["antes"] for e in ents}) != base:
        falha(None, "first.dat (PNG): o teste de recuperação NÃO reconstruiu a base byte a byte")
    return novo, ents


# ---------------------------------------------------------------- manifesto
def ler_manifesto(disco, filtro, incluir_pendentes):
    b = MANIFESTO.read_bytes()
    if sha(b) != MANIFESTO_SHA256:
        raise Divergencia(f"manifesto com sha256 {sha(b)[:16]}… ≠ esperado {MANIFESTO_SHA256[:16]}…")
    linhas = list(csv.DictReader(io.StringIO(b.decode("utf-8")), delimiter="\t"))
    global RECURSOS_DO_DISCO
    RECURSOS_DO_DISCO = {r["recurso"] for r in linhas if r["disco"] in (disco, "1 e 2")}     # para distinguir "sem linha" de "fora do filtro"
    sel = []
    for n, r in enumerate(linhas, 2):
        if r["disco"] not in (disco, "1 e 2") or (filtro and not re.search(filtro, r["recurso"])):
            continue
        if (disco, r["recurso"]) in PENDENTES_LISTA or (r["disco"] == "1 e 2" and (disco, r["recurso"]) in PENDENTES_LISTA):
            estado = "PENDENTE (lista 21/11)"
        elif TEXTO_PENDENTE.search(r["aprovacao_visual"].split("(registro:")[0]):
            estado = "PENDENTE (texto do manifesto; fora da lista de 21/11)"
        else:
            estado = "APROVADO"
        rec = r["recurso"]
        if rec.startswith("ISO:"):
            tipo, chaves = "raiz", ["/" + rec[4:]]
        elif rec.startswith("first.dat:") and rec.upper().endswith(".PNG"):
            tipo, chaves = "first_png", [rec[len("first.dat:"):]]
        elif rec.startswith("first.dat:"):
            tipo, chaves = "first", [rec[len("first.dat:"):]]
        elif rec.startswith("FONTE.PGF"):
            tipo, chaves = "fonte", [FONTE]
        else:
            tipo, chaves = "res", [c.strip() for c in re.split(r"\s+[/+]\s+", rec)]
        sel.append(dict(linha=n, row=r, estado=estado, tipo=tipo, chaves=chaves,
                        entra=estado == "APROVADO" or incluir_pendentes))
    return sel


# ---------------------------------------------------------------- simulação / montagem em memória
def montar(disco, iso_base, sel, hud, log, div):
    def falha(item, msg):
        div.append(f"linha {item['linha'] if item else '-'} {item['row']['recurso'] if item else ''}: {msg}".strip()); return False

    # identidade da ISO-base
    sfo = isofs.read_file(iso_base, SFO); did = disc_id(sfo)
    if did != DISC_ID[disco]:
        raise Divergencia(f"ISO-base é {did}, mas --disco {disco} pede {DISC_ID[disco]}")
    umd = isofs.read_file(iso_base, UMD)
    if DISC_ID[disco][:4].encode() + b"-" + DISC_ID[disco][4:].encode() not in umd:
        raise Divergencia(f"UMD_DATA.BIN da ISO-base não traz {DISC_ID[disco]}")
    jp = JP_EXTRAIDO[disco]
    if disc_id((jp / "PARAM.SFO").read_bytes()) != DISC_ID[disco]:
        raise Divergencia("extração JP de outro disco")

    # candidatos: existência e hashes
    for it in sel:
        # caminho_completo é o absoluto; candidata_escolhida é relativo à pasta da etapa que o gerou (às vezes com nota entre
        # parênteses) → tem de ser sufixo do completo; o arquivo tem de estar dentro do projeto
        r = it["row"]; p = Path(r["caminho_completo"]); rel = re.sub(r"\s+\(.*\)$", "", r["candidata_escolhida"])
        it["path"] = p
        if not str(p.resolve()).startswith(str(ROOT) + "/") or not str(p).endswith("/" + rel):
            falha(it, f"caminho_completo {p} não corresponde a candidata_escolhida {rel}"); it["ok"] = False; continue
        if not p.is_file():
            falha(it, f"candidato não existe: {p}"); it["ok"] = False; continue
        b = p.read_bytes(); it["bytes"] = b
        it["md5_ok"] = hashlib.md5(b).hexdigest() == r["md5"]; it["sha_ok"] = sha(b) == r["sha256"]
        it["ok"] = it["md5_ok"] and it["sha_ok"]
        if not it["ok"]:
            falha(it, f"hash do candidato ≠ manifesto (md5 {'ok' if it['md5_ok'] else 'DIFERENTE'}, sha256 {'ok' if it['sha_ok'] else 'DIFERENTE'})")
    entram = [it for it in sel if it["entra"]]
    # chaves duplicadas entre linhas que entram
    vistas = {}
    for it in entram:
        for k in it["chaves"]:
            if (it["tipo"], k) in vistas:
                falha(it, f"chave {k} também na linha {vistas[(it['tipo'], k)]} (ambíguo)")
            vistas[(it["tipo"], k)] = it["linha"]

    res_base = isofs.read_file(iso_base, RES); first_base = isofs.read_file(iso_base, FIRST)
    res_jp = (jp / "RES.DAT").read_bytes(); first_jp = (jp / "first.dat").read_bytes()
    saida, antes_iso = {}, {}

    # ---- RES.DAT e first.dat (texturas)
    def preparar_texturas(itens, blob_jp, rotulo):
        nomes = {k for it in itens for k in it["chaves"]}
        jp_raw = {}
        for c, d in folhas(blob_jp).items():
            k = _chave(c, nomes)
            if k and k not in jp_raw:
                jp_raw[k] = bruto(d)
        gims = {}
        for it in itens:
            if not it.get("ok"):
                continue
            pt = np.array(Image.open(io.BytesIO(it["bytes"])).convert("RGBA"))
            for k in it["chaves"]:
                info = dict(linha=it["linha"], disco=disco, recurso=it["row"]["recurso"], estado=it["estado"], destino=rotulo, chave=k,
                            candidato=it["row"]["candidata_escolhida"], md5_ok=it["md5_ok"], sha256_ok=it["sha_ok"], dim_pt=f"{pt.shape[1]}x{pt.shape[0]}")
                if k not in jp_raw:
                    falha(it, f"{k}: sem textura original no {rotulo} JP"); info["resultado"] = "FALHA: sem original JP"; log.append(info); continue
                fmt = peek_format(jp_raw[k]); j = gim_rgba(jp_raw[k])
                info.update(formato_gim_jp=fmt, dim_jp=f"{j.shape[1]}x{j.shape[0]}", alfa_igual_jp=bool(j.shape == pt.shape and (j[..., 3] == pt[..., 3]).all()))
                if j.shape != pt.shape:
                    exc = DIMENSAO_EXCECOES.get(k)
                    if exc and exc[0] == info["dim_jp"] and exc[1] == info["dim_pt"] and hud:
                        info["obs"] = f"EXCEÇÃO DE DIMENSÃO documentada ({exc[2]}); só vale junto com o patch do HUD (--hud, incluído)"
                    else:
                        motivo = " (exceção documentada, mas exige --hud)" if exc else ""
                        falha(it, f"{k}: dimensões {info['dim_pt']} ≠ JP {info['dim_jp']}{motivo}"); info["resultado"] = "FALHA: dimensões"; log.append(info); continue
                g, aviso = encode_to_gim(it["bytes"], fmt)
                dec = gim_rgba(g); vis = (pt[..., 3] > 0) | (dec[..., 3] > 0)
                info["ciclo_px_visiveis"] = int(((dec != pt).any(-1) & vis).sum())
                if aviso:
                    falha(it, f"{k}: a codificação precisou quantizar ({aviso})")
                if info["ciclo_px_visiveis"]:
                    falha(it, f"{k}: ciclo PNG→GIM→PNG com {info['ciclo_px_visiveis']} px visíveis diferentes")
                if k in gims and gims[k] != g:
                    falha(it, f"{k}: duas versões diferentes para a mesma chave")
                gims[k] = g; info["sha256_gim_novo"] = sha(g); info["resultado"] = "PRONTO"; log.append(info)
        return gims

    def aplicar_gpda(base, gims, rotulo, caminho_iso):
        if not gims:
            return base, []
        rep = []; novo = trocar(base, gims, "", rep)
        usadas = {k for _, k in rep}
        for k in sorted(set(gims) - usadas):
            falha(None, f"{rotulo}: chave {k} sem nenhuma entrada na ISO-base")
        fa, fn = folhas(base), folhas(novo)
        if list(fa) != list(fn):
            falha(None, f"{rotulo}: a lista de entradas mudou")
        trocados = {c for c, _ in rep}
        for c in fa:
            if c not in trocados and fa[c] != fn.get(c):
                falha(None, f"{rotulo}: entrada não pedida mudou: {c}")
        ents = []
        for c, k in rep:
            ents.append(dict(entrada=c, chave=k, gzip=fa[c][:2] == b"\x1f\x8b", sha256_antes=sha(fa[c]), sha256_depois=sha(fn[c]),
                             ja_igual=bruto(fa[c]) == gims[k], antes=fa[c]))
        # recuperação (em memória): devolver os bytes antigos tem de reconstruir a base byte a byte
        if trocar_por_caminho(novo, {e["entrada"]: e["antes"] for e in ents}) != base:
            falha(None, f"{rotulo}: o teste de recuperação NÃO reconstruiu a base byte a byte")
        return novo, ents

    it_res = [it for it in entram if it["tipo"] == "res"]; it_first = [it for it in entram if it["tipo"] == "first"]
    g_res = preparar_texturas(it_res, res_jp, "RES.DAT"); g_first = preparar_texturas(it_first, first_jp, "first.dat")
    res_novo, ents_res = aplicar_gpda(res_base, g_res, "RES.DAT", RES)
    first_novo = seekmap.update_for(res_novo, first_base) if res_novo is not res_base else first_base
    first_tex, ents_first = aplicar_gpda(first_novo, g_first, "first.dat", FIRST)
    if g_first:
        # mesma conferência do mecanismo oficial (first_raiz): as duas rotas têm de dar o mesmo first.dat
        ref, _ = first_raiz.trocar_first(first_novo, {k: it["path"] for it in it_first if it.get("ok") for k in it["chaves"]})
        if ref != first_tex:
            falha(None, "first.dat: resultado ≠ first_raiz.trocar_first")
    if res_novo is not res_base:
        saida[RES] = res_novo; antes_iso[RES] = res_base
        if seekmap.extract_text(first_novo) != seekmap.regenerate(res_novo, seekmap.extract_text(first_base)):
            falha(None, "seekmap do first.dat não corresponde ao RES.DAT novo")
    # ---- first.dat: PNG inteiros (save/ICON0, save/ICON1, save/PIC1) — 22/11
    png_jp = {c: bruto(d) for c, d in folhas(first_jp).items() if bruto(d)[:8] == PNG_MAGIC}
    jp_raiz = {c: isofs.read_file(JP_ISO[disco], c) for c in RAIZ_PNG if JP_ISO[disco].is_file()}
    first_tex, e_png = trocar_first_png(first_tex, [it for it in entram if it["tipo"] == "first_png" and it.get("ok")], sel, png_jp, jp_raiz, log, falha, disco)
    ents_first += e_png
    if first_tex != first_base:
        saida[FIRST] = first_tex; antes_iso[FIRST] = first_base
    for e in ents_res + ents_first:
        if "linha" in e:
            continue
        alvo = [x for x in log if x["chave"] == e["chave"] and x["destino"] in ("RES.DAT", "first.dat")]
        e["linha"] = alvo[0]["linha"] if alvo else ""

    # ---- arquivos inteiros: raiz da ISO e FONTE.PGF
    nomes_iso = {e.path.upper(): e.path for e in isofs.entries(iso_base)}
    nomes_jp = {e.path.upper(): e.path for e in isofs.entries(JP_ISO[disco])} if JP_ISO[disco].is_file() else {}
    for it in [it for it in entram if it["tipo"] in ("raiz", "fonte") and it.get("ok")]:
        alvo = it["chaves"][0]
        info = dict(linha=it["linha"], disco=disco, recurso=it["row"]["recurso"], estado=it["estado"], destino="ISO", chave=alvo,
                    candidato=it["row"]["candidata_escolhida"], md5_ok=it["md5_ok"], sha256_ok=it["sha_ok"])
        if alvo.upper() not in nomes_iso:
            falha(it, f"{alvo} não existe na ISO-base"); info["resultado"] = "FALHA: destino inexistente"; log.append(info); continue
        velho = isofs.read_file(iso_base, alvo); info["sha256_antes"] = sha(velho)
        if it["tipo"] == "fonte":
            if len(velho) != len(it["bytes"]):
                falha(it, f"FONTE.PGF com {len(it['bytes'])} bytes ≠ base {len(velho)}")
            info["bytes_diferentes"] = sum(a != b for a, b in zip(velho, it["bytes"]))
            info["obs"] = f"{info['bytes_diferentes']} bytes diferentes da FONTE.PGF da base"
        else:
            pt = np.array(Image.open(io.BytesIO(it["bytes"])).convert("RGBA")); info["dim_pt"] = f"{pt.shape[1]}x{pt.shape[0]}"
            difs = {}
            nome = alvo.rsplit("/", 1)[1]
            for cand in (f"/PSP_GAME/{nome}", f"/PSP_GAME/INSDIR/{nome}"):
                if cand.upper() in nomes_jp:
                    o = np.array(Image.open(io.BytesIO(isofs.read_file(JP_ISO[disco], cand))).convert("RGBA"))
                    difs[cand] = int((o != pt).any(-1).sum()) if o.shape == pt.shape else -1
            info["px_diferentes_do_JP"] = json.dumps(difs, ensure_ascii=False)
            if difs.get(alvo, -1) < 0:
                falha(it, f"{alvo}: tamanho em pixels ≠ original JP no mesmo caminho")
            outros = {c: v for c, v in difs.items() if c.upper() != alvo.upper() and v >= 0}
            if outros and min(outros.values()) < difs.get(alvo, 10 ** 9):
                falha(it, f"DESTINO DIVERGENTE: o candidato parte do JP {min(outros, key=outros.get)} ({min(outros.values())} px diferentes), "
                          f"não do {alvo} do manifesto ({difs.get(alvo)} px)")
            iguais = [c for c in (f"/PSP_GAME/{nome}", f"/PSP_GAME/INSDIR/{nome}")
                      if c.upper() in nomes_iso and c.upper() != alvo.upper() and isofs.read_file(iso_base, c) == velho]
            # destino-irmão coberto por outra linha do manifesto com a MESMA candidata e que também entra → é cobertura dupla intencional
            irmas = {x["chaves"][0].upper(): x for x in sel if x["tipo"] == "raiz" and x is not it}
            sem_cobertura = [c for c in iguais if c.upper() not in irmas]
            incoerentes = [c for c in iguais if c.upper() in irmas and (irmas[c.upper()]["row"]["md5"] != it["row"]["md5"] or irmas[c.upper()]["entra"] != it["entra"])]
            if sem_cobertura:
                falha(it, f"o mesmo arquivo da base também está em {sem_cobertura}; o manifesto só cobre {alvo} — decidir se troca os dois")
            if incoerentes:
                falha(it, f"destino-irmão {incoerentes} com candidata ou estado diferente — os dois lugares têm de receber o mesmo arquivo")
            if iguais and not sem_cobertura and not incoerentes:
                info["obs"] = f"mesmo arquivo JP também em {iguais}: coberto pela linha-irmã (mesma candidata)"
            # irmão DENTRO do first.dat (ex.: INSDIR/ICON0 = save/ICON1; PIC1 = save/PIC1, JP byte a byte)
            if alvo.upper() in {c.upper() for c in jp_raiz}:
                jpb = jp_raiz[next(c for c in jp_raiz if c.upper() == alvo.upper())]
                for c_f, b_f in png_jp.items():
                    if b_f != jpb:
                        continue
                    irma = [x for x in sel if x["tipo"] == "first_png" and x["chaves"][0] == c_f]
                    if irma and (irma[0]["row"]["md5"] != it["row"]["md5"] or irma[0]["entra"] != it["entra"]):
                        falha(it, f"destino-irmão first.dat:{c_f} com candidata ou estado diferente — os dois lugares têm de receber o mesmo arquivo")
                    elif not irma and it["estado"] == "APROVADO" and f"first.dat:{c_f}" in RECURSOS_DO_DISCO:
                        falha(it, f"o irmão first.dat:{c_f} (mesmo PNG JP) existe no manifesto mas ficou fora do filtro --recursos — selecionar os dois")
                    elif not irma and it["estado"] == "APROVADO":
                        falha(it, f"o mesmo PNG JP também está em first.dat:{c_f}, sem linha no manifesto — um aprovado entra em todos os destinos")
                    elif not irma:
                        info["obs"] = (info.get("obs", "") + f" · irmão first.dat:{c_f} sem linha (item pendente; só teste)").strip(" ·")
                    else:
                        info["obs"] = (info.get("obs", "") + f" · irmão first.dat:{c_f} coberto (mesma candidata)").strip(" ·")
        info["ja_igual"] = velho == it["bytes"]; info["sha256_depois"] = sha(it["bytes"]); info["resultado"] = "PRONTO"; log.append(info)
        if velho != it["bytes"]:
            saida[nomes_iso[alvo.upper()]] = it["bytes"]; antes_iso[nomes_iso[alvo.upper()]] = velho

    # ---- interface: HUD do quebra-blocos
    if hud:
        env = isofs.read_file(iso_base, ENVPSP); na, nd = env.count(HUD_ANTES), env.count(HUD_DEPOIS)
        info = dict(linha="-", disco=disco, recurso="envpsp.dat HUD (vidas + contador azul)", estado="APROVADO (PATCHES_BINARIOS 17/11)",
                    destino="ISO", chave=ENVPSP, sha256_antes=sha(env))
        if na == 1 and nd == 0:
            off = env.find(HUD_ANTES); novo = env[:off] + HUD_DEPOIS + env[off + len(HUD_ANTES):]
            assert len(novo) == len(env) and sum(a != b for a, b in zip(env, novo)) <= 8
            info.update(obs=f"padrão em {off:#x}", sha256_depois=sha(novo), resultado="PRONTO", ja_igual=False)
            saida[ENVPSP] = novo; antes_iso[ENVPSP] = env
        elif na == 0 and nd == 1:
            info.update(obs="já aplicado na base", resultado="PRONTO", ja_igual=True, sha256_depois=sha(env))
        else:
            falha(None, f"envpsp.dat: padrão do HUD antes={na} depois={nd} (esperado exatamente 1)"); info["resultado"] = "FALHA"
        log.append(info)
    return saida, antes_iso, ents_res, ents_first


# ---------------------------------------------------------------- proteções de saída
def conferir_saida(saida: Path, iso_base: Path):
    s = saida.resolve()
    proibidos = [ROOT / "entrega"] + [p.parent for p in JP_ISO.values()] + [ROOT / f"Ore no Imouto (English v1) Disc {d}" for d in "12"]
    if any(str(s).startswith(str(p.resolve())) for p in proibidos):
        raise Divergencia(f"saída proibida (entrega/originais): {s}")
    if not str(s).startswith(str((ROOT / "build/iso_teste").resolve()) + "/"):
        raise Divergencia("a saída tem de ficar em build/iso_teste/")
    if s.exists():
        raise Divergencia(f"a saída já existe (nunca sobrescrever): {s}")
    if s == iso_base.resolve():
        raise Divergencia("a saída é a ISO-base")
    if shutil.disk_usage(s.parent).free < iso_base.stat().st_size + 512 * 2 ** 20:
        raise Divergencia("espaço livre insuficiente para a ISO de teste")


def gravar_tsv(p, linhas):
    campos = []
    for l in linhas:
        campos += [k for k in l if k not in campos and k != "antes"]
    with open(p, "w", encoding="utf-8", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=campos, delimiter="\t", lineterminator="\n", extrasaction="ignore"); w.writeheader(); w.writerows(linhas)


def restaurar(rec: Path, iso: Path, saida: Path):
    idx = json.loads((rec / "indice.json").read_text(encoding="utf-8"))
    novos = {}
    for caminho, d in idx["arquivos_iso"].items():
        atual = isofs.read_file(iso, caminho)
        if sha(atual) != d["sha256_depois"]:
            raise Divergencia(f"{caminho}: a ISO não é a versão que esta recuperação conhece")
        if d.get("inteiro"):                      # arquivos pequenos (raiz, FONTE, envpsp, first.dat): cópia inteira
            velho = (rec / d["inteiro"]).read_bytes()
        else:                                     # RES.DAT: só as entradas substituídas (bytes armazenados originais)
            velho = trocar_por_caminho(atual, {e["entrada"]: (rec / e["arquivo"]).read_bytes() for e in d["entradas"]})
        if sha(velho) != d["sha256_antes"]:
            raise Divergencia(f"{caminho}: a reconstrução não bate com o hash anterior")
        novos[caminho] = velho
    conferir_saida(saida, iso)
    iso_grow.write_files_into_iso(str(iso), novos, str(saida))
    for c, b in novos.items():
        assert isofs.read_file(str(saida), c) == b
    print("versão anterior reconstruída em", saida)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--disco", choices=["1", "2"])
    ap.add_argument("--manifesto", choices=sorted(MANIFESTOS), default=PADRAO, help="manifesto (somente leitura, sha256 conferido)")
    ap.add_argument("--iso-base", type=Path)
    ap.add_argument("--recursos", default=None, help="regex sobre a coluna 'recurso' (padrão: todas as linhas do disco)")
    ap.add_argument("--incluir-pendentes", action="store_true", help="SÓ TESTE: inclui as linhas pendentes")
    ap.add_argument("--hud", action="store_true", help="inclui o patch do HUD do quebra-blocos (envpsp.dat)")
    ap.add_argument("--aplicar", action="store_true"); ap.add_argument("--saida", type=Path)
    ap.add_argument("--relatorio", type=Path)
    ap.add_argument("--restaurar", type=Path, help="pasta de recuperação"); ap.add_argument("--iso", type=Path)
    a = ap.parse_args()
    if a.restaurar:
        restaurar(a.restaurar, a.iso, a.saida); return 0
    if not (a.disco and a.iso_base):
        ap.error("--disco e --iso-base são obrigatórios")
    global MANIFESTO, MANIFESTO_SHA256
    MANIFESTO, MANIFESTO_SHA256 = MANIFESTOS[a.manifesto]
    modo = "aplicacao" if a.aplicar else "simulacao"
    rel = a.relatorio or AQUI / "execucoes" / f"{datetime.datetime.now():%Y%m%d_%H%M%S}_D{a.disco}_{modo}"
    rel.mkdir(parents=True, exist_ok=False)
    log, div = [], []
    try:
        if a.aplicar:
            if not a.saida:
                raise Divergencia("--aplicar exige --saida")
            if a.incluir_pendentes and "TESTE" not in a.saida.name:
                raise Divergencia("com --incluir-pendentes a saída precisa ter TESTE no nome")
            conferir_saida(a.saida, a.iso_base)
        sel = ler_manifesto(a.disco, a.recursos, a.incluir_pendentes)
        saida, antes_iso, ents_res, ents_first = montar(a.disco, a.iso_base, sel, a.hud, log, div)
    except Divergencia as e:
        div.append(str(e)); sel, saida, antes_iso, ents_res, ents_first = [], {}, {}, [], []
    fora = [dict(linha=it["linha"], recurso=it["row"]["recurso"], estado=it["estado"], tipo=it["tipo"]) for it in sel if not it["entra"]]
    gravar_tsv(rel / "substituicoes.tsv", log)
    gravar_tsv(rel / "entradas_resdat_first.tsv", [{k: v for k, v in e.items() if k != "antes"} for e in ents_res + ents_first] or [{"entrada": ""}])
    gravar_tsv(rel / "fora_por_estado.tsv", fora or [{"linha": ""}])
    resumo = dict(modo=modo, disco=a.disco, iso_base=str(a.iso_base), manifesto=str(MANIFESTO.relative_to(ROOT)), filtro=a.recursos,
                  linhas_do_disco=len(sel), entram=sum(it["entra"] for it in sel), fora_por_estado=len(fora),
                  chaves_prontas=sum(1 for x in log if x.get("resultado") == "PRONTO"),
                  entradas_resdat=len(ents_res), entradas_first=len(ents_first),
                  entradas_ja_iguais=sum(e["ja_igual"] for e in ents_res + ents_first),
                  arquivos_iso_alterados=sorted(saida), divergencias=div, resultado="OK" if not div else "ABORTARIA" if not a.aplicar else "ABORTADO")
    (rel / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in resumo.items() if k != "divergencias"}, ensure_ascii=False, indent=1))
    for d in div:
        print("DIVERGÊNCIA:", d)
    if div:
        return 2
    if a.aplicar:
        recd = a.saida.with_name(a.saida.stem + "_recuperacao"); recd.mkdir(exist_ok=False)
        idx = dict(iso_base=str(a.iso_base), sha256_iso_base_arquivos={}, arquivos_iso={})
        for c, velho in antes_iso.items():
            d = dict(sha256_antes=sha(velho), sha256_depois=sha(saida[c]))
            if c == RES:
                d["entradas"] = []; (recd / "entradas").mkdir(exist_ok=True)
                for i, e in enumerate(ents_res):
                    f = f"entradas/RES.DAT_{i:05d}.bin"; (recd / f).write_bytes(e["antes"])
                    d["entradas"].append(dict(entrada=e["entrada"], arquivo=f, sha256=e["sha256_antes"]))
            else:
                f = "inteiros/" + c.strip("/").replace("/", "__"); (recd / "inteiros").mkdir(exist_ok=True); (recd / f).write_bytes(velho); d["inteiro"] = f
            idx["arquivos_iso"][c] = d
        (recd / "indice.json").write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
        iso_grow.write_files_into_iso(str(a.iso_base), saida, str(a.saida))
        for c, b in saida.items():
            if isofs.read_file(str(a.saida), c) != b:
                raise SystemExit(f"releitura falhou: {c}")
        print("ISO de teste:", a.saida, "· recuperação:", recd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
