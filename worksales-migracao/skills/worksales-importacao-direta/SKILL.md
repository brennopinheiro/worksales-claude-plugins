---
name: worksales-importacao-direta
description: 'Caminho "manter como está": leva a operação do cliente para a WorkSales do jeito que ela está hoje, sem redesenhar pelo método do Playbook. Faz um de/para simplificado (cada pipeline, etapa, campo e tag do sistema antigo vira o mesmo na WorkSales), uma limpeza mínima e prepara as planilhas no modelo da tela de importação, para o cliente subir. Use quando o cliente disser "quero importar do jeito que está", "só quero subir meus dados", "não quero mudar nada agora", "migração rápida", "depois eu melhoro", ou quando escolher o caminho "manter como está" no início.'
---

# WorkSales Migração: Importar Como Está (v1.0)


**Caminho escolhido (leia antes de tudo):** leia `caminho` no `estado_do_projeto.yaml`. Se estiver vazio, não siga: faça a pergunta da decisão exatamente como está em `worksales-migracao-orquestrador/references/decisao-de-caminho.md` (sem recomendar nenhuma opção), grave a resposta em `caminho` (`completo` ou `importar_como_esta`) e anote no `LEIA-ME.md`. Nunca force o de/para. Esta skill é do caminho "manter como está": se `caminho` for `completo`, não rode; indique a conversa da etapa em que o projeto está (veja `onde_parou`).

**Trocou de caminho nesta conversa?** Se o cliente acabou de escolher "manter como está" depois de começar o outro caminho, faça antes o checklist "Do completo para o rápido" de `worksales-nivelamento-processo` (arquivar o desenho, reabrir o que estava aprovado) e diga em uma linha o que ficou guardado. Depois, se o gate `contexto_aprovado` estiver aberto, a próxima pergunta é a do cadastro da empresa (passo 2), nunca o de/para.

**Confira a leitura antes do de/para:** abra a aba `inventario_origem` e confira se tem **cada etapa de cada pipeline em linha própria**, os campos de contato e de oportunidade (os personalizados e os nativos, como UTMs, origem, valor e responsável) **com os valores usados em `valores_distintos`**, as etiquetas e as carteiras (quando o sistema tem). Se faltar algo (por exemplo, só a contagem de etapas, ou campos sem os valores), não comece o de/para: com conexão, leia de novo as pipelines com as etapas, os campos e as etiquetas e regrave a aba, uma linha por etapa; sem conexão, peça ao cliente só o que falta, uma pergunta por vez. Diga em uma linha o que faltava e que já completou. Projeto de versão anterior com a pasta `1_sistema_antigo/leitura/` cheia de CSVs: passe o conteúdo deles para a aba (uma linha por item; as etapas, que esses arquivos não têm, leia de novo), diga ao cliente que a estrutura agora fica só na planilha e que a pasta `leitura` pode ser apagada por ele.

**Carteiras:** se o sistema antigo tem carteiras (na Front, cada contato fica na carteira de um vendedor ou grupo), elas entram no de/para. Primeiro confirme com o cliente se ele usa carteirização de verdade (o contato tem dono: quem atendeu volta a atender quando ele retorna), porque a leitura mostra que as carteiras existem e quantos contatos têm, não como a regra é usada no dia a dia. Exemplo de pergunta: "Quando um cliente que já foi atendido volta, ele cai de novo com a mesma pessoa?". Se não usa, as carteiras ficam registradas e não viram nada na WorkSales. Se usa: na WorkSales a carteira fica **dentro do time**; para cada carteira, pergunte de qual time ela é e quem cuida dela, e anote na aba `times` (coluna `carteira`) e na `de_para` (`tipo_antigo` carteira). Nunca deixe o campo Carteiras de fora por parecer vazio sem conferir a leitura das carteiras. Como os contatos entram na carteira certa na importação ainda está em aberto: não prometa, diga que o cliente pode perguntar ao time WorkSales.

