---
name: worksales-importacao-direta
description: 'Caminho rápido: leva a operação do cliente para a WorkSales do jeito que ela está hoje, sem redesenhar pelo método do Playbook. Faz um de/para simplificado (cada pipeline, etapa, campo e tag do sistema antigo vira o mesmo na WorkSales), uma limpeza mínima e prepara as planilhas no modelo da tela de importação, para o cliente subir. Use quando o cliente disser "quero importar do jeito que está", "só quero subir meus dados", "não quero mudar nada agora", "migração rápida", "depois eu melhoro", ou quando escolher o caminho rápido no início.'
---

# WorkSales Migração: Importar Como Está (v1.0)

## Como conduzir a conversa
**Onde estamos:** Caminho rápido · Importar como está. Mapa deste caminho (marque a etapa atual com ▶ e as concluídas com ✓):
```
1. Preparar e conectar (inclui cadastrar empresa e produtos)
2. De/para simplificado (o que existe hoje e o nome na WorkSales)
3. Montar igual na WorkSales
4. Importar os dados (você sobe na tela de importação, aos poucos)
5. Virar a chave
```

**Abra assim:** "Combinado: vamos levar sua operação do jeito que ela está hoje. Os mesmos pipelines, etapas, campos e tags, com os mesmos nomes. Eu só arrumo o mínimo para a importação funcionar e preparo as planilhas para você subir. Melhorar a estrutura fica para depois, quando você quiser."

**Pergunte, uma por vez:**
1. (Só se o sistema não tiver conector.) Você consegue me passar a lista de funis e etapas, campos e etiquetas de hoje? Pode copiar da tela de configurações. Contatos e negócios eu peço depois, quando a estrutura estiver montada.
2. Os nomes ficam exatamente iguais aos de hoje? (O padrão é sim. Se quiser corrigir só um erro de digitação, me diga qual.)
3. As automações e disparos da WorkSales estão desligados durante a importação?
4. Quem vai subir as planilhas? Precisa ser dono ou administrador da conta WorkSales.

**Quem decide e quem faz:** O cliente aprova o de/para simplificado (uma vez), cada prévia de estrutura e sobe as planilhas na tela de importação. O assistente lê os exports, propõe, monta a estrutura com o "sim" do cliente, prepara as planilhas e confere cada lote.

**Feche assim:** Depois de cada lote, diga o que entrou, o que ficou de fora e por quê, em números, e qual é o próximo lote. No fim, diga que o caminho completo do Playbook continua disponível quando quiserem melhorar.

