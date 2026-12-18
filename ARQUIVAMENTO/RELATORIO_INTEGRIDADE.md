# Relatório de integridade do arquivamento — Oreimo PT-BR (18/12/2026)

Repositório **privado** `Solisfeeld/oreimo-portable-ptbr` (tornado privado em 18/12, 00h08; sem login: API, página e Pages = 404).
Ramo `arquivo-completo`; tag `OREIMO_ARQUIVAMENTO_COMPLETO`; release (privada, junto do repositório) com 13 anexos.

## Verificação feita depois do envio (download completo do GitHub)

| Verificação | Resultado |
|---|---|
| Clone novo do ramo `arquivo-completo` em pasta independente (`~/oreimo-verificacao-clone`, apagada depois) | 4 commits; **41.083 arquivos OK, 0 com problema** (SHA-256 de cada arquivo × original) — `VERIFICACAO_git_20261218_0037.tsv` |
| Download em fluxo de todos os anexos (P00, P03, P05, P06, P07) | partes OK; **36.705 arquivos OK, 0 problema, 0 ausente** — `VERIFICACAO_verificar_20261218_0016.tsv` |
| Idem (P01, P02, P04) | partes OK; **259.076 arquivos OK, 0 problema, 0 ausente** — `VERIFICACAO_verificar_20261218_0031.tsv` |
| Idem (P08, histórico do Claude) | **20 arquivos OK** — `VERIFICACAO_verificar_20261218_0047.tsv` |
| Git LFS | não usado (nenhum objeto LFS); arquivos grandes estão nos anexos da release, sem custo adicional |
| Patches das ISOs derivadas | 26/26 decodificados com SHA-256 igual à ISO (`PATCHES_ISO.tsv`) |
| Extração dos arquivos do jogo a partir das ISOs originais | `restaurar_extraido.sh` testado: 53/53 SHA-256 iguais |
| Varredura de segredos nos arquivos enviados | 0 ocorrências (padrões de token/chave privada) |
| `Ore Imagens/` | 25/25 arquivos no clone, SHA-256 iguais |

Total arquivado: 41083 entradas no Git (inclui 0 duplicadas de testes) + 295801 arquivos nos anexos (13 partes .tar.zst < 2 GiB).
A comparação usa o SHA-256 dos arquivos locais calculado em 17/12 às 23h03–23h09 (`INVENTARIO_SHA256.tsv`), atualizado em 18/12 para os documentos de registro alterados depois (`finalizar_plano.py`).

## Excluídos do GitHub (inventário completo: `INVENTARIO_EXCLUIDOS.tsv`, com SHA-256)

| Categoria | Arquivos | GiB | Situação |
|---|---|---|---|
| EXCLUIDO_ISO | 30 | 42.50 | ISOs (4 originais + 26 derivadas). As 26 derivadas estão como patch xdelta3 conferido (P00). As 4 originais NÃO estão preservadas (decisão do Mike) — hashes em ISOS_ORIGINAIS.tsv. |
| EXCLUIDO_MODELO_OLLAMA | 103 | 13.64 | pesos dos modelos qwen3:8b e translategemma:12b (públicos; `ollama pull`). |
| EXCLUIDO_SAIDA_BUILD | 64 | 4.02 | RES.DAT/first.dat/envpsp.dat gerados por construir.py (saídas reproduzíveis; as ISOs que os contêm estão em patch). Inclui o RES.DAT de instalação em build/checkpoints/_INSTALACAO_s78_07dez (recriado pelo menu Instalar do jogo). |
| EXCLUIDO_ORIGINAL | 316 | 1.18 | arquivos byte a byte iguais aos originais do jogo (build/extraido e cópias): recriados por ARQUIVAMENTO/restaurar_extraido.sh (testado: 53/53). |
| EXCLUIDO_AMBIENTE | 1758 | 0.50 | build/venv (requirements_venv.txt). |
| EXCLUIDO_CACHE | 614 | 0.01 | __pycache__ e caches de shader. |
| EXCLUIDO_SEGREDO | 2 | 0.00 | `Solisfeeld Development.txt` (credencial; não lida, não enviada) e `build/ollama/home/.ollama/id_ed25519` (chave privada gerada pelo Ollama; recriada automaticamente). |

## Dependências que restam fora do GitHub

* **As 4 ISOs originais** (exclusão autorizada conscientemente pelo Mike). Sem elas não se reconstroem ISOs nem os arquivos do jogo;
  todo o trabalho autoral (traduções, recursos, decisões, evidências, patches) está preservado. Conferência de uma cópia futura:
  `verificar_isos_originais.py` e `RETOMADA_COMPLETA_OREIMO.md` §3.
* Programas reinstaláveis: PPSSPP 1.20.4 (Flathub), Python 3.13 + Pillow/numpy, pacotes do venv, Ollama + modelos, gh, git, xdelta3, zstd.
* `Solisfeeld Development.txt` (credencial) não foi arquivado de propósito: se ainda for necessário, guardá-lo num gerenciador de senhas
  ou gerar outro token.
* Nenhuma outra etapa depende de arquivo exclusivo do notebook.