**Campos de texto que são listas:** quando a aba `inventario_origem` (ou a leitura) mostrar um campo de texto com poucos valores que se repetem ("texto hoje, parece lista"), por exemplo o que chega de um seletor de outra plataforma por webhook, proponha criar na WorkSales um campo de **lista** com essas opções (as grafias diferentes do mesmo valor viram uma opção só, e o de/para dos valores fica na aba `de_para`). Vale nos dois caminhos, porque não muda a operação, só guarda o dado do jeito certo. Mostre as opções com a quantidade de cada uma e peça o ok do cliente.

## Como conduzir a conversa
**Onde estamos:** Caminho "manter como está" · Importar como está. Mapa deste caminho (marque a etapa atual com ▶ e as concluídas com ✓):
```
1. Preparar e conectar, e cadastrar a empresa e os produtos
2. De/para simplificado (o que existe hoje e o nome na WorkSales)
3. Montar igual na WorkSales
4. Importar os dados (você sobe na tela de importação, aos poucos)
5. Virar a chave
```

**Abra assim:** "Combinado: vamos levar sua operação do jeito que ela está hoje. Os mesmos pipelines, etapas, campos e tags, com os mesmos nomes. Eu só arrumo o mínimo para a importação funcionar e preparo as planilhas para você subir. Melhorar a estrutura fica para depois, quando você quiser."

**Pergunte, uma por vez:**
1. (Só se o sistema não tiver conector.) Você consegue me passar a lista de pipelines e etapas, campos e etiquetas de hoje? Pode copiar da tela de configurações. Contatos e negócios eu peço depois, quando a estrutura estiver montada.
2. Os nomes ficam exatamente iguais aos de hoje? (O padrão é sim. Se quiser corrigir só um erro de digitação, me diga qual.)
3. Cada responsável de hoje já tem usuário na WorkSales, com o mesmo e-mail? (Sem isso, os contatos e oportunidades dele entram sem dono.)
4. As conversas antigas existem onde, de fato: no sistema antigo, só no WhatsApp do celular ou no provedor do WhatsApp? E elas vêm para a WorkSales, ficam guardadas fora ou ficam para trás?
5. As automações e disparos da WorkSales estão desligados durante a importação?
6. Quem vai subir as planilhas? Precisa ser dono ou administrador da conta WorkSales.

**Quem decide e quem faz:** O cliente aprova o de/para simplificado (uma vez), cada prévia de estrutura e sobe as planilhas na tela de importação. O assistente lê os exports, propõe, monta a estrutura com o "sim" do cliente, prepara as planilhas e confere cada lote.

**Feche assim:** Depois de cada lote, diga o que entrou, o que ficou de fora e por quê, em números, e qual é o próximo lote. No fim, diga que o caminho "reorganizar (de/para)" do Playbook continua disponível quando quiserem melhorar.

