# A3: ferramenta de sobreposição (imagens, interface e fonte), 21–22/11

## O que já foi testado e o que não foi (22/11)

| Etapa | Estado |
|---|---|
| **Simulação** (montagem em memória de RES.DAT, first.dat, seekmap e envpsp; nenhuma ISO) | FEITA: T1–T7 em `execucoes/` |
| **Testes unitários** (`testes_a3.py`) | **20/20**: os 15 originais preservados (o N8 agora fixa o manifesto de 21/11, que é o caso que ele testa) + 5 novos |
| **Conversão dos recursos** (PNG → GIM no formato JP, ciclo 0 px, dimensões, alfa) | FEITA em memória para todas as linhas do manifesto (aprovadas e, só como teste, as pendentes) |
| **Gravação real** de uma ISO | NÃO FEITA: só numa ISO descartável em `build/iso_teste/`, com autorização |
| **Recuperação real** (`--restaurar`) | NÃO FEITA: idem; até aqui, só o teste em memória (a recuperação reconstrói a base byte a byte) |

**A A3 não está validada definitivamente** enquanto a gravação e a recuperação reais não forem testadas.

### 22/11

* **Manifesto padrão:** `MANIFESTO_IMAGENS_FINAIS_22NOV.tsv` (sha256 40889531…), com o ICON0 do D1 em INSDIR e o PIC1 nos 2 destinos. O de 21/11 continua selecionável com `--manifesto 21NOV`.
* **Destinos-irmãos:** se o mesmo arquivo da base está em 2 lugares e uma 2ª linha do manifesto cobre o outro com a MESMA candidata e o mesmo estado, a ferramenta aceita. Se a candidata ou o estado diferem, ela aborta (teste I5).
* **Transparência:**
  - o método de 13/11 (`auditar_silhuetas.py`) foi refeito sobre as candidatas atuais: `AUDITORIA_GRAFICA_COMPLETA_21NOV/scripts/alfa_fora_do_texto.py`;
  - silhueta e fundo fora da zona do texto: 0–10 px de borda na quase totalidade;
  - exceções conferidas à vista (`folhas/transparencia/_CONFERIR_*.png`): o brilho difuso da marca-d'água aprovada de ORN102/103 e pontos de paleta;
  - nenhum dano a fundo, silhueta ou região externa;
  - as mudanças de cor fora do texto são o degradê aprovado (balões, "Pegou!") e a requantização P8 (sem perda visível; a entrega de 01/11 tem o mesmo comportamento).
