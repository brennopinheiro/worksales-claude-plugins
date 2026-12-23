# Raio-x da operação em HTML

Uma página com a identidade da WorkSales que mostra como a operação está montada hoje no sistema antigo, como um playbook: cada pipeline com suas etapas, campos, etiquetas, motivos de perda e de onde vêm e para onde vão os contatos; os campos do contato com os valores usados; os chatbots; o time. Menu à esquerda, uma página por assunto e uma por pipeline. Abre no navegador, sem internet.

Só estrutura e contagens: **nunca nome, telefone ou e-mail de contatos**. Valores de campo aparecem só quando o conector os devolveu (ele esconde dado de pessoa e texto livre). Nomes do time e números de canal da empresa podem aparecer.

## Quando gerar

- No fim do raio-x (depois de mostrar o resumo, o mapa entre pipelines e os chatbots) e de novo depois da conferência com os dados (`references/conferencia-com-dados.md`), com os números completos.
- Salve em `3_documentos/raio_x/raio_x.html` (substitua a anterior) e abra para o cliente (`open` no Mac, `start` no Windows). Diga: "Deixei o raio-x da sua operação em `3_documentos/raio_x/raio_x.html`; ele abre no navegador."
- A planilha continua sendo o registro oficial. A página só mostra o que está nela e nas leituras do conector, sem informação nova.

## Como gerar

Copie `assets/raio_x.html` desta skill e troque **só** o conteúdo de `<script id="dados" type="application/json">` pelo JSON. Não mexa no resto (fonte, logo e cores já estão dentro).

```json
{ "empresa": "Nome", "sistema": "Front", "data": "23/12/2026",
  "secoes": [ { "id": "visao", "titulo": "Visão geral", "texto": "...", "blocos": [ ... ] } ] }
```

Cada seção vira um item do menu. Na seção: `id`, `titulo` (sem ponto final: a página põe), `icone` (um destes: `visao`, `mapa`, `pipelines`, `campos`, `etiquetas`, `motivos`, `automacao`, `canais`, `pessoas`, `decidir`), `grupo` (seções com o mesmo grupo viram um item que abre e fecha no menu, com os filhos dentro), `menu` (nome curto no menu), `qtd` (número ao lado), `rotulo` (linha pequena acima do título), `texto`, `sem_cabecalho` (true na visão geral, que abre com a capa) e `blocos`. Cada bloco vira um cartão branco sobre o fundo bege (o padrão das telas da WorkSales).

Blocos (todos aceitam `titulo` e `sub`):

| `tipo`    | Campos                                                                                              | Para                                                    |
| --------- | --------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| `cartoes` | `itens: [{valor, rotulo, destaque}]`                                                                | números grandes no topo                                 |
| `etapas`  | `itens: [{nome, quantidade, tipo: "ganho"\|"perdido"\|null, sub}]`                                  | etapas do pipeline em colunas, na ordem                 |
| `campos`  | `itens: [{nome, tipo, preenchido (0-100), valores: [{valor, quantidade}], obs, sugestao}]`, `vazio` | campos com medidor e valores                            |
| `chips`   | `itens: [{nome, quantidade, destaque}]`, `vazio`                                                    | etiquetas, motivos, times, carteiras                    |
| `fluxo`   | `itens: [{de, para, contatos, dias, detalhe}]`, `vazio`                                             | passagens entre pipelines (maior primeiro)              |
| `tabela`  | `colunas`, `linhas`, `numericas` (índices); célula pode ser `{texto, link}` | listas (pipelines, chatbots, pessoas)                   |
| `notas`   | `itens: [{titulo, texto, decidir}]`                                                                 | leituras; `decidir: true` destaca o que espera resposta |
| `duas`    | `colunas: [[blocos], [blocos]]`                                                                     | dois blocos lado a lado                                 |
| `texto`   | `texto`                                                                                             | parágrafo                                               |
| `capa` | `rotulo`, `titulo`, `texto`, `meta: [textos]` | capa escura da visão geral |
| `abas` | `abas: [{nome, qtd, blocos}]` | abas dentro de um cartão (ex.: Personalizados e Padrão do sistema) |

## Seções, na ordem (pule o que não tiver dado)

1. **Visão geral** (`visao`, `sem_cabecalho: true`): `capa` com título "Raio-x da operação da <empresa>", o texto "O que o plugin de migração da WorkSales mapeou no sistema antigo..." e `meta` (sistema antigo, data da leitura); cartões: pipelines, oportunidades abertas, fechadas em 12 meses, campos personalizados do contato, campos personalizados da oportunidade, etiquetas, chatbots, canais e pessoas (sem contar etapas); tabela dos pipelines; tabela dos canais (canal, número, tipo); notas do que chama atenção.
2. **Mapa entre pipelines** (`mapa`): `fluxo` com as passagens do `origem_fluxo_pipelines` (até 12) e o detalhe (anterior fechada, as duas abertas, motivo mais comum).
3. **Pipelines** (grupo, `pipelines`): uma seção por pipeline de trabalho, `qtd` = abertas. Cartões (abertas, fechadas, etapas, campos próprios); `etapas` com as abertas por etapa; `campos` do card daquele pipeline; `duas` com etiquetas e motivos de perda daquele pipeline (com quantidade); `duas` com "Chega de" e "Vai para" (`fluxo`); times. Pipelines pessoais de tarefas ("Minhas tarefas") não entram: vão numa nota da visão geral.
4. **Campos** (grupo, `campos`): "Do contato" e "Da oportunidade", cada um com `abas` "Personalizados" e "Padrão do sistema", e em cada aba uma `tabela`: campo, tipo, preenchido, valores mais usados (até 4, com quantidade), pipelines (só na oportunidade) e observação (ex.: "Texto que se comporta como lista"). Sem nome, telefone e e-mail. Tabela, não cartões: com muitos campos e pipelines, só ela cabe.
5. **Etiquetas** (`etiquetas`): cartões (total, só em contatos, só em oportunidades, nos dois, sem nenhum contato) e `abas` "Todas", "Em oportunidades" e "Só em contatos" com `tabela` (etiqueta, onde, contatos com ela, pipelines das oportunidades); antes e depois se a escrita foi padronizada. **Motivos de perda** (`motivos`): `tabela` (motivo, pipeline, perdidas).
6. **Chatbots** (`automacao`): na Front, grupo com "De atendimento" e "De automação" (uma seção cada: cartões total, publicados, em rascunho, e a tabela nome, publicado, canais, time padrão, alterado em e "No sistema antigo" com `{texto: "Abrir", link}` = endereço da conta + `caminho_na_tela`, quando o cliente já informou o endereço). Nos outros sistemas, uma seção só, "Chatbots", com a lista que o cliente passou.
7. **Canais** (`canais`): cartões por tipo e a tabela de todos os números e contas (canal, número, tipo, parceiro, ativo, times, modelos aprovados), de `origem_canais`.
8. **Time e carteiras** (`pessoas`): times com quantas pessoas, pessoas com perfil e times, carteiras.
9. **Conferência com os dados** (quando houver) e **Para decidir** (`decidir`): `notas` com `decidir: true`. Perda automática por inatividade, quando houver, vira uma nota com o prazo de hoje, os pipelines e a pergunta da configuração de inatividade do pipeline (nunca "automação a recriar").

Textos curtos, na linguagem do cliente: "pipeline", "etapa", "oportunidade"; nunca "funil" como nome de objeto. Números como número (`1377`), não texto: a página formata em português.