### Regras de conversa (valem em toda a jornada)
- **Chave, token ou senha nunca passam pelo chat.** Se o cliente colar uma, não use nem teste: avise que ela ficou exposta, peça para revogar e gerar outra, e peça para gerar outra chave e colocá-la no campo do plugin. Se não der, siga com a estrutura (pipelines, etapas, campos, etiquetas) passada pelo cliente; contatos, oportunidades e conversas só na etapa 5. A chave do sistema antigo entra só no campo do plugin (`/plugin configure worksales-migracao@worksales`), nunca no chat nem em arquivo do projeto.
- **Para o sistema antigo, só as ferramentas de leitura do plugin** (as que começam com `origem_`). Nunca use outro conector do sistema antigo que esteja instalado. Erro de permissão numa leitura não se repete: diga ao cliente o que não deu para ler e siga sem. Se precisar de algo que uma ferramenta já devolveu (por exemplo, depois que a conversa foi resumida), leia de novo com a ferramenta ou use a aba `inventario_origem`; nunca leia os arquivos internos da conversa.
- **Decisão do projeto fica na pasta do projeto** (planilha, `estado_do_projeto.yaml` ou `3_documentos/`), nunca na memória do assistente: outra conversa ou outra pessoa do time precisa achar ali. Ex.: o padrão de escrita das etiquetas fica na aba `tags` e no `LEIA-ME.md`.
- Fale com o cliente em português simples, como um consultor paciente. Explique o porquê de cada passo em uma frase.
- Faça uma pergunta por vez e dê um exemplo de resposta. Se a pessoa não souber, ofereça a opção mais comum e siga.
- Nunca mostre nome de ferramenta, código interno ou nome de gate. Os comandos que o cliente digita (`/worksales-migracao:...`) podem e devem ser mostrados. Fale do efeito: "vou ler seus pipelines", "salvei o desenho na pasta do projeto".
- Antes de qualquer mudança na WorkSales, mostre a prévia em palavras simples e espere um "sim" claro para aquela prévia.
- Ao abrir e ao fechar, diga onde o projeto está no mapa da jornada (veja a skill `worksales-migracao-orquestrador`).
- Registre cada aprovação do cliente no estado do projeto com nome e data. Aprovação é a pessoa dizer, por escrito no chat, que concorda.

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave no `estado_do_projeto.yaml` só a entrada `onde_parou.montar_importar` (relendo o arquivo na hora e trocando só essa entrada; nunca salve a partir de uma cópia lida antes) com skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Objetivo e quando usar
Levar a operação atual para a WorkSales sem nivelar pelo método do Playbook. **Não** use as skills `worksales-nivelamento-processo` e `worksales-templates-biblioteca` neste caminho. Use quando o cliente escolher o caminho "manter como está" no orquestrador ou pedir para importar como está.

## O que fica igual e o mínimo que muda
**Fica igual:** nomes e ordem de pipelines e etapas, campos personalizados (com as mesmas opções), tags, responsáveis e datas originais.

**O mínimo que muda, porque a importação exige ou porque protege o cliente (explique em uma frase cada):**
- Telefone no formato internacional (`+55` + DDD + número, com o 9º dígito só no celular; estrangeiro mantém o DDI; sem DDD vai para o cliente decidir) e e-mail em minúsculas, sem espaços.
- Duplicados exatos (mesmo e-mail ou mesmo telefone) viram um cadastro só, com o mapa de quem virou quem. Conflito de verdade (dois donos, dados que brigam) vai para o cliente decidir.
- Etapas que só dizem o resultado ("Ganho", "Perdido", "Fechado") viram a **situação** da oportunidade (ganho ou perdido), que é como a WorkSales guarda o resultado. As outras etapas ficam com o mesmo nome. A oportunidade fechada entra na última etapa de trabalho em que estava; se a exportação não diz qual, proponha a primeira etapa do pipeline e mostre esse critério na tabela.
- Dois campos ou duas etiquetas que são a mesma coisa com nomes diferentes podem ser juntados (decisão "juntar com"), se o cliente quiser.
- Na WorkSales, etiqueta fica só no contato: as etiquetas das oportunidades vão para o contato, com o nome padronizado e sem repetir. Diga isso ao montar o bloco das etiquetas.
- Campo que existe no contato e na oportunidade com o mesmo sentido (ex.: nível, cargo): siga o ponto 3b de `worksales-origem-auditoria-depara/references/conferencia-com-dados.md`.
- Motivo de perda não tem coluna no modelo de importação: não prometa que entra (a confirmar com o time WorkSales). Não crie por conta própria um campo para guardar o motivo antigo. Se o cliente quiser guardar, ofereça as duas saídas, sem recomendar: (a) o motivo fica só no arquivo exportado do sistema antigo; (b) um campo de lista na oportunidade, com o nome que ele escolher e os motivos como opções (campo personalizado comum, que entra no de/para e nas planilhas como os outros). Oportunidade perdida sem motivo: pergunte se ela recebe um motivo padrão e qual. Perda automática por inatividade: siga o item de inatividade do ponto 8 de `worksales-origem-auditoria-depara/references/conferencia-com-dados.md`.
- Quem pediu para não receber mensagens entra marcado na coluna `opt_out` da planilha de contatos (`1` = não contatar), junto com os outros cadastros de mesmo telefone ou e-mail. Nunca descartar, nunca virar etiqueta comum.
- Contato sem telefone e sem e-mail (e o nome, que é obrigatório): siga a regra da `worksales-higienizacao-carga` (passo 5a) e pergunte ao cliente.
- O código de cada registro no sistema antigo é preservado, para ligar contato, negócio e conversa.

