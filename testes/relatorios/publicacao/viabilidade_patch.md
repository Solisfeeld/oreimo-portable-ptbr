# Viabilidade do patch do Disco 1 (31/10/2026)

**Conclusão: não distribuir agora.** Versão pública resumida: `ferramentas/publicacao/docs_publicos/docs/PATCH.md`.

Medição local, ISO aprovada md5 55305fb6…, sem alterá-la. xdelta3 -9 da ISO JP (sha256 e076a074dbc7cbfee7b110da25fba158e18b3a5495cee20ca75b1939d7e74a0c) para a PT: 71.727.428 bytes. O arquivo de medição foi apagado. Detalhes em `comparacao_JP_EN_PT.txt`.

| item | medida | problema |
|---|---|---|
| EBOOT | 3.524.608 bytes | JP é ~PSP cifrado; PT é ELF decifrado baseado no EN: o delta traz o executável em claro |
| font.pgf | 1.476.536 bytes | FTT-NewRodin Pro DB, igual ao EN; ausente da ISO JP |
| OIP_GEB01/02.pmf | 11.520.000 + 9.166.848 bytes | vídeo e áudio recodificados entram quase inteiros |
| ICON0/PIC1 do INSDIR e PIC1 | iguais ao EN | imagens alteradas pelo patch inglês |
| 96 voicepack.gz | 209.187 bytes | iguais ao EN, diferentes do JP |
| envpsp.dat | 596 strings sem PT, vindas da base EN | parte são ids e nomes |
| imagens | 836 GIM + 10 gz, com cópias nas cenas | derivadas da arte do jogo |
| scripts | 299 gz | tradução, trabalho derivado |

Bloqueios independentes: (1) sem termos de redistribuição do patch inglês; (2) fonte comercial; (3) executável e vídeos proprietários no delta; (4) tradução derivada sem autorização. Instalador não foi criado, porque não há patch distribuível para ele aplicar.
