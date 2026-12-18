# Retomada de 13/11/2026 — relatório final

Escrito para: você (Mike). Resumo do que foi recuperado, do que fiz no Disco 1 e do que falta nos dois discos.
Toda revisão e todo teste aqui são do **Claude (IA)**; nenhuma tradução foi marcada como aprovada por humano.

## 1. Respostas diretas

| Pergunta | Resposta |
|---|---|
| O que está pronto no Disco 2? | A **candidata da Fase 14** (`F14_candidata_recursos.iso`, sha256 `d731d2eb…`): 18.986/18.986 unidades com PT, Records corrigidos, 7 truncamentos restaurados, 30 trocas editoriais, 82/91 balões, 58/71 títulos do Álbum, 232/232 títulos de cena e 250/251 strings do Fluxograma em PT. **Nada disso está no projeto oficial** (16.419/18.986 com PT) e nada tem aprovação humana. Detalhes: `CONTEXTO_RECUPERADO_DISCO2.md`. |
| O que a auditoria interrompida do Disco 1 já tinha feito? | Inventário, releitura de 1.625 + 451 unidades, conferência dos Records da entrega, 10 correções numa cópia e o build da candidata. **Faltavam**: verificar a candidata, ler as outras 2.748 unidades ROMANCE, testar no jogo e escrever o relatório. Detalhes: `RECUPERACAO_AUDITORIA_DISCO1.md`. |
| O que concluí no Disco 1? | Li as 2.748 ROMANCE que nenhuma auditoria tinha lido; construí e verifiquei uma **nova candidata** (`D1_candidata_retomada.iso`, md5 `9158d9c2…`); conferi a estrutura de todas as 300 cenas com um verificador independente; comparei as ISOs arquivo a arquivo; testei no PPSSPP o Record corrigido e as correções de texto (§4). |
| Erros encontrados e corrigidos | **11 de texto** (10 de 10/11 revalidados + 1 novo) e **4 campos de Record** da entrega. Todos só na candidata. Lista em `CORRECOES_DISCO1.tsv`. |
| Pendências | `PENDENCIAS_DOS_DOIS_DISCOS.tsv` (26 itens). As principais estão no §6. |
| Os dois estão prontos para a etapa de imagens? | **Sim, para começar a etapa de imagens**, desde que fique claro que: (a) as candidatas dos dois discos ainda não foram integradas ao projeto oficial; (b) o conteúdo sugestivo com personagens menores (929 unidades no Disco 1, 665 + 260 no Disco 2) continua sem revisão semântica; (c) a etapa de imagens do Disco 2 parte da candidata F14. Nada do que falta impede examinar e refazer imagens. |

## 2. Recuperação do Disco 2

Todos os relatórios das Fases 7–14 existem; os hashes das ISOs e das tabelas batem com o que eles declaram, com uma
exceção de documentação: o relatório da F14 cita um sha256 (`a23657c5…`) que não é o da ISO; a evidência da própria fase
e o manifesto de 10/11 registram `d731d2eb…`, que é o hash atual. A ISO não mudou. Não refiz nenhuma fase.

## 3. Disco 1: auditoria linguística

| Grupo | Unidades | Como foi examinado |
|---|---:|---|
| Dentro do escopo, lidas em 06/11 | 14.757 | leitura JP × PT documentada (lotes 001–112); 1.625 delas relidas em 10/11 (sinais objetivos, variantes e amostra de 4 %) |
| ROMANCE lidas em 10/11 | 451 | leitura JP × PT documentada |
| ROMANCE lidas hoje | 2.748 | **leitura JP × PT nesta sessão**, 14 lotes (`_trabalho/lotes/`), registro por unidade |
| — das quais reclassificadas como sugestivas | 33 | EMAN_0050G, cena do banho: saem da leitura semântica |
| Sugestivo com personagem menor (10/11) | 896 | só verificação objetiva (critério do projeto, o mesmo do Disco 2) |
| **Total** | **18.852** | 17.923 com leitura semântica registrada; 929 só com verificação objetiva |