**Dicas, sem travar:** se notar algo que o Playbook mudaria (uma pipeline por produto, tag duplicando etapa, campo de texto livre com muitas grafias), mencione no máximo 3 pontos, em uma linha cada, como sugestão para depois, sem citar o outro caminho nem sugerir trocar. Não insista e siga o caminho "manter como está".

## Passo a passo executável
1. **Conexões:** se ainda não foram testadas, chame `worksales-migracao-setup`. Confira que o `estado_do_projeto.yaml` tem `caminho: importar_como_esta`.
2. **Cadastro da empresa primeiro:** se o gate `contexto_aprovado` estiver aberto, conduza a skill `worksales-contexto-empresa` nesta mesma conversa (no caminho "manter como está", empresa e de/para ficam na mesma conversa) e feche `contexto_aprovado` antes do de/para.
3. **Ler a estrutura da origem e o destino (somente leitura; sem exportação de contatos, negócios ou conversas ainda):** com a chave no campo do plugin, ler direto com as ferramentas `origem_*` (ver `worksales-migracao-setup/references/origem-por-chave.md`): pipelines, etapas, campos, tags, responsáveis e volumes da origem. Ler na WorkSales o que já existe (`crm_pipeline_read`, `crm_account_catalog_read`, `crm_members_read`, `worksales_painel_consultar` com `field_catalog_context`) para não duplicar.
3a. **Mapa entre pipelines e chatbots:** faça os passos 1b, 1b2 e 1b3 de `worksales-origem-auditoria-depara`, só pelo conector; neste caminho, só mostre e anote. **Análise que pede dados antes do "sim" no de/para** (ex.: "quem passa de um pipeline para outro?", "que valores esse campo tem?"): responda com o conector (`origem_fluxo_pipelines`, os valores de `origem_campos`); o que ele não traz fica para a conferência do passo 4b. Nunca peça nem leia exportação de contatos ou oportunidades antes do "sim" no de/para, nem quando o cliente oferecer: diga que ela vem logo depois da aprovação.
3b. **Resumo visual:** gere o relatório em HTML do sistema antigo como em `worksales-origem-auditoria-depara/references/relatorio-html.md` (modelo em `worksales-origem-auditoria-depara/assets/raio_x.html`), salve em `3_documentos/raio_x/raio_x.html` e abra para o cliente.
4. **De/para simplificado (aba `de_para` da `controle_migracao.xlsx`, e as abas `pipelines`, `campos` e `tags` com a estrutura igual à de hoje, para o cliente ver tudo cruzado):** uma linha por item, com `tipo_antigo` (pipeline, etapa, campo, tag ou responsável), `objeto_antigo` (nome de hoje), `objeto_novo` (nome exato na WorkSales, vazio se arquivar ou descartar), `status_existencia` (existe ou proposto), `regra_transformacao` (observação) e `decisao` com um destes valores:
   - `migrar como está` (o padrão: mesmo nome);
   - `transformar` (ex.: etapa "Ganho" vira a situação ganho da oportunidade);
   - `juntar com` (dois campos ou etiquetas que são o mesmo: `objeto_novo` é o que fica; na planilha, as duas colunas viram uma só, com o valor do que fica e, se vazio, o do outro; valores que brigam vão para `2_importacao_worksales/conferencia/conflitos.csv`);
   - `arquivar` ou `descartar`.
   **Etiquetas:** faça a pergunta de padronizar a escrita das etiquetas como em `worksales-origem-auditoria-depara/references/padronizar-etiquetas.md` (opcional, sem recomendar; não é troca de caminho). Se o cliente aprovar, o de/para leva o nome novo de cada etiqueta antiga e as repetidas juntas.
   **Monte de uma vez, não linha a linha:** a regra é mecânica (cada item do `inventario_origem` vira uma linha com o mesmo nome e `migrar como está`; etapa de resultado vira `transformar` para a situação). Se o ambiente tiver Python com openpyxl, rode `python3 scripts/depara_simples.py <pasta do projeto>` (desta skill): ele preenche a `de_para` com o que ainda não está lá, sem apagar nada, e diz quantas linhas entraram. Sem Python, aplique a mesma regra num passo só. Depois ajuste só as exceções (juntar com, arquivar, etiquetas padronizadas, carteiras).
   As outras colunas ficam vazias neste caminho. Mostre em tabela curta, peça um "sim" único e registre o gate `depara_simples_aprovado`. Neste caminho, `depara_simples_aprovado` vale no lugar de `planta_aprovada` e `depara_assinado` para a higienização e a execução.
