# ISO EXPERIMENTAL do Disco 1 (07/12/2026, noite)

Autorizada pelo Mike no item 5 do prompt "AUTORIZAÇÕES PÓS-CONFERÊNCIA"
(`../PROMPT_MIKE_07DEZ_AUTORIZACOES_POS_CONFERENCIA.txt`). **É só ISO de teste.** Não substitui a entrega e não aprova nada.

| item | valor |
|---|---|
| ISO experimental | `build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso`, md5 **1ea0b2ba2f9c3f636a0a50b812b26380** (recuperação em `build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez_recuperacao/`) |
| base intermediária (construtor) | `build/iso_teste/Oreimo_D1_exp_base_07dez.iso`, md5 24ca10d7… (reprodutível; mantida até o Mike decidir) |
| entrega (intocada) | `entrega/Oreimo_Disco1_PTBR.iso`, md5 53eab298… conferido antes e depois |
| manifesto | `../CANDIDATAS_D1_07DEZ/MANIFESTO_EXP_E5_D1_07DEZ.tsv` (sha256 c36f6494…): 22NOV_ap (intacto, sha256 293772fa…) + as 84 correções E5 (82 linhas trocadas + sg_new e CUT_PCUT03 novas) |
| A3 | oficial, sem alteração, pelo wrapper `../scripts/a3_exp_07dez.py` (manifesto experimental só em memória; `PADRAO` continua 22NOV_ap) |

## 1. Como foi feita (ordem pedida: construtor primeiro, depois a A3)
1. `construir.py` do D1 com as cenas oficiais do D1 (inalteradas, ST ok), `OREIMO_ANEL_LEGADO=1` (as 119 correções do anel não foram
   autorizadas) → base 24ca10d7. Log: `construir_base.log`; condições de antes: `ANTES_BUILD.txt`.
2. A3 com o manifesto experimental, `--disco 1 --hud --aplicar` (o `--hud` é o "CUIDADO!" V13 / vidas do HUD, correção técnica já
   aprovada que a entrega não tinha) → ISO EXP. Resumo: `a3_aplicacao/` — 343 linhas, 343 entram, 0 fora por estado,
   755 entradas do RES.DAT + 4 do first.dat, resultado OK.

Não entrou: nenhuma candidata não aprovada fora do lote E5 autorizado; nenhuma proposta editorial; as 119 correções do anel (AG14/D-D1),
os 11 A1, v6/CAND3, P11, Dicas e o AG20 continuam fora (só na conferência).

## 2. Comparação com a entrega (todas as diferenças)
Script: `../scripts/validar_iso_exp_d1_07dez.py` → `VALIDACAO_ISO_EXP_D1.tsv` / `.json`. Folha a folha (gz descomprimido):

| classe | folhas | explicação |
|---|---|---|
| GIM_MANIFESTO_APROVADO | 526 | texturas do 22NOV_ap aprovadas depois da entrega (lote "Pegou!" de 30/11, bd_pmenu v3 etc.) |
| GIM_E5_OK | 228 (84 recursos únicos) | correção E5: alfa e RGB visível idênticos ao PNG aprovado; só texels com alfa 0 mudam |
| OBJ_M7_CONHECIDO | 4 | BKIR_0107A, CKUR_0178A, EMAN_0015A, EMAN_0041A: correção M7 do construtor (janela de Record 1301, 17/11) |
| OUTRA_DIFERENTE | 4 | first.dat: ícones/fundo do save (ICON0, ICON1, PIC1, aprovados) e o `seekmap/res.map.gz` (índice do RES.DAT, muda com o tamanho) |
| OBJ_INESPERADO / GIM_E5_FALHA | 0 | — |

Fora do RES.DAT: ICON0/PIC1 da ISO (aprovados), FONTE.PGF (glifo Á, aprovado), envpsp.dat (2 bytes = patch `--hud`; o envpsp do
construtor é idêntico ao da entrega). EBOOT idêntico ao da entrega.

## 3. Testes
| teste | resultado | log |
|---|---|---|
| A3 (`testes_a3.py`) | 32/32 | `testes/testes_a3.log` |
| regressões gráficas (anel_continuo, faixa_branca, fundo_bordas, residuo_verde, acabamento_contorno) | 5/5 OK | `testes/teste_*.log` |
| roundtrip do D1 | 35/35 | `testes/roundtrip_disco1.log` |
| quebra | OK | `testes/teste_quebra.log` |
| área segura (teste novo, `testes/teste_area_segura_caixas.py --iso`) | ISO EXP D1: 300 cenas, 0 linhas acima de 484 u | `testes/teste_area_segura.log` (*) |
| reprodutibilidade | base e EXP reconstruídas do zero com md5 idênticos | `REPRODUTIBILIDADE_D1_EXP_07dez.txt` |
| `verificar_recursos_finais.py` (ISO EXP) | 14/17: G1 (árvore interna ≠ ISO base JP, igual à entrega), G3 (bd_zano 32×120 × JP 16×120: exceção documentada do HUD, igual ao D2), M1 (compara com o manifesto gravado da entrega: EBOOT, envpsp e bd_blno mudam por correções aprovadas) | `testes/vrf_iso_exp_d1.log` |
| o mesmo verificador na **entrega** (para comparar) | também 14/17: G1, C1 (BKIR_0107A bloco 1301, o caso do M7) e M1 | `testes/vrf_entrega_d1.log` |

