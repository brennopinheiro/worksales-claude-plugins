# Padronizar a escrita das etiquetas

Vale nos dois caminhos. No caminho "manter como está" é **uma pergunta opcional**, não uma troca de caminho: as etiquetas continuam as mesmas, só com a escrita padronizada (e as repetidas juntas, se o cliente aprovar).

## Perguntar

No de/para das etiquetas, faça uma pergunta só, sem recomendar:

"Suas etiquetas estão escritas de jeitos diferentes (ex.: \"No Show\" e \"no-show\", \"Orgânico\" e \"Organico\"). Quer que eu padronize a escrita na WorkSales? Fica tudo em minúsculas, sem acento e com `_` no lugar de espaço, e as que são a mesma coisa viram uma só. Se preferir, levo com os nomes de hoje."

Mostre 5 exemplos de antes e depois e a lista das que se juntariam, com quantos contatos e oportunidades cada uma tem. Se o cliente disser não, siga com os nomes de hoje e não pergunte de novo.

## Regra de escrita (Playbook, `worksales-playbook-crm/references/cap09-plano-de-tags.md`)

- Minúsculas, sem acento nem cedilha, `_` no lugar de espaço e de símbolos (`/`, `-`, `.`), `_` repetido vira um só, até 50 caracteres.
- `+` vira `mais` (ex.: "+3 MESES" → `mais_3_meses`). Datas ficam com `_` ("27/10" → `27_10`).
- No caminho "manter como está", só a escrita muda. O prefixo de categoria do Playbook (`categoria_prd_...`) só entra no caminho "reorganizar".

## Juntar as repetidas

Depois de padronizar, etiquetas que ficam com o mesmo nome são a mesma coisa escrita de jeitos diferentes. Mostre cada grupo e peça o ok por grupo; grupo recusado fica separado (acrescente um número no fim de um dos nomes, ex.: `no_show_2`).

## Gravar no de/para

- Aba `de_para`: uma linha por etiqueta antiga, com `objeto_antigo` igual ao nome de hoje (exato, com acento e maiúsculas), `objeto_novo` com o nome padronizado, `decisao` `migrar como está` (só a escrita mudou) ou `juntar com` (grupo), e em `regra_transformacao` "escrita padronizada".
- Aba `tags`: uma linha por nome novo, com `veio_de` listando os nomes antigos separados por "; ".
- Grave a decisão em `estado_do_projeto.yaml` (`etiquetas_padronizadas: sim` ou `nao`) para nenhuma conversa perguntar de novo.

## Onde a troca de nomes acontece

**Nas planilhas de importação, antes de subir, nunca dentro da WorkSales.** A WorkSales não tem como juntar etiquetas depois: subir com os nomes antigos e arrumar lá dentro deixaria etiquetas repetidas e contatos com o nome antigo.

- A exportação do sistema antigo fica intocada em `1_sistema_antigo/`.
- Ao gerar os arquivos em `2_importacao_worksales/` (skill `worksales-higienizacao-carga`), cada etiqueta de contatos e oportunidades é trocada pelo `objeto_novo` do de/para. Num mesmo registro, duas etiquetas antigas que viram a mesma ficam uma só.
- Etiqueta que aparece nos dados e não está no de/para: pare e pergunte o destino antes de gerar o arquivo (a conferência com os dados, ponto 7, já deve ter pego isso).
- Na conferência final, a quantidade de contatos com cada etiqueta nova é a soma das antigas que viraram ela, menos os registros que tinham as duas.