4b. **Conferir o de/para com os dados, antes de montar** (gate `depara_conferido_com_dados`): com o "sim" no de/para, peça a exportação de contatos e oportunidades e confira o de/para com todos os registros, como em `worksales-origem-auditoria-depara/references/conferencia-com-dados.md`. A WorkSales não precisa estar conectada. Só depois disso peça para conectar a WorkSales e montar.
5. **Donos antes da carga:** cada responsável da origem precisa existir como usuário na WorkSales antes da importação, com o e-mail que vai nas planilhas: `owner_email` nos contatos e `owner_source` nas oportunidades usam o **mesmo e-mail**. Responsável sem usuário: o cliente cria o usuário ou escolhe quem herda a carteira (anotado no de/para, tipo `responsável`).
6. **Montar igual (só com `depara_conferido_com_dados` fechado; uma prévia por bloco, com ok explícito):** pipelines e etapas com `crm_pipeline_structure_save` / `crm_pipeline_stages_propose`; motivos de perda que já existiam com `crm_loss_reason_create`. Inatividade: nos pipelines com `inatividade_dias` preenchido na aba `pipelines`, o cliente liga o tempo de inatividade nas configurações do pipeline, com os dias anotados; diga qual pipeline e quantos dias, e confira com ele depois. Campos e tags por **um** caminho só: pela ferramenta agora (`crm_custom_field_create`) **ou** pelos arquivos `01_campos.csv` e `02_tags.csv` na tela, nunca os dois. **Rodízio e distribuição:** não ligue (nem deixe o cliente ligar) a distribuição automática nos pipelines que vão receber a carga antes de a importação terminar; as oportunidades sem dono seriam distribuídas para o time. Se já estiver ligada num pipeline da carga, avise. Reler tudo e fechar `estrutura_criada`.
7. **Histórico de conversas:** antes de preparar conversas, confira o gate `historico_mensagens_decidido` (frente A, `/worksales-migracao:canais`). Se estiver aberto, siga sem o arquivo de conversas e grave `pendente_do_cliente: "decidir histórico de conversas na conversa de canais"`. Só gere `05_conversas_*` se a decisão for trazer e se as conversas existem de fato no export do sistema antigo (conversa que só está no celular ou no provedor do WhatsApp não vem nesse export).
8. **Antes de importar:** provar automações desligadas e guardar o backup do destino (se a conta já tiver dados), como no passo 1 da `worksales-execucao-assistida` (backup em `2_importacao_worksales/conferencia/`, só contagens em `4_registros/`).
9. **Preparar as planilhas** (com a estrutura montada; se as etiquetas foram padronizadas, troque os nomes nos arquivos como em `worksales-origem-auditoria-depara/references/padronizar-etiquetas.md`): use a exportação da conferência (passo 4b). Peça de novo só se ela tiver mais de 48 horas ou o cliente tiver mexido no sistema antigo; conversas, se decidido, são pedidas agora. Depois seguir a `worksales-higienizacao-carga` (modelos em `assets/modelos-importacao/` e regras em `references/regras-dedup-e-layouts.md`): telefone, dedup com `2_importacao_worksales/conferencia/mapa_merge.csv`, consolidação das colunas "juntar com", consentimento à parte, teste e piloto tirados das partes finais, partes cortadas no que vier primeiro (19.000 linhas ou 9,5 MB) e uma linha por arquivo na aba `importacoes` com `tamanho_mb`. Diga ao cliente quantas subidas são. Se a importação da conta aceitar JSON, contatos e oportunidades podem sair nesse formato, que leva também as notas internas e os campos personalizados pelo nome (`worksales-higienizacao-carga/references/formato-json.md`); a planilha continua sendo o padrão.
10. **Importar, feito pelo cliente:** seguir o roteiro da skill `worksales-execucao-assistida` (Contatos › Importações › Nova importação; Contatos, depois Oportunidades, depois Conversas; com arquivo de oportunidades, contatos sempre como **Só contatos**). Ler cada resultado com `crm_import_read`, conferir na tela com o cliente e fechar `piloto_aprovado` depois do piloto.
11. **Carga completa conferida:** com todas as partes importadas, os totais do `crm_import_read` por arquivo batem com a aba `importacoes` (ou cada diferença está explicada). É o critério de entrada do go/no-go, depois de `piloto_aprovado`.
12. **Fim do caminho "manter como está" nesta conversa:** não conduza a virada aqui. Diga: "Esta parte acabou. Abra uma conversa nova nesta mesma pasta e mande `/worksales-migracao:virada`." O delta do Dia D acontece lá.

