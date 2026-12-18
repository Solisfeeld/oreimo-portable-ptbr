# Guia de testes — 43 entradas V4 do Disco 2 no PPSSPP

Data: 2026-11-08 · ISO: `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso`
(SHA-256 `30f39ef4b5c2662c02e1f8760ad24b8db7a284c6b028b7e690b419e0758485d5`, 1.499.793.408 bytes)

Situação: as 43 entradas estão **verificadas estruturalmente** na ISO, mas **nenhuma foi vista no jogo**. Não existe save do Disco 2
com progresso nessas rotas, e a automação só abre uma cena isolada gerando uma ISO de inspeção, o que precisa da sua autorização.
Há dois caminhos possíveis.

---

## Caminho A — ISO de inspeção + automação (precisa de autorização para gerar ISOs)

Uma ISO por cena (1,4 GB cada; apagar depois do teste, regra 6). Cada uma põe o OBJ da cena no lugar do prólogo `_AKYO_0000A`.
Um teste do PPSSPP por vez.

```bash
cd /home/mike/Documentos/Oreimo
CENA=_GSEN_0006A                       # uma das 26 cenas da tabela abaixo
python3 ferramentas/construir.py --disco 2 --base-jp --inspecao $CENA \
    --dir-saida build/saida_inspecao --saida build/iso_teste/Oreimo_D2_inspecao_V4_$CENA.iso
# 1) confirmar que a ISO de inspeção tem exatamente o texto da V4 (senão não vale como evidência):
python3 traducao/disco2/auditoria_pre_integracao/BUILD_TESTE_V4/fase6_evidencias/scripts/conferir_inspecao.py \
    build/iso_teste/Oreimo_D2_inspecao_V4_$CENA.iso $CENA
# 2) percorrer e capturar
ISO=$(realpath build/iso_teste/Oreimo_D2_inspecao_V4_$CENA.iso)
ferramentas/ppsspp/rodar_ppsspp.sh $ISO ferramentas/ppsspp/cenarios/teste_cena.py \
    testes/visuais/fase6_insp_$CENA --iso "$ISO" --cenas _AKYO_0000A --novo-jogo
python3 ferramentas/ppsspp/folha_contato.py testes/visuais/fase6_insp_$CENA/caixas 4
# 3) apagar a ISO de inspeção
rm build/iso_teste/Oreimo_D2_inspecao_V4_$CENA.iso
```

* Nas capturas, o bloco aparece como `bNNN` = **índice no OBJ da ISO** (coluna "V4@" abaixo). Na `_GSEN_0006A`, a #27 está em `b094`.
* Limites: a automação segue o caminho padrão. Ela não dá o **Record** certo nem controla as variáveis do jogo. As entradas marcadas
  com Record, réplica ou condição na tabela podem não aparecer, e então ficam para o Caminho B. Na inspeção, as variáveis começam
  como num Novo jogo. Por isso, de #34/#35 só uma aparece, e #36/#37/#39 dependem do valor dessas variáveis.
