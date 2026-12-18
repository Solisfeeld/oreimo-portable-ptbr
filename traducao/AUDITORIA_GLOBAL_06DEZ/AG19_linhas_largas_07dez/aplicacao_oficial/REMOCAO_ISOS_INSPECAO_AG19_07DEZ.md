# Remoção das 2 ISOs de inspeção do AG19 (07/12/2026, noite) — autorizada pelo Mike (item 10)

Autorização: "exclusivamente a remoção das duas ISOs descartáveis de inspeção do AG19, desde que sejam comprovadamente
reproduzíveis e não contenham conteúdo único". Nenhuma outra ISO anterior foi removida.

| ISO removida | md5 | prova de reprodutibilidade |
|---|---|---|
| `build/iso_teste/Oreimo_D2_INSPECAO_KIFK0015A_AG19_07dez.iso` (texto vigente antes do AG19) | 089961af3098e2a2db1fbf541e0252ee | reconstruída com as 3 cenas do backup `PF/_HISTORICO/AG19_QUEBRAS_OFICIAL_07DEZ/` na raiz temporária `build/ag19_raiz_07dez/` → **mesmo md5** (log `construir_inspecao_KIFK0015A_vigente_REPRO.log`) |
| `build/iso_teste/Oreimo_D2_INSPECAO_KIFK0015A_AG19_CANDIDATA_07dez.iso` (candidata) | 60c50f52b12b0a23d6cd29c3b06318c1 | reconstruída a partir das **cenas oficiais** já corrigidas → **mesmo md5** (`Oreimo_D2_INSPECAO_KIFK0015A_AG19_OFICIAL_07dez.iso`, log `construir_inspecao_KIFK0015A_oficial.log`) |

Também foi apagada a cópia de prova `…_VIGENTE_REPRO_07dez.iso` (criada nesta etapa, md5 idêntico à primeira). Hashes em
`MD5_ISOS_INSPECAO_ANTIGAS.txt`.

Conteúdo único: nenhum. As ISOs eram saída determinística do `construir.py --disco 2 --base-jp --inspecao _KIFK_0015A` sobre as
cenas e a base JP. Referências restantes: só os logs do PPSSPP das sessões s36/s37 (histórico). Nenhum teste em andamento as usava:
a s39 roda sobre a ISO oficial, que é idêntica à candidata.

Preservados antes da remoção:
- scripts: `AG/scripts/ag19_linhas_largas_07dez.py`, `ag19_aplicar_quebras_07dez.py`, `testes/teste_area_segura_caixas.py`;
- cenas: backup das 3 versões anteriores em `PF/_HISTORICO/AG19_QUEBRAS_OFICIAL_07DEZ/`, versões oficiais em `traducao/disco2/cenas/`;
- hashes, relatório (`APLICACAO_AG19.tsv`, `DIFF_ANTES_DEPOIS.txt`), capturas (s36, s37, s39 em `testes/visuais/etapaE_07dez/`).

Para reproduzir (na raiz do projeto):
```
# candidata/oficial (cenas atuais):
python3 ferramentas/construir.py --disco 2 --base-jp --inspecao _KIFK_0015A --dir-saida build/saida_inspecao_d2_ag19 \
    --saida build/iso_teste/<nome>.iso
# vigente anterior: o mesmo comando numa raiz com links para o projeto e as 3 cenas copiadas do backup
# PF/_HISTORICO/AG19_QUEBRAS_OFICIAL_07DEZ/ (como build/ag19_raiz_07dez/, rodando o construir.py dela)
```
A raiz temporária `build/ag19_raiz_07dez/` agora aponta (links) para as cenas oficiais. Ela é obsoleta e só tem links.

Espaço: 6,8 GiB → 11 GiB livres (df) depois da remoção.