* **first.dat › save/*.PNG** (ícones e fundo dos dados salvos): a ferramenta ainda NÃO troca PNG dentro do first.dat, só GIM. É preciso acrescentar isso se o Mike decidir localizar esses ícones (pendências N3–N7).


**Estado:** desenvolvida e testada de forma isolada. Nenhuma ISO foi gravada, e a ferramenta **não foi aplicada**.
Pela decisão do Mike, ela só será aplicada depois que as imagens pendentes forem resolvidas.

- Script: `sobrepor_manifesto.py`
- Testes: `testes_a3.py` (15/15 OK)
- Execuções: `execucoes/`, com `resumo.json`, `substituicoes.tsv`, `entradas_resdat_first.tsv` e `fora_por_estado.tsv`.

## O que a ferramenta faz

A ferramenta lê o `MANIFESTO_IMAGENS_FINAIS_21NOV.tsv` e confere o sha256 dele (`2173fd53…`). Depois substitui, numa ISO-base, os recursos que ele lista.

| Forma no manifesto | Destino na ISO | Como |
|---|---|---|
| `X.gim`, `pasta/X.gim`, `X.gim.gz`, `a / b`, `a + b` | `/PSP_GAME/INSDIR/RES.DAT` | PNG → GIM no formato da textura **JP**, em todas as entradas da chave (global + cópias por cena; `.gz` recomprimido); o seekmap do `first.dat` é regenerado |
| `first.dat:logo/tt_cesa.gim` | `/PSP_GAME/USRDIR/first.dat` | mesma codificação; resultado conferido contra `first_raiz.trocar_first` |
| `ISO:PSP_GAME/<arq>.PNG` | arquivo da raiz | arquivo inteiro; tamanho em pixels e destino conferidos contra os originais JP |
| `FONTE.PGF (glifo Á)` | `/PSP_GAME/INSDIR/FONTE.PGF` | arquivo inteiro, com o mesmo tamanho em bytes |
| `--hud` (interface) | `/PSP_GAME/USRDIR/envpsp.dat` | registros das vidas e do contador azul (`PATCHES_BINARIOS.tsv`); o padrão tem de aparecer 1 vez |

### Conferências

Qualquer falha **aborta**. Na simulação, a ferramenta lista todas as falhas e sai com código 2.

- **Disco:** DISC_ID do `PARAM.SFO` e serial do `UMD_DATA.BIN` da ISO-base. D1 = NPJH50568, D2 = NPJH50569. A extração JP usada também tem de ser do disco certo.
- **Candidato:**
  - o arquivo existe, com md5 e sha256 iguais aos do manifesto;
  - `caminho_completo` termina em `candidata_escolhida`;
  - o arquivo fica dentro do projeto.
- **Estado de aprovação:**
  - Não entram os itens da lista de pendentes de 21/11 nem as linhas cujo texto diz CANDIDATA, aguarda, conferir, pendente ou derivado.
  - `--incluir-pendentes` só serve para conferência técnica. Com `--aplicar`, ele exige "TESTE" no nome da saída.
- **Ambiguidade:** a mesma chave em duas linhas aborta.
- **Textura:**
  - o original existe no RES.DAT/first.dat **JP**;
  - as dimensões são iguais às do JP;
  - a codificação não precisa quantizar;
  - o ciclo PNG → GIM → PNG dá **0 px visíveis** diferentes.
- **Única exceção de dimensão:** `bd_zano.gim`, 16×120 → 32×120 (`envpsp_hud_vidas_v13.md`). Ela só vale com `--hud`; sem o patch do registro, a ferramenta aborta.
- **Destino:**
  - cada chave encontra pelo menos 1 entrada na ISO-base;
  - a lista de entradas do GPDA não muda;
  - **nenhuma entrada não pedida muda** (todas as folhas são comparadas byte a byte).
- **Raiz da ISO:**
  - o candidato tem de partir do original JP do caminho indicado; se parecer mais com o arquivo de outro caminho, a ferramenta aborta com "DESTINO DIVERGENTE";
  - se o mesmo arquivo existir em dois lugares, a ferramenta aborta e pede a decisão.
- **Recuperação:** em memória, devolver os bytes antigos às entradas trocadas tem de reconstruir a base **byte a byte**.
- **Saída (`--aplicar`):**
  - só em `build/iso_teste/`, sempre num arquivo novo;
  - nunca em `entrega/`, nunca nas pastas das ISOs originais, nunca sobre a ISO-base;
  - confere o espaço livre antes de gravar;
  - grava a pasta `<saida>_recuperacao/` (entradas antigas e `indice.json`) e relê cada arquivo gravado.
- **`--restaurar DIR --iso X --saida Y`:**
  - reconstrói a versão anterior a partir dessa pasta;
  - antes, confere que a ISO é exatamente a que a recuperação conhece;
  - depois, confere o hash de cada arquivo reconstruído.

### Alfa

O **formato** é preservado: GIM do mesmo tipo da textura JP (P8 com paleta e alfa).

O **conteúdo** do alfa difere do JP em todas as texturas cujo texto mudou de forma: balões, cut-ins e títulos (160 no D2 e 320 no D1). Isso é esperado, porque o texto PT tem outro contorno. A ferramenta registra essa diferença (`alfa_igual_jp`), mas não bloqueia por ela.

## Execuções de 21/11

Todas foram só leitura das ISOs.

| Execução | Base | Linhas que entram | Chaves | Entradas RES.DAT | Resultado |
|---|---|---|---|---|---|
| T1 CG301A–CG311A | F14 (D2) | 11 | 11 | 11 | **OK** |
| T2 D2, aprovados + HUD | F14 | 179 de 214 | 181 | 308 | **OK** |
| T3 D1, aprovados + HUD | entrega (md5 53eab298, intacta) | 325 de 333 | 327 | 677 | **para no ICON0**: destino divergente |
| T4 D2 + pendentes (só técnico) | F14 | 214 | 217 | 351 + first.dat 1 | para no **PIC1** (destino duplo) |
| T5 D1 + pendentes (só técnico) | entrega | 333 | 335 | 682 + first.dat 1 | **PIC1** e **ICON0** |

- Na T3, 2 das 677 entradas já eram iguais na entrega.
- Fora as questões de destino, **todos os arquivos pendentes passam nas conferências técnicas**: dimensões, codificação, ciclo 0 px e entradas existentes.
- A FONTE.PGF do Á difere da base em 67 bytes.
- O `tt_cesa` dá o mesmo resultado que o mecanismo oficial (`first_raiz`).
- O HUD foi encontrado 1 vez: no D1 em 0x1a03d, no D2 em 0x1b5ef.

## Decisões técnicas que a ferramenta expôs

Estão acrescentadas a `IMAGENS_PENDENTES_21NOV.tsv`.

1. **ICON0 (D1):** o PNG aprovado parte de `/PSP_GAME/INSDIR/ICON0.PNG`; difere dele só na faixa da legenda (1.266 px, y 62–77). O manifesto indica `/PSP_GAME/ICON0.PNG`, do qual o PNG difere em 6.331 px. O destino certo parece ser **INSDIR**, e corrigir o manifesto depende de autorização.
2. **PIC1 (D1 e D2):** o arquivo existe idêntico em `/PSP_GAME/PIC1.PNG` e em `/PSP_GAME/INSDIR/PIC1.PNG`, mas o manifesto cobre só o primeiro. Recomendação: trocar os dois.
3. **CUT_ORN102/103/120/149 (D2):** ficaram fora da lista dos 19, mas o texto do manifesto diz "derivado"/"conferir". Por isso estão fora por estado; podem ser formalizados junto com os ícones pequenos.
4. **bd_thelp01 (D1/D2):** está na lista de pendentes, mas **não tem linha no manifesto**, porque o PT atual vem do construtor. Se a versão corrigida de 20/11 for escolhida, é preciso acrescentá-la ao manifesto.
5. **D2 et_bg (17/11):** cópia do lettering EN. Falta decidir se fica ou se recebe o lettering aprovado.

## O que não foi testado

- A gravação real de uma ISO (`--aplicar`) e o `--restaurar` de ponta a ponta não foram executados, porque estão proibidos builds e ISOs por enquanto.
- O que foi testado é a lógica: em memória, a montagem do RES.DAT e do first.dat, o seekmap e a recuperação byte a byte.
- A gravação usa o mesmo `iso_grow.write_files_into_iso` das ISOs de teste anteriores.

## 22/11 — pendência confirmada (ícones encerrados)
Os ícones finais de salvamento/instalação aprovados em 22/11 incluem destinos DENTRO do first.dat (save/ICON0.PNG, save/ICON1.PNG) e o PIC1 tem um 3º destino (save/PIC1.PNG). A A3 ainda NÃO substitui PNG do first.dat: é preciso implementar esse suporte (com testes) antes da integração. Nada foi executado.

## 22/11 — suporte a PNG dentro do first.dat (desenvolvido e testado SÓ em simulação; autorização do Mike)

Recurso no manifesto: `first.dat:save/ICON0.PNG`, `first.dat:save/ICON1.PNG`, `first.dat:save/PIC1.PNG` (tipo `first_png`).
* a entrada é localizada pelo **caminho exato** (tem de existir 1 vez na ISO-base) e tem de ser PNG no first.dat JP;
* o candidato é conferido (md5 + sha256 do manifesto, PNG válido, dimensões = JP) e entra **inteiro, sem recodificar**;
* destino: acusa DESTINO DIVERGENTE se outro PNG JP do first.dat for claramente mais próximo (margem 5 %, porque save/ICON0 e
  save/ICON1 do JP só diferem na legenda); regras exatas: o **irmão na raiz da ISO** com o mesmo PNG JP byte a byte
  (save/ICON1 = INSDIR/ICON0; save/PIC1 = PIC1) tem de receber a MESMA candidata com o mesmo estado (nos dois sentidos);
  dois PNG JP diferentes não podem receber o mesmo candidato; irmão fora do filtro `--recursos` é recusado;
* depois da reconstrução: lista de entradas igual, nenhuma outra entrada mudou, **releitura** devolve exatamente o candidato
  (PNG decodifica nas dimensões do JP), e a **recuperação** reconstrói o first.dat anterior byte a byte;
* `first.dat:save/PIC1.PNG` está na lista de pendentes: só entra depois da aprovação do PIC1 completo.

Manifesto padrão passou a ser o **22NOV_c** (sha256 808b874c…; 22NOV_b e anteriores continuam selecionáveis com `--manifesto`).
Testes: N11–N18 e P7/P8 acrescentados (testes_a3.py); simulações T8_D1/T8_D2 em `execucoes/`. Nenhuma ISO foi gravada.

## 22/11 (2) — PIC1 aprovado; manifesto padrão 22NOV_d
O PIC1 completo foi aprovado pelo Mike: `ISO:PSP_GAME/PIC1.PNG`, `ISO:PSP_GAME/INSDIR/PIC1.PNG` e `first.dat:save/PIC1.PNG` recebem o
MESMO arquivo (JP idênticos byte a byte). O PIC1 saiu da lista de pendentes; manifesto padrão = **22NOV_d** (sha256 88fc7146…).
Testes: N17 passou a ser "save/PIC1 com candidata diferente → destino-irmão"; P9/P10 = os 3 destinos do PIC1 em simulação.

## 22/11 (3) — manifesto 22NOV_e (correção administrativa)
= 22NOV_d com o texto de `aprovacao_visual` da linha 520 (D2 et_bg.gim.gz) corrigido (era a cópia do D1). Seleção, estados e hashes idênticos ao d (conferido nos 2 discos). Padrão da A3 = 22NOV_e (sha256 6acc336f…).


## 22/11 (5ª rodada) — manifesto padrão = 22NOV_f
`MANIFESTOS` ganhou "22NOV_f" (sha256 1d8c4218105756e6020e08392b71d8149d9279b751420c87c9ced2d083d6070a) e `PADRAO = "22NOV_f"` (= 22NOV_e + 8 linhas dos ícones 144×80 com o círculo "Disc" original). Backup: `execucoes/sobrepor_manifesto_ANTES_22NOV_f.py.txt`. testes_a3.py: 32/32. Simulações: `execucoes/simulacao_icones_D{1,2}_22NOV_f.json/` (resultado OK).

## 29/11 — manifesto padrão = 22NOV_g
`MANIFESTOS` ganhou "22NOV_g" (sha256 ffd6aaacce39482583ebe67ed3c4388d219ea237af16692e0a47b418e90375ae) e `PADRAO = "22NOV_g"` (= 22NOV_f + estado do et_bg D1 corrigido para APROVADO; imagem e hashes iguais). `PENDENTES_LISTA` perdeu `("1", "et_bg.gim.gz")`; o et_bg do D2 segue pendente. Backup: `execucoes/sobrepor_manifesto_ANTES_22NOV_g.py.txt`. testes_a3.py: 32/32. Simulação `execucoes/simulacao_et_bg_D1_22NOV_{f,g}.json/.log` (f: fora_por_estado 1; g: 1 entrada RES.DAT, OK). Nenhuma ISO gravada.

## 29/11 (4ª rodada) — manifesto padrão = 22NOV_h
`MANIFESTOS` ganhou "22NOV_h" (sha256 42e4c48afb7c27816c0f2ecb6ca5e4b96c49d15031cac71095e9003da47a435d) e `PADRAO = "22NOV_h"` (= 22NOV_g + 1 linha: D2 image_main/ORN199.gim, 'CUIDADO!' reusado do D1 ORN99). Backup `execucoes/sobrepor_manifesto_ANTES_22NOV_h.py.txt`. testes_a3.py: 32/32. Simulação `execucoes/simulacao_ORN199_D2_22NOV_h.json/.log` (F14): 1 entrada RES.DAT, OK; GIM gerado = GIM aprovado do D1 (sha256 fb32813b…). Nenhuma ISO gravada.

## 29/11 (5ª rodada) — manifesto padrão = 22NOV_i
O reuso do D1 no ORN199 (linha do 22NOV_h) foi REJEITADO pelo Mike → 22NOV_h NÃO deve ser usado. `MANIFESTOS` ganhou "22NOV_i" (sha256 74df6f08697d711291c563cd5d3252aac276ccbdb8067b4f25a26bffdad51f05; = h com a linha do ORN199 apontando para a candidata v2, PENDENTE) e `PADRAO = "22NOV_i"`. Backup `execucoes/sobrepor_manifesto_ANTES_22NOV_i.py.txt`. testes_a3.py: 32/32. Simulação `execucoes/simulacao_ORN199_D2_22NOV_i.json` (fora por estado) e `_SO_TECNICO.json` (--incluir-pendentes: ciclo 0 px, OK). Nenhuma ISO gravada.

## 29/11 (V13 aprovada) — manifesto padrão = 22NOV_j
`MANIFESTOS` ganhou "22NOV_j" (sha256 ddf103237823e34f939f6abaf63eabf9bb4b174e0fff33db39657b05a1b3a507) e `PADRAO = "22NOV_j"` (= i + ORN199 D2 → V13 APROVADA + D1 ORN99 com a mesma V13). Backup `execucoes/sobrepor_manifesto_ANTES_22NOV_j.py.txt`. testes_a3.py: 32/32. Simulações `execucoes/simulacao_ORN99_D1_22NOV_j.*` (ENT) e `simulacao_ORN199_D2_22NOV_j.*` (F14): OK, mesmo GIM nos dois discos (sha256 3c1c4d08…). Nenhuma ISO gravada.

### 30/11 — manifesto 22NOV_k
`MANIFESTOS` ganhou "22NOV_k" (sha256 177259857186ef405e02b7676120c91373a4e64d4e473ce18cefd7e8ae7627b1) e `PADRAO = "22NOV_k"` (= j + et_bg D1, et_bg D2 e et_bg2 D2 APROVADOS, série `*_acabamentoEN_halo_sombra_aa_30nov.png`). `PENDENTES_LISTA` perdeu (2, et_bg.gim.gz) e (2, et_bg2.gim.gz). Backup `execucoes/sobrepor_manifesto_ANTES_22NOV_k.py.txt`. testes_a3.py: 32/32 (`execucoes/testes_a3_22NOV_k.log`). Simulações `execucoes/simulacao_ETBG_D1_22NOV_k*` (base: ISO entregue, só leitura; md5 53eab298… conferido depois) e `execucoes/simulacao_ETBG_D2_22NOV_k*` (F14): OK, 3 texturas PRONTO, alfa = JP, ciclo 0. Nenhuma ISO gravada.

### 30/11 — manifesto 22NOV_l ('Pegou!' encerrado)
`MANIFESTOS` ganhou "22NOV_l" (sha256 827b374a487ea9267be1cce100a5ab0c8f8a1faf6955cdc4a54575b1070d3dca) e `PADRAO = "22NOV_l"` (= k + 'Pegou!' lote final: D1 63 + D2 45 APROVADOS; 9 Records CUT_ORN com o arquivo final e o estado do ícone, seguem fora por estado; CUT_ORN47 intocado; CUT_ORN100/101 corrigidos para PENDENTES). `PENDENTES_LISTA` ganhou (2, CUT_ORN100.gim) e (2, CUT_ORN101.gim). Backup `execucoes/sobrepor_manifesto_ANTES_22NOV_l.py.txt`. testes_a3.py: 32/32 (`execucoes/testes_a3_22NOV_l.log`). Simulações `execucoes/simulacao_PEGOU_D1_22NOV_l*` (ENT, só leitura; 63 texturas → 129 entradas; md5 53eab298… conferido depois), `simulacao_PEGOU_D2_22NOV_l*` (F14; 45 → 90), `simulacao_PEGOU_D2_22NOV_l_COM_RECORDS_SO_TESTE*` (`--incluir-pendentes`, só teste; 54 → 108) e `simulacao_CUT_ORN100_101_D2_22NOV_l*` (0 entram). 237 destinos, sem duplicatas. Nenhuma ISO gravada.

### 30/11 — manifesto 22NOV_m (SIM/NÃO encerrado)
`MANIFESTOS` ganhou "22NOV_m" (sha256 52f3a9075204260d807b52312c5e986a3999510ac8ed9aaf30df0960db04b1d9) e `PADRAO = "22NOV_m"` (= l + image_ornament/ORN100, image_main/ORN100, image_ornament/ORN101, image_main/ORN101 novos e CUT_ORN100/101 aprovados). `PENDENTES_LISTA` perdeu (2, CUT_ORN100.gim) e (2, CUT_ORN101.gim). Backup `execucoes/sobrepor_manifesto_ANTES_22NOV_m.py.txt`. testes_a3.py: 32/32 (`execucoes/testes_a3_22NOV_m.log`). Simulação `execucoes/simulacao_SIMNAO_D2_22NOV_m*` (F14, só leitura): 6 linhas PRONTO, 8 entradas no RES.DAT, ciclo 0 px. Nenhuma ISO gravada.

### 30/11 — manifesto 22NOV_n (PIC1 V2)
`MANIFESTOS` ganhou "22NOV_n" (sha256 81c542f4a46c921579509c311f194c48f59915cfc9010c3583d6361dec4a41a9) e `PADRAO = "22NOV_n"` (= m + PIC1 'Disco' V2 nos 6 destinos). Backup `execucoes/sobrepor_manifesto_ANTES_22NOV_n.py.txt`. testes_a3.py: 32/32 (`execucoes/testes_a3_22NOV_n.log`). Simulações `execucoes/simulacao_PIC1_V2_D{1,2}_22NOV_n*` (D1: ISO entregue; D2: F14; só leitura): 3 destinos PRONTO por disco. Nenhuma ISO gravada.

### 30/11 — manifesto 22NOV_o (selos V5b)
`MANIFESTOS` ganhou "22NOV_o" (sha256 60a34a7128fd770c45e0162a83287f5716e4620a03745cfd266637b639168ff6) e `PADRAO = "22NOV_o"` (= n + selos sg_title_disc V5b). Backup `execucoes/sobrepor_manifesto_ANTES_22NOV_o.py.txt`. testes_a3.py: 32/32 (`execucoes/testes_a3_22NOV_o.log`). Simulações `execucoes/simulacao_SELO_V5b_D{1,2}_22NOV_o*` (só leitura): 1 entrada PRONTO por disco. Nenhuma ISO gravada.

### 30/11 — manifesto 22NOV_p (base do olho do 'e' + ORN123)
`MANIFESTOS` ganhou "22NOV_p" (sha256 01002ab61a2828d345832c4d651007f66c443c424eda11c05bcc6ae95aaebd9c) e `PADRAO = "22NOV_p"`. `PENDENTES_LISTA` perdeu image_ornament/ORN123, image_main/ORN123 e CUT_ORN123. Backup `execucoes/sobrepor_manifesto_ANTES_22NOV_p.py.txt`. testes_a3.py 32/32 (`execucoes/testes_a3_22NOV_p.log`). Simulações `execucoes/simulacao_PEGOU_BASE_OLHO_D{1,2}_22NOV_p*`: D1 64 linhas/131 entradas; D2 50/98 (8 Records pendentes fora por estado). Nenhuma ISO gravada.

### 30/11 — manifestos 22NOV_q (NÃO usar) e 22NOV_r (ORN124)
"22NOV_q" (sha256 203c9a2867813d5bdc574f06c8a072c649f222ee40c50e8c2fe06e3a9a39bbe6) e "22NOV_r" (sha256 0bce1fc43856b163bd05399dbbfc265ccdc8a17e9381f4c068f4c04b0ae7a836) em `MANIFESTOS`; `PADRAO = "22NOV_r"`. O q deixava o image_main/ORN124 pendente pelo texto ('derivado'); o r corrige. `PENDENTES_LISTA` perdeu os 3 arquivos do ORN124. Ferramenta nova `sincronizar_manifesto.py` (backup automático em execucoes/). testes 32/32 (`execucoes/testes_a3_22NOV_r.log`); simulação `execucoes/simulacao_ORN124_D2_22NOV_r*`: 3 PRONTO, 4 entradas. Nenhuma ISO gravada.

### 30/11 — manifesto 22NOV_s (ORN146)
"22NOV_s" (sha256 fcaa44cf9f51e15ba91dbefd69ab6cf97b867e0624174fb7f016bbe1e2d3be16) em `MANIFESTOS`; `PADRAO = "22NOV_s"`; ORN146 fora da `PENDENTES_LISTA`. testes 32/32 (`execucoes/testes_a3_22NOV_s.log`); simulação `execucoes/simulacao_ORN146_D2_22NOV_s*`: 3 PRONTO, 4 entradas. Nenhuma ISO gravada.

### 30/11 — manifesto 22NOV_t (ORN155)
"22NOV_t" (sha256 bc4586c56118f3e175171967326dff6e9fec15fbcea2f4b2fa4e9b55372723ee) em `MANIFESTOS`; `PADRAO = "22NOV_t"`; ORN155 fora da `PENDENTES_LISTA`. testes 32/32 (`execucoes/testes_a3_22NOV_t.log`); simulação `execucoes/simulacao_ORN155_D2_22NOV_t*`: 3 PRONTO, 4 entradas. Nenhuma ISO gravada.

### 30/11 — manifesto 22NOV_u (CG201C ('Gya—' do Mike))
"22NOV_u" (sha256 eedd7ee5d5054b3caeac26157e9d59af78a644161447165cfb56582bf86a1283); `PADRAO = "22NOV_u"`. testes 32/32 na 2ª rodada (`execucoes/testes_a3_22NOV_u_b.log`); a 1ª rodada (`testes_a3_22NOV_u.log`) deu 31/32: o teste N9 usava o CG201C como exemplo de pendente — premissa desatualizada com a aprovação; N9 passou a usar o KIFK_0028TD (backup `execucoes/testes_a3_ANTES_N9_KIFK.py.txt`); simulação execucoes/simulacao_CG201C_D2_22NOV_u*: 1 PRONTO, 1 entrada; F14 intacta. Nenhuma ISO gravada.

### 30/11 — manifesto 22NOV_v (KIFK_0028TD + contorno dos balões D2)
"22NOV_v" (sha256 a0cbffb07affd9f25dcbaeec532cd20661a27d4e1e4eebf7b634aeccf1379ade); `PADRAO = "22NOV_v"`. testes 32/32; simulação D2 42 balões OK (execucoes/simulacao_contorno_baloes_D2_22NOV_v). Nenhuma ISO gravada.
Detalhe 22NOV_v: além do KIFK_0028TD, 41 balões D2 JÁ APROVADOS (grupo E) trocaram de arquivo para IF/candidatas/contorno_baloes_30nov/d2/ (contorno completo; estado de aprovação preservado; md5 anterior na observação). Gerado por IF/scripts/manifesto_contorno_baloes_22nov_v.py (não pelo manifesto_aprovar_recursos.py). NÃO formalizados: 5 reservados corrigidos (CKUR_0016TA/TC, FAYA_0005TC, GSEN_0001TC, GSEN_0005TA — candidatas) e 119 correções do D1 (IF/candidatas/contorno_baloes_30nov/d1/, separadas, sem integrar). Cadeia: ferramentas/tukkomi.py anel_verde() passa o anel por cima da sombra dos espinhos (OREIMO_ANEL_LEGADO=1 reproduz a saída antiga byte a byte; backup em IF/candidatas/contorno_baloes_30nov/tukkomi_ANTES_anel_sobre_sombra_30nov.py.txt); validação em 10 balões: interrupções 2–13 px → 0. Teste N9 da A3 → ^image_main/ORN126.

### 30/11 — manifesto 22NOV_w (tt_cesa (D1 e D2))
"22NOV_w" (sha256 6f25a89f13d4ae78644740ac1590c94adf12265d5cceceb3a361373a099cb4e1); `PADRAO = "22NOV_w"`. testes 32/32; simulações D1 (ISO entregue) e D2 (F14) OK (execucoes/simulacao_tt_cesa_D{1,2}_22NOV_w). Nenhuma ISO gravada.

### 01/12 — manifesto 22NOV_x (fl_info2 (D2, sem halo))
"22NOV_x" (sha256 718cba087a4d54d651f6318d79b61fd1a5bd6276476d7fecbe6fd328f2766520); `PADRAO = "22NOV_x"`. testes 32/32; simulação D2 OK (1 recurso, 2 entradas RES.DAT, ISO F14; nenhuma ISO gravada). Nenhuma ISO gravada.
* 1ª rodada dos testes/simulação do 22NOV_x não chegou a executar (caminho do Python errado, código 127): logs preservados como `execucoes/*_22NOV_x_FALHA_caminho_python.log`; a 2ª rodada é a válida.

### 01/12 — manifesto 22NOV_y (fl_info (D2, sem halo; tipografia atual))
"22NOV_y" (sha256 13a0a4dd0c06765ff6f3aecf56cbdb7fae4165b5215ea06585b5d8ac1938b16f); `PADRAO = "22NOV_y"`. testes 32/32; simulação D2 OK (fl_info + fl_info2: 2 linhas, 4 entradas RES.DAT, ciclo GIM 0 px; ISO F14; nenhuma ISO gravada). Nenhuma ISO gravada.
* 22NOV_y acrescenta a LINHA 522 (D2 fl_info, antes fora do manifesto; script `IF/scripts/manifesto_fl_info_22nov_y.py`); as linhas seguintes deslocam 1 posição em relação ao 22NOV_x.

### 01/12 — manifesto 22NOV_z (bd_tbg (D2, subtítulo V3))
"22NOV_z" (sha256 f049b264b12831dd6ae99dd14e6b402a4a2a89e233af0a6d624ffe856b9201f2); `PADRAO = "22NOV_z"`. testes 32/32; simulação D2 OK (1 linha, 1 entrada RES.DAT, ciclo GIM 0 px; ISO F14; nenhuma ISO gravada). Nenhuma ISO gravada.
* 22NOV_z acrescenta a LINHA 352 (D2 bd_tbg V3; script `IF/scripts/manifesto_bd_tbg_22nov_z.py`); as linhas seguintes deslocam 1 posição em relação ao 22NOV_y. bd_tbg ENCERRADO (V1/V2 só histórico).

### 01/12 — manifesto 22NOV_aa (Letreiros de missão (D1 V3b, D2 V2))
"22NOV_aa" (sha256 2ae654e2ad35d5c825106b71cfe4bfc57f62e67d72ec70aabe9140d5437e8a1b); `PADRAO = "22NOV_aa"`. testes 32/32; simulações D1 (ISO entregue) e D2 (F14) OK: 4 + 4 entradas RES.DAT, ciclo GIM 0 px; nenhuma ISO gravada. Nenhuma ISO gravada.

### 01/12 — estado no encerramento da sessão
* Manifesto padrão **22NOV_aa** (sha256 2ae654e2ad35d5c825106b71cfe4bfc57f62e67d72ec70aabe9140d5437e8a1b); testes 32/32 (`execucoes/testes_a3_22NOV_aa.log`).
* `PENDENTES_LISTA` efetiva (conferida): glifo Á (`FONTE.PGF (glifo Á)`, D1 e D2); D2 ORN126 ×3 (image_ornament, image_main, CUT); D2 pequenos
  image_main/ORN102, 103, 120, 149. Pendentes também pelo texto do manifesto (12 linhas): as mesmas + CUT_ORN102/103/120/149 (os 8 derivados).
  bd_thelp01 e os 9 balões reservados não têm linha no manifesto.
* Teste N9 usa o ORN126 como exemplo pendente; ao aprovar o ORN126, trocar o exemplo (com backup).
* Teste real de gravação/recuperação em ISO descartável: NÃO feito (exige autorização).

### 01/12 — manifesto 22NOV_ab (Glifo Á (FONTE.PGF, agudo 2 px; D1 e D2))
"22NOV_ab" (sha256 9a2f4e4444bd38816a8bb9063c28617c0423dadb26b2c17ea98f18f2b48b8091); `PADRAO = "22NOV_ab"`. testes 32/32; simulações D1 (ISO entregue) e D2 (F14) OK: só FONTE.PGF, 67 bytes; nenhuma ISO gravada. Nenhuma ISO gravada.

### 01/12 — manifesto 22NOV_ac (CKUR_0016TA V2 + anel contínuo em 9 balões D2 aprovados)
"22NOV_ac" (sha256 dcd1618a5f7e25036dfca8435beca82851686fe857ba4df5333df7738d648ad9); `PADRAO = "22NOV_ac"`. testes 32/32 + teste_anel_continuo 4/4; simulação D2 (F14) OK: 10 balões, nenhuma ISO gravada; D1 sem mudança. Nenhuma ISO gravada.

### 01/12 — manifesto 22NOV_ad (CKUR_0016TB V2 (acabamento branco))
"22NOV_ad" (sha256 4f20b831b45be79fd737f6ee4f62aa6cb5af351227cee7574fdacdf43015a654); `PADRAO = "22NOV_ad"`. testes 32/32 + teste_anel_continuo OK + teste_faixa_branca OK; simulação D2 (F14) OK: CKUR_0016TB; nenhuma ISO gravada. Nenhuma ISO gravada.

### 01/12 — manifesto 22NOV_ae (Faixa branca corrigida (81 balões D2 aprovados))
"22NOV_ae" (sha256 c721447038ba3d76fcea3ad24eb2113a6479cdb5e22b3ddddd781017fd4e898e); `PADRAO = "22NOV_ae"`. testes 32/32 + teste_anel_continuo OK + teste_faixa_branca OK; simulação D2 (F14) OK: 81 balões; nenhuma ISO gravada; D1 sem mudança. Nenhuma ISO gravada.

### 01/12 — manifesto 22NOV_af (CKUR_0016TC V3)
"22NOV_af" (sha256 83a08cd650551758c43bc2eb9f9c2e4e712db81e04f062e55c7043ae3eb5cb33); `PADRAO = "22NOV_af"`. testes 32/32 + teste_anel_continuo OK + teste_faixa_branca OK; simulação D2 (F14) OK: CKUR_0016TC; nenhuma ISO gravada. Nenhuma ISO gravada.

### 01/12 — manifesto 22NOV_ag (Degradê do fundo (56 balões D2) + CKUR_0020TB V3)
"22NOV_ag" (sha256 5ab1ee7aa5b92d90a5db1add86374fb9c62388063d5093c85752bd21ab90b9b0); `PADRAO = "22NOV_ag"`. testes 32/32 + teste_anel_continuo, teste_faixa_branca, teste_fundo_bordas OK; simulação D2 (F14) OK: 57 balões; nenhuma ISO gravada; D1 sem mudança. Nenhuma ISO gravada.

### 01/12 — manifesto 22NOV_ah (CKUR_0020TC V3)
"22NOV_ah" (sha256 7d8a61d077c2dc68d4dc424476c9212e4bca1bc8a8c72461f749b51cfad9b662); `PADRAO = "22NOV_ah"`. testes 32/32 + regressões (anel, faixa, fundo) OK; simulação D2 (F14) OK: CKUR_0020TC; nenhuma ISO gravada. Nenhuma ISO gravada.

### 01/12 — manifesto 22NOV_ai (FAYA_0005TC V2)
"22NOV_ai" (sha256 13b3bc0470ffe238540c661b8f8a16eb2d4a0a9d1c14e0ce5077823ad83bdea0); `PADRAO = "22NOV_ai"`. testes 32/32 + regressões (anel, faixa, fundo) OK; simulação D2 (F14) OK: FAYA_0005TC; nenhuma ISO gravada. Nenhuma ISO gravada.

### 01/12 — manifesto 22NOV_aj (GSEN_0001TC V4)
"22NOV_aj" (sha256 31658ea3d3c6a313a3c5a4aa115b8f43b686bab102a1895c37c052d81d0f02bf); `PADRAO = "22NOV_aj"`. testes 32/32 + regressões (anel, faixa, fundo) OK; simulação D2 (F14) OK: GSEN_0001TC; nenhuma ISO gravada. Nenhuma ISO gravada.

### 01/12 — manifesto 22NOV_ak (Acabamento final D2 (88 balões) + GSEN_0005TA final)
"22NOV_ak" (sha256 739d33c32ae4f8ddb3dcdc2f403a9002b67df92feb929bfd426c7736d4b1df79); `PADRAO = "22NOV_ak"`. testes 32/32 + 5 regressões OK; simulação D2 (F14) OK: 89 balões; nenhuma ISO gravada; D1 sem mudança. Nenhuma ISO gravada.

### 01/12 — manifesto 22NOV_al (KIFK_0028TD final + KIFK_0030TA)
"22NOV_al" (sha256 b4ac11bc4105a2d61fd3eefb7ac6e6136e6b7c4002c59fd61b61af0f1e0a13c2); `PADRAO = "22NOV_al"`. testes 32/32 + 5 regressões OK (91 balões); simulação D2 (F14) OK: KIFK_0028TD, KIFK_0030TA; nenhuma ISO gravada. Nenhuma ISO gravada.

### 02/12 — manifesto 22NOV_an (Records ORN102 (leve −6%) e ORN103 (moderada −25%) — ícone, pequeno e cut-in (22NOV_am → 22NOV_an: texto de aprovação no padrão))
"22NOV_an" (sha256 6767f39faba9bad011cccd50a5554ece5f187c6210dabc8602f6e0d749015019); `PADRAO = "22NOV_an"`. testes 32/32 + 5 regressões OK (91 balões); simulação D2 (F14) OK: 6 chaves/8 entradas dos Records 102/103; D2 completo --hud OK (230 entram); nenhuma ISO gravada. Nenhuma ISO gravada.

### 03/12 — manifesto 22NOV_ao (Record ORN149 PODRE — ícone (matriz J), pequeno 64×48 e cut-in A)
"22NOV_ao" (sha256 fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d); `PADRAO = "22NOV_ao"`; `PENDENTES_LISTA -= {('2', 'image_main/ORN149.gim')}`. testes 32/32 + 5 regressões OK (91 balões); simulação D2 (F14) OK: ORN149 isolado 3 linhas/4 entradas; D2 completo --hud OK (232 entram, 371 entradas; o 233 do plano estava errado — a linha 550 já entrava no an); nenhuma ISO gravada. Nenhuma ISO gravada.

### 04/12 — manifesto 22NOV_ap (Record ORN149 PODRE — ícone (matriz A27m4), pequeno 64×48 e cut-in A)
"22NOV_ap" (sha256 293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b); `PADRAO = "22NOV_ap"`; `PENDENTES_LISTA` sem mudança (o ORN149 já tinha saído no 22NOV_ao). testes 32/32 + 5 regressões OK (91 balões); simulação D2 (F14) OK: ORN149 isolado 3 linhas/4 entradas; D2 completo --hud OK (232 entram, 5 fora, 371 entradas RES.DAT, 4 first.dat; = 22NOV_ao); comparação ao × ap: só as 3 linhas e as 4 entradas do ORN149 mudam; nenhuma ISO gravada. Nenhuma ISO gravada.

### 04/12 — primeira ISO gravada com o 22NOV_ap (`--aplicar --hud` sobre a F14)
`build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` (md5 0bd94f1dc7af0ccd9188523ae30e639b); relatório `execucoes/04dez_D2_ISO_teste_ORN149_22NOV_ap/` (OK, 232/5/371/4; 8 arquivos ISO alterados = simulação); validação `execucoes/04dez_validacao_ISO_D2_22NOV_ap_v2.md` (E1–E6 OK). A A3 não foi alterada. Observações: (1) o `seekmap/res.map.gz` do first.dat é regenerado e não aparece em `entradas_resdat_first.tsv`; (2) `bd_zano.gim` 32×120 = `DIMENSAO_EXCECOES` (HUD); (3) a ISO cresce ~205 MB (iso_grow realoca o RES.DAT). `testes/verificar_recursos_finais.py` é do D1: no D2 usar `IF/scripts/verificar_recursos_finais_D2_04dez.py` e comparar com a F14.