Resultado da leitura de hoje: 2.712 sem divergência, **1 correção** e 2 notas.

* **AKYO_0145A @750** (narração, o "beijo-maldição" da Kuroneko): JP 「俺はあのとき、黒猫に……キス──“呪い”をかけられた」.
  Antes: "Naquele momento, a Kuroneko me lançou... um beijo— uma "maldição"." — em português "lançar um beijo" se lê como
  mandar um beijo no ar, o que muda o fato (no JP ele recebe o beijo). Agora: "Naquele momento, recebi da Kuroneko...
  um beijo— uma "maldição"." (mantém a autocorreção beijo → maldição registrada na NT da cena; EN e ES também dizem que
  ele foi amaldiçoado pelo beijo).
* Notas sem mudança: CKUR_0010A @14 (気になってる → "se preocupa com ela", acepção possível, igual ao EN) e AKYO_0170A @84.

As 10 correções de 10/11 foram revalidadas pelo contexto antes de reaproveitadas (ex.: AKYO_0038T @140, ええ confirmando
a pergunta negativa; CKUR_0085G @12, どうなんだよ como crítica). A glosa de AKYO_0030A @32, CONFIRMADA em 06/11, ficou
como nota em 10/11 e não mudou.

Inventário: em **todas as 18.852 unidades**, o texto gravado na ISO de entrega é igual ao das cenas oficiais (e o da
candidata, ao das cenas da candidata) — nenhuma fala truncada ou perdida no build.

## 4. Disco 1: auditoria estrutural, candidata e testes

* **Verificador novo** (`scripts/estrutura_d1.py`): mapa JP → ISO pelo nº de caixas de cada unidade, conferido bloco a
  bloco (tipos, bytes dos blocos que não são texto, 702, 1400 e todas as opções do 1301 pela regra confirmada no jogo).
  * Entrega: **4 campos de Record errados** (os mesmos de 10/11) e nada mais.
  * Candidata de 10/11 e nova candidata: **0 divergências**; 50 continuações (iguais à entrega).
* **Por que os 4 campos estavam errados**: o construtor oficial remapeia só a 1ª opção do 1301 e conta a janela a partir
  do destino. Efeitos na entrega: BKIR_0107A (2ª opção do Record 28 salta para o bloco anterior ao destino certo),
  CKUR_0178A (Record 30 aceito numa fala a mais), EMAN_0015A e EMAN_0041A (Records 50 e 53 deixam de ser aceitos na
  última fala da janela).
* **Nova candidata** `build/d1retomada/raiz/build/iso_teste/D1_candidata_retomada.iso` (1.494.616.064 bytes; md5
  `9158d9c2003ea73898961844be0e41d0`; sha256 `af328a36ce046ab29b58ed44aabcdd83b56b999837eb2b5bc36cc9272320c894`).
  Em relação à entrega mudam só RES.DAT e first.dat, e dentro do RES.DAT só 14 cenas: 11 com texto corrigido e 3 só com
  o campo do Record. Em relação à candidata de 10/11, só AKYO_0145A.
* **Suíte**: `verificar.py` 0 problemas; `teste_quebra` 73.916/73.916; `verificar_recursos_finais --base-jp` 15/17 — as 2
  falhas são linhas de base antigas (C1 usa a regra antiga do 1301; M1 compara com o manifesto da entrega aprovada).
  **Não alterei as expectativas dos testes.**
* **PPSSPP** (perfil e SAVEDATA descartáveis `build/ppsspp_d1r`; SAVEDATA do projeto conferido por hash depois de cada
  execução): resultados em `TESTES_DISCO1.tsv` e no §4.1.

### 4.1 Testes no jogo

10 execuções, uma por vez, com ISOs de inspeção de **pasta inteira** (a cena testada no lugar do prólogo, com seus
recursos; 5 s para gerar cada uma, apagadas depois). O jogo foi jogado de verdade (○, ← e □ só com o ícone na tela).

