# Estado real do projeto em 13/11/2026

Escrito para: você (Mike). Inventário do que existe hoje no disco, conferido nesta sessão. Hashes completos em
`evidencias/hashes_isos.tsv` (md5 e sha256 de todas as ISOs, calculados em 13/11).

## 1. Diretório e organização

* Projeto: `/home/mike/Documentos/Oreimo/` (não é repositório git; a publicação fica na pasta separada de `ferramentas/publicacao/`).
* Disco 1: `traducao/disco1/` (299 cenas com PT, `sistema/`, auditorias `auditoria_fidelidade/` e `auditoria_final_integridade/`).
* Disco 2: `traducao/disco2/` (269 cenas, `humana/`, `revisao_humana/`, `auditoria_pre_integracao/` com as Fases 7–14).
* Esta retomada: `traducao/RETOMADA_13NOV/` (documentos, tabelas, scripts, evidências) e, fora dela, só dados de teste
  reprodutíveis: `build/d1retomada/`, `build/ppsspp_d1r/`, `testes/inspecao_d1r/`.
* Espaço livre: 30 GB (era 35 GB no início da sessão).

## 2. ISOs

### Originais (só lidas)

| ISO | Tamanho | md5 |
|---|---:|---|
| `Ore no Imouto (Japan) Disc 1.iso` | 1.493.139.456 | `0bf0132e8a5a6efdcffde355a35a3ff8` |
| `Ore no Imouto (Japan) Disc 2.iso` | 1.498.316.800 | `1b774694d0a93cabf79296c0ddf28a91` |
| `Ore no Imouto (English v1) Disc 1.iso` | 1.405.437.952 | `0400f6093f9edfc7a0b6e9f54357da08` |
| `Ore no Imouto (English v1) Disc 2.iso` | 1.423.763.456 | `03bdd2cd522db608a4a49c5d828213b5` |

### Disco 1

| ISO | md5 / sha256 (início) | Situação |
|---|---|---|
| `entrega/Oreimo_Disco1_PTBR.iso` | `53eab2987b900657fc51d702f92518aa` / `7cfecbde7222…` | **entrega aprovada**, somente leitura, intacta; reproduzível byte a byte a partir das fontes oficiais (10/11) |
| `build/iso_teste/Oreimo_Disco1_PTBR_TESTE_base_jp_fonte_aprovada.iso` | mesmo md5 da entrega | origem da entrega |
| `backups/disco1/…_BACKUP_2026-10-31_md5-55305fb6.iso` | `55305fb6…` | entrega anterior (base inglesa); não apagar |
| `build/iso_teste/base_jp_fonte_aprovada_995c9a3e.iso`, `…_TESTE_sem_ingles.iso`, `estavel_*.iso` (5) | ver tsv | testes antigos de 31/10–01/11 (reservas registradas no STATUS) |
| `build/d1final/raiz_candidata/build/iso_teste/D1_candidata_final.iso` | `48a25a1cdd880f44…` / `208c0cb0f3c5…` | candidata de 10/11 (10 correções + patch dos Records); preservada |
| **`build/d1retomada/raiz/build/iso_teste/D1_candidata_retomada.iso`** | **`9158d9c2003ea73898961844be0e41d0`** / `af328a36ce04…` | **nova candidata desta sessão** (11 correções + patch dos Records) |

### Disco 2

| ISO | sha256 | Situação |
|---|---|---|
| `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso` | `30f39ef4b5c2…` | **V4 protegida** (43 unidades integradas) |
| `build/fase10/raiz/build/iso_teste/F10_conjunta_RT.iso` | `d7de8c5346be…` | Fase 10 |
| `build/fase11/raiz/build/iso_teste/F11_ensaio_importacao.iso` | `89d5c7fe5e9a…` | Fase 11 (2.567 importadas) |
| `build/fase13/raiz/build/iso_teste/F13_candidata_editorial.iso` | `a25a8bbaa6b5…` | Fase 13 |
| **`build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso`** | **`d731d2ebc596…`** | **candidata mais recente do Disco 2** (o relatório da F14 traz um hash errado; ver CONTEXTO §4) |
| `build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso`, `…V4_TESTE.iso`, `…CANDIDATA_TESTE.iso`, `Oreimo_D2_cand_insp_CKUR0018A.iso` | ver tsv | testes anteriores |