### Regras de conversa (valem em toda a jornada)
- **Chave, token ou senha nunca passam pelo chat.** Se o cliente colar uma, não use nem teste: avise que ela ficou exposta, peça para revogar e gerar outra, e ofereça o conector com login (botão Conectar) ou a exportação em planilha. A chave do sistema antigo entra só no campo do plugin (`/plugin configure worksales-migracao@worksales`), nunca no chat nem em arquivo do projeto.
- Fale com o cliente em português simples, como um consultor paciente. Explique o porquê de cada passo em uma frase.
- Faça uma pergunta por vez e dê um exemplo de resposta. Se a pessoa não souber, ofereça a opção mais comum e siga.
- Nunca mostre nome de ferramenta, comando, código interno ou nome de gate. Fale do efeito: "vou ler seus pipelines", "salvei o desenho na pasta do projeto".
- Antes de qualquer mudança na WorkSales, mostre a prévia em palavras simples e espere um "sim" claro para aquela prévia.
- Ao abrir e ao fechar, diga onde o projeto está no mapa da jornada (veja a skill `worksales-migracao-orquestrador`).
- Registre cada aprovação do cliente no estado do projeto com nome e data. Aprovação é a pessoa dizer, por escrito no chat, que concorda.

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave, no bloco `onde_parou` do `estado_do_projeto.yaml`, só a entrada desta conversa (skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Objetivo e quando usar
Levar a operação atual para a WorkSales sem nivelar pelo método do Playbook. **Não** use as skills `worksales-nivelamento-processo` e `worksales-templates-biblioteca` neste caminho. Use quando o cliente escolher o caminho rápido no orquestrador ou pedir para importar como está.

## O que fica igual e o mínimo que muda
**Fica igual:** nomes e ordem de pipelines e etapas, campos personalizados (com as mesmas opções), tags, responsáveis e datas originais.

**O mínimo que muda, porque a importação exige ou porque protege o cliente (explique em uma frase cada):**
- Telefone no formato internacional (`+55` + DDD + número, com o 9º dígito no celular) e e-mail em minúsculas, sem espaços.
- Duplicados exatos (mesmo e-mail ou mesmo telefone) viram um cadastro só. Conflito de verdade (dois donos, dados que brigam) vai para o cliente decidir.
- Etapas que só dizem o resultado ("Ganho", "Perdido", "Fechado") viram a **situação** do card (ganho ou perdido), que é como a WorkSales guarda o resultado. As outras etapas ficam com o mesmo nome.
- Quem pediu para não receber mensagens entra protegido. Nunca descartar.
- O código de cada registro no sistema antigo é preservado, para ligar contato, negócio e conversa.

**Dicas, sem travar:** se notar algo que o Playbook mudaria (uma pipeline por produto, tag duplicando etapa, campo de texto livre com muitas grafias), mencione no máximo 3 pontos, em uma linha cada, como sugestão para depois. Não insista e siga o caminho rápido.

## Passo a passo executável
1. **Conexões:** se ainda não foram testadas, chame `worksales-migracao-setup`.
2. **Ler a estrutura da origem e o destino (somente leitura; sem exportação de contatos, negócios ou conversas ainda):** com a chave no campo do plugin, ler direto com as ferramentas `origem_*` (ver `worksales-migracao-setup/references/origem-por-chave.md`). listar pipelines, etapas, campos, tags, responsáveis e volumes da origem. Ler na WorkSales o que já existe (`crm_pipeline_read`, `crm_account_catalog_read`, `worksales_painel_consultar` com `field_catalog_context`) para não duplicar.
3. **De/para simplificado (aba `de_para` da `controle_migracao.xlsx`, e as abas `pipelines`, `campos` e `tags` com a estrutura igual à de hoje, para o cliente ver tudo cruzado: etapas de cada pipeline, campos de Contato ou de Oportunidade e onde cada etiqueta entra):** uma linha por item, preenchendo `tipo_antigo` (pipeline, etapa, campo, tag ou responsável), `objeto_antigo` (nome de hoje), `objeto_novo` (nome na WorkSales), `decisao` (criar, já existe ou vira situação do card) e `regra_transformacao` (observação); as outras colunas ficam vazias neste caminho. O padrão é o nome na WorkSales igual ao de hoje. Mostre em tabela curta, peça um "sim" único e registre o gate `depara_simples_aprovado`.
4. **Montar igual (uma prévia por bloco, com ok explícito):** pipelines e etapas com `crm_pipeline_structure_save` / `crm_pipeline_stages_propose`; campos com `crm_custom_field_create`; motivos de perda que já existiam com `crm_loss_reason_create`. Com muitos campos ou tags, a alternativa é entregar `modelo-fields.csv` e `modelo-tags.csv` preenchidos para o cliente importar pela tela (tipos Campos personalizados e Tags). Reler tudo e fechar `estrutura_criada`.
5. **Pedir a exportação e preparar as planilhas** (só agora, com a estrutura montada): pedir ao cliente para exportar contatos, negócios e, se for levar, conversas, e salvar em `1_sistema_antigo/` (o conector lê só a estrutura). Depois, usar o cabeçalho exato dos modelos em `assets/modelos-importacao/` da skill `worksales-higienizacao-carga` e as regras de formato de `references/regras-dedup-e-layouts.md` dessa skill (ponto e vírgula, aspas, datas ISO com fuso, `source_pipeline`/`source_stage` com o nome exato já criado). Separar em teste pequeno, piloto (50 a 200) e restante. Salvar em `2_importacao_worksales/` com os nomes numerados na ordem de subida e partes de 19 mil linhas (nunca mais de 19.950) e até 10 MB (regras em `worksales-migracao-setup/references/pasta-do-projeto.md`, seção Planilhas de importação). Registrar cada arquivo e as contagens esperadas na aba `importacoes` da `controle_migracao.xlsx`.
6. **Importar, feito pelo cliente:** seguir o roteiro da skill `worksales-execucao-assistida` (Contatos › Importações › Nova importação; Contatos, depois Oportunidades, depois Conversas). Ler cada resultado com `crm_import_read`, conferir na tela com o cliente e fechar `piloto_aprovado` depois do piloto.
7. **Virar a chave:** chamar `worksales-validacao-golive` para conferir os números e decidir a virada.

## Regras invioláveis
- **A importação de dados é do cliente, pela tela de importação. Nunca importar dados pelo MCP** (`crm_import_contacts_start` ou escrita do painel `crm_import`).
- **Nunca chamar `worksales_confirmar` ou `worksales_painel_confirmar` sem aprovação explícita daquela prévia.**
- Não redesenhar a estrutura por conta própria: neste caminho, o cliente manda nos nomes.
- Nunca descartar quem pediu para não receber mensagens. Nunca inventar datas, valores ou donos.
- Nenhuma automação, sequência, campanha ou mensagem ativa durante a importação.

## Critérios de aceite (Definition of Done)
- Aba `de_para` da `controle_migracao.xlsx` aprovada (gate `depara_simples_aprovado`).
- Estrutura igual à de hoje criada e relida (gate `estrutura_criada`).
- Planilhas no modelo oficial, teste pequeno e piloto importados pelo cliente e conferidos (gate `piloto_aprovado`).
- Cliente sabe que pode seguir o caminho completo depois.

## Próxima skill recomendada
- Após o último lote: `worksales-validacao-golive`. Para melhorar a estrutura depois: `worksales-nivelamento-processo`.
