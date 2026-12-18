# Teste da Conexão de dados (transferência de saves) — Disco 2

## O que já foi verificado (04/11/2026, ISO de teste 03/04, PPSSPP isolado)

* Título → **Conexão de dados** (データ連動) → **Disc 1**: o Disco 2 encontrou e leu os saves do Disco 1 (`NPJH50568`)
  do cartão isolado e respondeu "Condições do 'Bônus de conexão de dados' não cumpridas. Jogando bastante o Disc 1, o
  bônus será liberado......?". É a resposta esperada para os saves de teste, que têm pouco progresso.
* As telas da Conexão de dados aparecem em PT, sem corte. O cartão isolado não foi alterado (comparação com o backup).
* Capturas: `testes/visuais/disco2/d2_09_conexao_dados`, `d2_10_conexao_dados`, `d2_11_conexao_disc1`.

## O que falta: a liberação do bônus

O texto do jogo diz só que o bônus é liberado "jogando bastante o Disc 1". A condição exata não está documentada no
projeto. Ela não foi inventada nem simulada: **nenhum save foi fabricado ou editado.**

Save necessário (um dos dois serve: "os mesmos extras são liberados com qualquer um dos dois", diz o jogo):

1. **Disco 1** (`NPJH50568`, *Ore no Imouto … Portable ga Tsuzuku Wake ga Nai Disc 1*) com bastante progresso, de
   preferência com rotas concluídas e extras liberados; ou
2. **Jogo anterior** (`ULJS00358`, *Ore no Imouto ga Konna ni Kawaii Wake ga Nai Portable*) com progresso.

O save pode vir do PSP do Mike ou do PPSSPP pessoal dele. **Copiado**, nunca movido. A pasta pessoal do PPSSPP não é
tocada pelos testes.

## Procedimento (repetível)

```bash
cd /home/mike/Documentos/Oreimo
CARTAO=build/ppsspp/config/ppsspp/PSP/SAVEDATA          # cartão ISOLADO do projeto (não é o do Mike)
# 1. backup do cartão isolado (já existe um de 04/11; faça outro com data)
cp -a $CARTAO build/checkpoints/SAVEDATA_backup_$(date +%F_%H%M)
# 2. copiar o save avançado (ex.: Disco 1) para o cartão isolado — origem é só lida
cp -a "<pasta do save avançado>/NPJH50568" $CARTAO/NPJH50568_avancado
mv $CARTAO/NPJH50568 $CARTAO/NPJH50568_teste && mv $CARTAO/NPJH50568_avancado $CARTAO/NPJH50568
# 3. rodar: título → ← (Conexão de dados) → ○ → ← ← (Disc 1) → ○ … (use --opcao 1 para "Jogo anterior")
ISO=$(realpath build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso)
ferramentas/ppsspp/rodar_ppsspp.sh $ISO ferramentas/ppsspp/cenarios/conexao_dados.py \
    testes/visuais/disco2/d2_conexao_save_avancado --teclas left --opcao 2 --tecla-opcao left --confirmacoes 4
# 4. ver as telas
python3 ferramentas/ppsspp/folha_contato.py testes/visuais/disco2/d2_conexao_save_avancado/passos 4
# 5. restaurar o cartão isolado
rm -rf $CARTAO && cp -a build/checkpoints/SAVEDATA_backup_antes_transferencia_d2 $CARTAO
```

Resultado esperado: mensagem de bônus liberado (em PT) e, depois, os extras correspondentes no menu Extras
(comentários de CG e cenários extras). Conferir também que o save do Disco 2 gravado depois disso abre normalmente.

Se o PT mudou alguma coisa no formato do save: não deveria (só textos e imagens mudam; o EBOOT do Disco 2 recebeu
apenas as 6 instruções de fonte já documentadas em FORMATOS §11). Uma diferença de comportamento entre a ISO JP e a PT
com o mesmo save seria regressão — repetir o passo 3 com a ISO JP original para comparar.