## 3. Fontes das traduções

| Fonte | Estado |
|---|---|
| `traducao/disco1/cenas/*.txt` (299) | oficiais; **inalteradas** (sha do conjunto `ea92d9da49cb8cde`); reproduzem a entrega |
| `build/d1retomada/raiz/traducao/disco1/cenas` | cópia com as 11 correções (11 arquivos diferem) |
| `traducao/disco2/cenas/*.txt` (269) | oficiais; 16.419/18.986 com PT (16.376 + 43 da V4); inalteradas |
| `build/fase14/raiz/traducao/disco2/cenas` | candidata do Disco 2: 18.986/18.986 com PT |
| Consolidados do Disco 2 | `COPIA_RESTAURADA_2610.tsv` (e993ec59…), `CONSOLIDADO_CANDIDATO_2610.tsv` (2cb09c36…), `IMPORTACAO_SEGURA_2567.tsv` |
| Motivos de reserva | `traducao/disco2/humana/pendentes.tsv` + `FASE11…/PROPOSTA_MIGRACAO/`; intactos; nenhum `exportar` rodado |
| Glossários | `GLOSSARIO.md` (oficial), `FASE13…/CANDIDATA_EDITORIAL/GLOSSARIO_PROPOSTA.md` (proposta do Disco 2, não aplicada) |

## 4. Ferramentas

* Oficiais (inalteradas): `ferramentas/construir.py`, `oreimo_script.py` (**ainda com o defeito dos Records**),
  `tradfile.py`, `quebra.py`, `verificar.py`, `isofs.py`, `ferramentas/ppsspp/` (lançador, cenários).
* Experimentais: `FASE9…/patch/oreimo_script_exp.py` (= construtor das raízes F10–F14, `d1final` e `d1retomada`).
* Testes: `testes/teste_roundtrip_disco1.py`, `teste_quebra.py`, `verificar_recursos_finais.py` (linha de base = entrega
  aprovada e regra antiga do 1301; ver TESTES_DISCO1.tsv), `teste_humana_disco2.py`, `teste_auditoria_d2.py`.
* Novos desta sessão (só em `RETOMADA_13NOV/scripts/` e `testes/inspecao_d1r/`): `estrutura_d1.py` (verificador
  estrutural independente), `comparar_isos.py`, `lote_romance.py`/`registrar.py` (leitura por lotes),
  `aplicar_correcoes_retomada.py`, `inventario_final_d1.py`, `gerar_correcoes.py`; perfil/lançador/roteiro do PPSSPP.

## 5. Processos e perfis

* Nenhum build ou teste antigo estava em execução no início (conferido com `ps`).
* SAVEDATA do projeto (`build/ppsspp/config/ppsspp/PSP/SAVEDATA`, 12 arquivos): não usado nos testes desta sessão;
  conferido por hash depois de cada execução (ver TESTES_DISCO1.tsv).
* Perfis descartáveis existentes: `build/ppsspp_f8`, `_f10`, `_f12`, `_f13`, `_f14` (fases do Disco 2) e
  `build/ppsspp_d1r` (esta sessão).

## 6. Espaço em disco (decisão sua)

`build/iso_teste` ocupa 18 GB; cada raiz de fase do Disco 2 ocupa ~5 GB, das quais 1,4 GB é uma **cópia física** da ISO
JP do Disco 2 (quatro cópias idênticas, `1b774694…`). Candidatas a liberar espaço sem perder nada irreproduzível: essas
quatro cópias da ISO JP (podem virar links), `estavel_*.iso` e ISOs de teste do Disco 2 anteriores à F14. **Nada foi apagado.**