* Ordem sugerida (do mais crítico ao menos): `_GSEN_0006A` (#27) → `_GSEN_0003A` (#24, Record) → `_CKUR_0018B` (#11, Record) →
  `_KIFK_0007A` (#39) → `_LTAM_0003A` (#43) → cenas com AJUSTAR_V4 → demais.
* Custo estimado: 26 builds e 26 execuções de ~5 a 15 min cada, todas em sequência.

## Caminho B — jogar no seu PPSSPP

* Abra a ISO V4 acima. Use savestates no seu próprio PPSSPP (o Claude não mexe na sua configuração).
* A rota é decidida no fim do prólogo `_AKYO_0000A` (perguntas da Kiririn/Kuronyan respondidas com Records). A tabela mostra
  em que bloco do prólogo cada rota começa. Não foi determinado quais respostas levam a cada saída.
* Dentro da cena, siga a coluna "Condição na cena":
  * **Record(□) idN@B**: a fala só aparece se, na janela de Record do bloco B, você der o Record de id N (□).
  * **réplica(□)@B**: dar a réplica (□) na Conversa a Dois do bloco B.
  * **condição varN@B**: depende de uma variável do jogo, definida em escolhas/eventos anteriores (não determinado).
* Ao ver cada entrada, confira os 10 critérios: texto igual ao da tabela, personagem certo, momento certo (fala anterior/seguinte
  coerente), sem corte, sem sair da caixa, quebras de linha como na tabela, acentos, tag `｛150：…｝` sem aparecer como texto
  (o texto sai ampliado), pontuação/maiúsculas, e nenhuma trava.

### Como chegar a cada cena (grafo de cenas do JP; menor caminho a partir do prólogo)

| Cena | Título JP | Sequência | Cenas até ela |
|---|---|---|---|
| `_CKUR_0017B` | 黒猫のタンゴ？ | prólogo @991 → `_CKUR_0000A` → `_CKUR_0001T` → `_CKUR_0002A` → `_CKUR_0003A` → `_CKUR_0004A` → `_CKUR_0005T` → `_CKUR_0006A` → `_CKUR_0007A` → `_CKUR_0008A` → `_CKUR_0009T` → `_CKUR_0011A` → `_CKUR_0012A` → `_CKUR_0013A` → `_CKUR_0014A` → `_CKUR_0015A` → `_CKUR_0016T` → `_CKUR_0017A` → **_CKUR_0017B** | 18 |
| `_CKUR_0018A` | 真・五更家媚薬騒動 | prólogo @991 → `_CKUR_0000A` → `_CKUR_0001T` → `_CKUR_0002A` → `_CKUR_0003A` → `_CKUR_0004A` → `_CKUR_0005T` → `_CKUR_0006A` → `_CKUR_0007A` → `_CKUR_0008A` → `_CKUR_0009T` → `_CKUR_0011A` → `_CKUR_0012A` → `_CKUR_0013A` → `_CKUR_0014A` → `_CKUR_0015A` → `_CKUR_0016T` → `_CKUR_0017A` → `_CKUR_0017B` → **_CKUR_0018A** | 19 |
| `_CKUR_0018B` | 暴走妄想大爆発 | prólogo @991 → `_CKUR_0000A` → `_CKUR_0001T` → `_CKUR_0002A` → `_CKUR_0003A` → `_CKUR_0004A` → `_CKUR_0005T` → `_CKUR_0006A` → `_CKUR_0007A` → `_CKUR_0008A` → `_CKUR_0009T` → `_CKUR_0011A` → `_CKUR_0012A` → `_CKUR_0013A` → `_CKUR_0014A` → `_CKUR_0015A` → `_CKUR_0016T` → `_CKUR_0017A` → `_CKUR_0017B` → **_CKUR_0018B** | 19 |
| `_CKUR_0020T` | ダウンダウンフィーリング | prólogo @991 → `_CKUR_0000A` → `_CKUR_0001T` → `_CKUR_0002A` → `_CKUR_0003A` → `_CKUR_0004A` → `_CKUR_0005T` → `_CKUR_0006A` → `_CKUR_0007A` → `_CKUR_0008A` → `_CKUR_0009T` → `_CKUR_0011A` → `_CKUR_0012A` → `_CKUR_0013A` → `_CKUR_0014A` → `_CKUR_0015A` → `_CKUR_0016T` → `_CKUR_0017A` → `_CKUR_0017B` → `_CKUR_0018A` → `_CKUR_0019A` → **_CKUR_0020T** | 21 |
| `_DSAO_0031A` | クイズクイズクイズ！ | prólogo @1011 → `_DSAO_0000A` → `_DSAO_0001A` → `_DSAO_0002A` → `_DSAO_0003T` → `_DSAO_0004A` → `_DSAO_0005A` → `_DSAO_0006A` → `_DSAO_0007A` → `_DSAO_0008A` → `_DSAO_0009A` → `_DSAO_0010A` → `_DSAO_0011A` → `_DSAO_0012A` → `_DSAO_0013A` → `_DSAO_0014A` → `_DSAO_0015A` → `_DSAO_0016A` → `_DSAO_0017A` → `_DSAO_0018A` → `_DSAO_0019A` → `_DSAO_0020A` → `_DSAO_0021A` → `_DSAO_0022A` → `_DSAO_0023A` → `_DSAO_0024A` → `_DSAO_0025T` → `_DSAO_0026A` → `_DSAO_0027A` → `_DSAO_0028A` → `_DSAO_0029A` → `_DSAO_0030A` → **_DSAO_0031A** | 32 |
| `_FAYA_0002A` | メールスクランブル | prólogo @1051 → `_FAYA_0000A` → `_FAYA_0001A` → **_FAYA_0002A** | 3 |
| `_FAYA_0027A` | 赤熱キッチンボード | prólogo @1051 → `_FAYA_0000A` → `_FAYA_0001A` → `_FAYA_0002A` → `_FAYA_0003A` → `_FAYA_0005T` → `_FAYA_0007A` → `_FAYA_0009T` → `_FAYA_0010A` → `_FAYA_0011A` → `_FAYA_0012A` → `_FAYA_0013T` → `_FAYA_0015A` → `_FAYA_0016A` → `_FAYA_0017T` → `_FAYA_0018A` → `_FAYA_0019A` → `_FAYA_0021A` → `_FAYA_0021B` → `_FAYA_0022A` → `_FAYA_0023A` → `_FAYA_0024A` → `_FAYA_0025T` → **_FAYA_0027A** | 23 |
| `_FAYA_0032A` | ロングロングラブストーリー | prólogo @1051 → `_FAYA_0000A` → `_FAYA_0001A` → `_FAYA_0002A` → `_FAYA_0003A` → `_FAYA_0005T` → `_FAYA_0007A` → `_FAYA_0009T` → `_FAYA_0010A` → `_FAYA_0011A` → `_FAYA_0012A` → `_FAYA_0013T` → `_FAYA_0015A` → `_FAYA_0016A` → `_FAYA_0017T` → `_FAYA_0018A` → `_FAYA_0019A` → `_FAYA_0021A` → `_FAYA_0021B` → `_FAYA_0022A` → `_FAYA_0023A` → `_FAYA_0024A` → `_FAYA_0025T` → `_FAYA_0027A` → `_FAYA_0028A` → `_FAYA_0029A` → `_FAYA_0030A` → **_FAYA_0032A** | 27 |
| `_GSEN_0001T` | 恥ずかし後輩×ヘタレる先輩 | prólogo @1091 → `_GSEN_0000A` → **_GSEN_0001T** | 2 |
| `_GSEN_0002A` | 部長＆真壁×水着のお姉さん | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → **_GSEN_0002A** | 3 |
| `_GSEN_0003A` | 黒猫×瀬菜 | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → `_GSEN_0002A` → **_GSEN_0003A** | 4 |
| `_GSEN_0005T` | 奇行×愛情 | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → `_GSEN_0002A` → `_GSEN_0003A` → `_GSEN_0004A` → **_GSEN_0005T** | 6 |
| `_GSEN_0006A` | 妹×兄 | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → `_GSEN_0002A` → `_GSEN_0003A` → `_GSEN_0004A` → `_GSEN_0005T` → **_GSEN_0006A** | 7 |
| `_GSEN_0009T` | 高坂京介×人員配置 | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → `_GSEN_0002A` → `_GSEN_0003A` → `_GSEN_0004A` → `_GSEN_0005T` → `_GSEN_0006A` → `_GSEN_0007A` → `_GSEN_0008A` → **_GSEN_0009T** | 10 |
| `_GSEN_0013T` | 三次元×二次元 | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → `_GSEN_0002A` → `_GSEN_0003A` → `_GSEN_0004A` → `_GSEN_0005T` → `_GSEN_0006A` → `_GSEN_0007A` → `_GSEN_0008A` → `_GSEN_0009T` → `_GSEN_0010A` → `_GSEN_0011A` → `_GSEN_0012A` → **_GSEN_0013T** | 14 |
| `_GSEN_0014G` | 素直な好意×素直な肉欲 | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → `_GSEN_0002A` → `_GSEN_0003A` → `_GSEN_0004A` → `_GSEN_0005T` → `_GSEN_0006A` → `_GSEN_0007A` → `_GSEN_0008A` → `_GSEN_0009T` → `_GSEN_0010A` → `_GSEN_0011A` → `_GSEN_0012A` → `_GSEN_0013T` → **_GSEN_0014G** | 15 |
| `_GSEN_0022A` | 本心×体面 | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → `_GSEN_0002A` → `_GSEN_0003A` → `_GSEN_0004A` → `_GSEN_0005T` → `_GSEN_0006A` → `_GSEN_0007A` → `_GSEN_0008A` → `_GSEN_0009T` → `_GSEN_0010A` → `_GSEN_0011A` → `_GSEN_0012A` → `_GSEN_0013T` → `_GSEN_0015A` → `_GSEN_0016A` → `_GSEN_0017T` → `_GSEN_0018A` → `_GSEN_0019A` → `_GSEN_0020T` → **_GSEN_0022A** | 21 |
| `_GSEN_0023A` | 遊園地×カップル | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → `_GSEN_0002A` → `_GSEN_0003A` → `_GSEN_0004A` → `_GSEN_0005T` → `_GSEN_0006A` → `_GSEN_0007A` → `_GSEN_0008A` → `_GSEN_0009T` → `_GSEN_0010A` → `_GSEN_0011A` → `_GSEN_0012A` → `_GSEN_0013T` → `_GSEN_0015A` → `_GSEN_0016A` → `_GSEN_0017T` → `_GSEN_0018A` → `_GSEN_0019A` → `_GSEN_0020T` → `_GSEN_0022A` → **_GSEN_0023A** | 22 |
| `_GSEN_0025A` | 第二形態赤城×京介＆瀬菜 | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → `_GSEN_0002A` → `_GSEN_0003A` → `_GSEN_0004A` → `_GSEN_0005T` → `_GSEN_0006A` → `_GSEN_0007A` → `_GSEN_0008A` → `_GSEN_0009T` → `_GSEN_0010A` → `_GSEN_0011A` → `_GSEN_0012A` → `_GSEN_0013T` → `_GSEN_0015A` → `_GSEN_0016A` → `_GSEN_0017T` → `_GSEN_0018A` → `_GSEN_0019A` → `_GSEN_0020T` → `_GSEN_0022A` → `_GSEN_0023A` → `_GSEN_0024A` → **_GSEN_0025A** | 24 |
| `_GSEN_0027E` | 赤城×京介×真壁 | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → `_GSEN_0002A` → `_GSEN_0003A` → `_GSEN_0004A` → `_GSEN_0005T` → `_GSEN_0006A` → `_GSEN_0007A` → `_GSEN_0008A` → `_GSEN_0009T` → `_GSEN_0010A` → `_GSEN_0011A` → `_GSEN_0012A` → `_GSEN_0013T` → `_GSEN_0015A` → `_GSEN_0016A` → `_GSEN_0017T` → `_GSEN_0018A` → `_GSEN_0019A` → `_GSEN_0020T` → `_GSEN_0022A` → `_GSEN_0023A` → `_GSEN_0024A` → **_GSEN_0027E** | 24 |
| `_GSEN_0028A` | キス×好き | prólogo @1091 → `_GSEN_0000A` → `_GSEN_0001T` → `_GSEN_0002A` → `_GSEN_0003A` → `_GSEN_0004A` → `_GSEN_0005T` → `_GSEN_0006A` → `_GSEN_0007A` → `_GSEN_0008A` → `_GSEN_0009T` → `_GSEN_0010A` → `_GSEN_0011A` → `_GSEN_0012A` → `_GSEN_0013T` → `_GSEN_0015A` → `_GSEN_0016A` → `_GSEN_0017T` → `_GSEN_0018A` → `_GSEN_0019A` → `_GSEN_0020T` → `_GSEN_0022A` → `_GSEN_0023A` → `_GSEN_0024A` → `_GSEN_0025A` → **_GSEN_0028A** | 25 |
| `_KIFK_0003A` | 加奈子とカラオケ | prólogo @1071 → `_KIFK_0000A` → `_KIFK_0001T` → `_KIFK_0002A` → **_KIFK_0003A** | 4 |
| `_KIFK_0007A` | 愛の証拠 | prólogo @1071 → `_KIFK_0000A` → `_KIFK_0001T` → `_KIFK_0002A` → `_KIFK_0003A` → `_KIFK_0004A` → `_KIFK_0005A` → `_KIFK_0006T` → **_KIFK_0007A** | 8 |
| `_LTAM_0000A` | いざ、黒猫の家へ | prólogo @825 → **_LTAM_0000A** | 1 |
| `_LTAM_0001A` | きりりんビーストモード | prólogo @825 → `_LTAM_0000A` → **_LTAM_0001A** | 2 |
| `_LTAM_0003A` | ロリコン万歳！ | prólogo @825 → `_LTAM_0000A` → `_LTAM_0001A` → `_LTAM_0002A` → **_LTAM_0003A** | 4 |

Observações de rota:
* `_CKUR_0018A` e `_CKUR_0018B` são alternativas (saídas @100 e @101 de `_CKUR_0017B`): é preciso jogar o trecho duas vezes.
* `_GSEN_0027E` também pode vir direto de `_GSEN_0024A` (@398) ou de `_GSEN_0025A` (@185/@253). `_GSEN_0028A` vem de `_GSEN_0025A` @359.
* `_GSEN_0014G` é um ramo de `_GSEN_0013T` (@153); a outra saída (@169) vai direto para `_GSEN_0015A`.
* Rota LTAM: o prólogo só vai para `_LTAM_0000A` (bloco 825) pelo ramo da janela de Record 1301@793 (fala 「ん？　んんっ？」 da
  Kiririn). Sem esse Record, o bloco 802 salta direto para 826.

### Texto esperado por entrada (conteúdo lido do OBJ da ISO V4)

As quebras ` / ` são as linhas reais gravadas na ISO.

#### _CKUR_0017B

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 1 (APROVAR_V4) | @75 → V4@75 | Kuroneko | caminho padrão | Será que este é o poder mágico de sedução / que a «Rainha dos Pesadelos: Queen of / Nightmare» recebeu...? |
| 2 (APROVAR_V4) | @88 → V4@88 | narração | caminho padrão | Com a visão girando e oscilando, o que me veio / à mente foi ele— |

#### _CKUR_0018A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 3 (APROVAR_V4) | @64 → V4@64 | narração | caminho padrão | Para ser sincero, estou quase no limite / do meu autocontrole...! |
| 4 (AJUSTAR_V4) | @65 → V4@65 | Kuroneko | caminho padrão | Assim... não está bom? |
| 5 (APROVAR_V4) | @70 → V4@70 | Kuroneko | caminho padrão | Ei... olha para cá? |
| 6 (AJUSTAR_V4) | @73 → V4@73 | narração | caminho padrão | Assim que disse isso, a Kuroneko subitamente / enrolou um pedaço de pano que estava por perto / nos meus olhos. |
| 7 (AJUSTAR_V4) | @78 → V4@78 | Kuroneko | caminho padrão | De vez em quando, você merece uma recompensa. / Vou te mostrar como estou agora. / Grave essa imagem nos olhos da mente. |
| 8 (APROVAR_V4) | @92 → V4@92 | Kuroneko | caminho padrão | Agora, revele também a sua verdadeira natureza... |

#### _CKUR_0018B

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 9 (AJUSTAR_V4) | @73 → V4@73 | Kuroneko | caminho padrão | Assim... não está bom? |
| 10 (APROVAR_V4) | @80 → V4@80 | Kuroneko | caminho padrão | Ei... olha para cá? |
| 11 (APROVAR_V4) | @85 → V4@85 | narração | Record(□) id20@77 | Sem pensar, acabo colocando a mão no ombro dela. / O calor que vinha da palma da mão era tanto que eu / quase perdia os sentidos. |

#### _CKUR_0020T

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 12 (APROVAR_V4) | @67 → V4@67 | Kuroneko | réplica(□)@59 | Ou seja, meu corpo não vale a pena ser visto... |

#### _DSAO_0031A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 13 (AJUSTAR_V4) | @70 → V4@70 | Kaori | Record(□) id21@16 | Segunda pergunta — diga as três medidas da Saori. |

#### _FAYA_0002A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 14 (APROVAR_V4) | @121 → V4@121 | Saori | caminho padrão | Ou será que você já fez isso e aquilo... / com a sua namorada, deveras?! |

#### _FAYA_0027A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 15 (APROVAR_V4) | @65 → V4@65 | Ayase | caminho padrão | Mesmo que você diga isso... o jeito que as suas / mãos se movem é muito indecente, Onii-san! |
| 16 (APROVAR_V4) | @75 → V4@75 | Ayase | caminho padrão | Ah... nnh...... haaa... |
| 17 (APROVAR_V4) | @77 → V4@77 | Ayase | caminho padrão | Ah, aí... nhnn... |
| 18 (AJUSTAR_V4) | @81 → V4@81 | narração | caminho padrão | Isso mesmo, não são costas, é uma pedra... / Branca e lisinha... Não, pera! |
| 19 (APROVAR_V4) | @83 → V4@83 | narração | caminho padrão | Uoooooooooh!! Eu sou uma pedra, eu sou / uma pedra, eu sou uma pedra...... |

#### _FAYA_0032A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 20 (AJUSTAR_V4) | @57 → V4@57 | Ayase | caminho padrão | Onii-san. Na verdade...... meus pais foram viajar / e não voltam mais pra casa hoje. |

#### _GSEN_0001T

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 21 (APROVAR_V4) | @54 → V4@54 | Sena | réplica(□)@43 | ...V-você não estava rindo enquanto olhava / para os meus peitos de novo? |

#### _GSEN_0002A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 22 (AJUSTAR_V4) | @51 → V4@51 | Sena | caminho padrão | Num quarto fechado, bem pertinho, passo / a passo... O que será que estão aprendendo, / senpai? Fuhihihihi! |

#### _GSEN_0003A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 23 (APROVAR_V4) | @55 → V4@55 | Sena | caminho padrão | Ah, para com isso... Sabe, aquela coisa / que o Presidente está sempre fazendo / com o Makabe-senpai. |
| 24 (RETRADUZIR) | @67 → V4@67 | Sena | Record(□) id47@62 | Falando nisso, Kousaka-senpai, o que você costuma / fazer com meu irmão? As paredes lá de casa são / bem finas, sabia? |
| 25 (APROVAR_V4) | @69 → V4@69 | Sena | Record(□) id47@62 | ...Como um senpai especialista em ser o passivo!! |

#### _GSEN_0005T

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 26 (APROVAR_V4) | @65 → V4@65 | narração | caminho padrão | Sempre que falo com você, eles acabam entrando / no meu campo de visão, não tem jeito, tá legal? |

#### _GSEN_0006A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 27 (AJUSTAR_V4) | @93 → V4@94 | narração | caminho padrão | Outro dia tropecei e rolou aquele evento meio ecchi, / e hoje fui falar com ela quando ela / estava preocupada. |

#### _GSEN_0009T

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 28 (AJUSTAR_V4) | @163 → V4@163 | Sena | caminho padrão | Eu já tenho uns rascunhos prontos, quer ver? / Comecei a desenhar e não consegui parar, quando / percebi já estava tudo encharcado, kkk |

#### _GSEN_0013T

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 29 (APROVAR_V4) | @124 → V4@124 | Sena | réplica(□)@115 | ...acaba tendo o corpo todo tocado pelos amigos / ou sendo forçado a se vestir de mulher... |

#### _GSEN_0014G

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 30 (APROVAR_V4) | @1 → V4@1 | título da cena | caminho padrão | Afeto Sincero × Desejo Carnal Sincero |

#### _GSEN_0022A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 31 (APROVAR_V4) | @28 → V4@28 | narração | caminho padrão | ...Mas aí eu contaria pro maninho e pediria pra ele / tirar toda a roupa dele ali mesmo!... |

#### _GSEN_0023A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 32 (APROVAR_V4) | @77 → V4@77 | Sena | caminho padrão | ...as fujoshis ao redor vão acabar ficando / alvoroçadas, sabia...? |

#### _GSEN_0025A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 33 (APROVAR_V4) | @156 → V4@156 | Akagi | NÃO ALCANÇADO pelo modelo | ...apareceu um monte de fotos suas olhando / para os peitos da Sena-chan! |

#### _GSEN_0027E

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 34 (APROVAR_V4) | @13 → V4@13 | narração | condição var15@11 (pula @12) | ...não consegui avançar esse último ponto / da contagem. |
| 35 (APROVAR_V4) | @15 → V4@15 | narração | condição var15@11 (executa @12) | ...não consegui avançar a contagem. |

#### _GSEN_0028A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 36 (APROVAR_V4) | @279 → V4@279 | Kyousuke | condição var111@184 (executa @185) | N-não vou apertar! |
| 37 (APROVAR_V4) | @280 → V4@280 | narração | condição var111@184 (executa @185) | Não, quer dizer, eu vou apertar mais cedo / ou mais tarde. Mas ainda não, tá? |

#### _KIFK_0003A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 38 (AJUSTAR_V4) | @86 → V4@86 | Kanako | caminho padrão | Você passou o óleo com uma cara de quem estava / com um saco enorme. Nem sentiu / o coração disparar... |

#### _KIFK_0007A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 39 (AJUSTAR_V4) | @120 → V4@120 | Kanata | condição var123@17 (executa @18); condição var122@44 (pula @45) | ｛150：Viva os lolicons!!!｝ |

#### _LTAM_0000A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 40 (APROVAR_V4) | @138 → V4@138 | Kirino | caminho padrão | ...Hina-chan e Tama-chan, hein... *slurp* |
| 41 (APROVAR_V4) | @164 → V4@164 | narração | caminho padrão | Ela deve estar achando que as irmãzinhas podem ser / raptadas e devoradas pela Kirino. |

#### _LTAM_0001A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 42 (APROVAR_V4) | @354 → V4@354 | narração | caminho padrão | Até pra Hinata-chan ela lança / esses olhares indecentes. |

#### _LTAM_0003A

| # | Bloco (JP → ISO V4) | Quem fala | Condição na cena | Texto esperado na caixa (` / ` = quebra de linha) |
|---|---|---|---|---|
| 43 (AJUSTAR_V4) | @1 → V4@1 | título da cena | caminho padrão | Viva os lolicons! |

---

## Registro dos resultados

Para cada entrada vista, preencha em `RESULTADOS_TESTES_PPSSPP.md` (seção FASE 6): status visual `APROVADO_VISUALMENTE` ou
`REPROVADO_VISUALMENTE`, a captura (caminho em `testes/visuais/...`, com cena e `bNNN`) e o problema observado.
Áudio e voz: a voz de uma fala dividida em 2 caixas toca só na 1ª (ex.: `_GSEN_0006A` V4@49/50, logo antes da #27).

## Teste extra recomendado (defeito técnico fora das 43)

`_GSEN_0024A`: na janela de Record do bloco JP@184 (ISO V4@185), dar o **Record id 54**. Esperado pelo JP: a narração
"Acalmei a cabeça e resolvi esperar o ataque do Akagi." (JP@250). Previsão para a ISO V4: essa fala e o ramo inteiro são pulados
(vai direto ao bloco 288). Se for confirmado, o defeito descrito em `RELATORIO_VALIDACAO_FASE6.md` §9.1 está comprovado no jogo.