| Teste | Resultado |
|---|---|
| **Record 53 na candidata** (cadeia real EMAN_0030A → 0033T → 0035A → 0039A → 0040T → 0041A; R53 obtido em 0030A @133) | **VALIDADO**: 「ESCOLHA」 nas **7** falas da janela (95–101, inclusive a continuação de @96); Record usado na 7ª ("Isso... sumiu."): 「USAR?」 → 「USOU!!」; ao fim da janela o jogo foi ao destino do Record (103) |
| **Controle na entrega** (mesma cadeia, mesma jogada) | **Confirma o defeito**: 「ESCOLHA」 só em 6 falas; na 101 o ícone some, não há escolha, e o jogo segue o caminho padrão (→ 141) |
| CKUR_0085G @12, AKYO_0160A @35, BKIR_0107A @328 | **VALIDADOS**: texto novo completo e dentro da caixa |
| AKYO_0038T @140, AKYO_0145A @750, DSAO_0026T @431, FAYA_0035A @288 | **NÃO ALCANÇADOS**: os blocos ficam em ramos que o jogo novo não percorre (AKYO_0145A vai de 655 a 765) ou o roteiro parou em Conversa a Dois. Conferidos só na ISO (texto = fonte, 1 caixa, ≤ 459 u) |
| 4 avisos de O.R.E. ("Novo jogo") | não testados no jogo (aparecem no fim das rotas) |
| Records 28, 30 e 50 | não testados no jogo; o 50 usa o mesmo mecanismo do 53 (continuação dentro da janela) |
| 1ª tentativa do R53 com ISO que só troca o OBJ | **inconclusiva por método**: travou antes do cut-in do Record (faltam os recursos da pasta da cena) |

O texto das caixas capturadas nas cenas percorridas aparece completo, com acentos, dentro da caixa.

## 5. Comparação dos dois discos

`COMPARACAO_FINAL_DISCOS.md`.

## 6. Pendências principais

1. **Integração** (decisão sua): Disco 1 — patch dos Records no construtor oficial + 11 trocas condicionadas + nova ISO de
   entrega; Disco 2 — a sequência da F13/F14 (migração dos motivos primeiro).
2. **Conteúdo sugestivo sem revisão semântica**: 929 unidades no Disco 1, 982 no Disco 2.
3. **Testes não feitos no Disco 1**: Records 28, 30 e 50 no jogo; os 4 avisos de O.R.E. ("Novo jogo") no fim das rotas.
4. **Imagens** (próxima etapa): pendências da F14 do Disco 2, o "100" de "AKAGI SOFREU 100 DE DANO!", o acento de
   "Álbum", os títulos do Álbum nunca vistos no jogo.
5. **Espaço**: 30 GB livres; cópias duplicadas da ISO JP do Disco 2 nas raízes das fases.

## 7. Integridade

* **21.740/21.740 arquivos protegidos intactos** entre o início e o fim da sessão (`hashes/antes.sha256`,
  `depois.sha256`, `conferencia.txt`): ISOs JP/EN, entrega do Disco 1, V4 e candidatas F10–F14 do Disco 2, candidata de
  10/11 do Disco 1, cenas e sistema dos dois discos, consolidados, `pendentes.tsv`, ferramentas, testes, relatórios das
  fases, `auditoria_final_integridade/`, backups e SAVEDATA do projeto.
* Entrega do Disco 1: md5 `53eab2987b900657fc51d702f92518aa` antes e depois.
* SAVEDATA do projeto: inalterado nas 10 execuções do PPSSPP.
* Gravado nesta sessão (tudo reprodutível, fora dos arquivos oficiais): `traducao/RETOMADA_13NOV/`, `build/d1retomada/`
  (raiz + ISO candidata, 4,9 GB), `build/ppsspp_d1r/`, `testes/inspecao_d1r/`. As ISOs de inspeção foram apagadas.
* Nada foi publicado, nenhum `exportar`/`importar`/`--sobrescrever` foi executado, nenhum construtor oficial foi alterado.

## 8. Próximo passo

Parei aqui, como pedido. A etapa de imagens começa só com a sua confirmação.