## Regras invioláveis
- **Decisão gravada é do cliente.** Nunca sugira trocar de caminho nem use os números da origem (quantidade de etiquetas, pipelines, negócios) para dizer que a outra opção vale mais. Regra completa em `worksales-migracao-orquestrador/references/decisao-de-caminho.md`.
- **A importação de dados é do cliente, pela tela de importação. Nunca importar dados pelo MCP** (`crm_import_contacts_start` ou escrita do painel `crm_import`).
- **Nunca chamar `worksales_confirmar` ou `worksales_painel_confirmar` sem aprovação explícita daquela prévia.**
- Não redesenhar a estrutura por conta própria: neste caminho, o cliente manda nos nomes.
- Nunca descartar quem pediu para não receber mensagens, nem gravar essa lista em lote pelo assistente. Nunca inventar datas, valores ou donos.
- Nenhuma automação, sequência, campanha ou mensagem ativa durante a importação.

## Critérios de aceite (Definition of Done)
- Empresa cadastrada (gate `contexto_aprovado`) e aba `de_para` da `controle_migracao.xlsx` aprovada (gate `depara_simples_aprovado`).
- Todos os responsáveis existem como usuários na WorkSales com o mesmo e-mail das planilhas.
- Decisão do histórico de conversas registrada (gate `historico_mensagens_decidido`) ou conversas deixadas de fora por enquanto.
- Estrutura igual à de hoje criada e relida (gate `estrutura_criada`).
- Automações desligadas e backup do destino feito antes da importação.
- Planilhas no modelo oficial, teste pequeno e piloto importados pelo cliente e conferidos (gate `piloto_aprovado`), e carga completa conferida contra a aba `importacoes`.
- Cliente sabe que pode seguir o caminho "reorganizar (de/para)" depois.

## Próxima skill recomendada
- Com a carga completa conferida: o cliente abre uma conversa nova nesta pasta e manda `/worksales-migracao:virada` (`worksales-validacao-golive`). Para melhorar a estrutura depois: `worksales-nivelamento-processo`.