(*) O mesmo log aponta 3 linhas largas na ISO EXP do **D2**: é o esperado, porque ela foi gerada antes da aplicação oficial do AG19.
Nas cenas oficiais o teste passa (as 4 linhas marginais do AG19b e as 2 de depuração do D1 aparecem como AVISO de exceção registrada).

## 4. No jogo
- **Software 1×** (s43/s44, `testes/visuais/etapaE_07dez/`): título, Extras, Álbum com 3 CGs desbloqueadas e o selo NOVO, Músicas
  (5 faixas na lista), Cenas, Fluxograma, Lista O.R.E. (vazia neste save), Carregar, Conexão de dados.
- **OpenGL 2×** (vídeo real, s45 EXP / s46 entrega / s47 JP; `jogo_hw2x/`): título com Extras selecionado, Extras, Álbum (2 telas) e
  CG em tela cheia. Medianas e diferenças: `jogo_hw2x/COMPARACAO_TELAS.tsv`, folha `jogo_hw2x/FOLHA_JP_ENTREGA_EXP_hw2x.png`,
  zoom `jogo_hw2x/ZOOM_NOVO_ICONES_ROTULOS_hw2x.png`.
  - Selo NOVO: EXP = entrega (diferença máx. 3 de 255 num selo; nos outros, 0). Nenhuma franja nova.
  - As diferenças EXP × entrega no título e no Extras vêm das texturas do 22NOV_ap aprovadas depois da entrega (rótulos do título,
    cabeçalho romanizado e legendas dos ícones), não do E5.
  - CG: 15/22 px de diferença leve (máx. 30), compressão do vídeo.
- **Ainda não visto no jogo no D1:** cut-ins "Pegou!", balões TK, "Início da Conversa a Dois" (CUT_PCUT03), sg_page, bd_smenu,
  os_icon. O D1 não tem o O.R.E. no prólogo e o minijogo não aparece no Extras deste save, então esses recursos pedem ISOs de inspeção
  de cenas específicas (cena com obtenção de palavra-chave e cena com réplica), descartáveis como as do AG19. É o próximo passo.
  - Mapeamento feito no OBJ JP do D1 (só leitura): o bloco **1000** exibe o cut-in (parâmetro = índice: 0–63 = CUT_ORN01–64,
    66/67 = abertura/fecho das cenas `*_T` de Conversa a Dois) e o bloco 1300 registra a palavra. O prólogo `AKYO_0000A` só tem
    1300 (palavras registradas sem cut-in), por isso não há "Pegou!" no começo do D1.
  - Cenas indicadas: `AKYO_0030A` bloco 96 = "Pegou!" do ORN01 (no lote E5), logo depois da narração @93 ("Essas duas, que
    normalmente não se dão bem…"); `AKYO_0020T` bloco 31 = cut-in de abertura da Conversa a Dois (índice 66; provável CUT_PCUT03),
    antes da 1ª fala, e o balão TKA0020A (lote E5) é dessa cena.
  - Cuidado: o cut-in e os balões ficam na pasta da cena. A ISO de inspeção tem de levar a pasta inteira
    (`ferramentas/iso_gravacao_jp.py CENA <iso> --base <saída do construir>`), e a A3 tem de passar por cima dela (EXP × 22NOV_ap),
    com o JP pelo mesmo script sem `--base`. São 3 ISOs de ~1,5 GB cada, uma por vez, apagadas depois.

## 5. Estado
EXPERIMENTAL. Nada aprovado automaticamente; a conferência do E5 (item 1 da conferência) continua com o Mike. A ISO não é entrega
e não deve ser publicada.

## 6. Nota de 14/12/2026
- **Esta ISO EXP é byte a byte igual à nova entrega do D1** (`entrega/Oreimo_Disco1_PTBR.iso`, md5 1ea0b2ba), promovida por D-D1
  com autorização do Mike (`../DD1_RECONSTRUCAO_D1_14DEZ/LEIA-ME.md`). Ela fica porque os registros das partidas, a cobertura e os
  checkpoints apontam para este caminho.
- A base intermediária `Oreimo_D1_exp_base_07dez.iso` (md5 24ca10d7…) foi apagada em 14/12 (G18dez), depois de 3 reproduções
  idênticas.
  - Para refazê-la: `OREIMO_ANEL_LEGADO=1 python3 ferramentas/construir.py --disco 1 --base-jp --dir-saida <dir> --saida <iso>`.
  - O campo `iso_base` da pasta `_recuperacao` aponta para ela.
