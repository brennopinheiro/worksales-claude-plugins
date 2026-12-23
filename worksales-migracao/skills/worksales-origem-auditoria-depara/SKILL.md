---
name: worksales-origem-auditoria-depara
description: 'Faz o raio-x da estrutura do CRM antigo (pipelines, etapas, campos, etiquetas, usuários e motivos de perda, já lidos no setup), mostra a sujeira de estrutura e decide, item por item, o que vai para a WorkSales, como se transforma e o que fica para trás. Use quando o cliente disser "o que eu faço com as colunas e tags antigas", "raio-x do sistema antigo", "vou migrar do HubSpot/RD/Pipedrive/ActiveCampaign/Kommo", ou depois que o desenho da casa nova foi aprovado.'
---

# WorkSales Migração: Auditoria de Origem e De/Para (v1.0)


**Caminho escolhido (leia antes de tudo):** leia `caminho` no `estado_do_projeto.yaml`. Se estiver vazio, não siga: faça a pergunta da decisão exatamente como está em `worksales-migracao-orquestrador/references/decisao-de-caminho.md` (sem recomendar nenhuma opção), grave a resposta em `caminho` (`completo` ou `importar_como_esta`) e anote no `LEIA-ME.md`. Nunca force o de/para. Esta skill é do caminho "reorganizar (de/para)": se `caminho` for `importar_como_esta`, não rode; diga que no caminho "manter como está" esta etapa não existe e indique abrir uma conversa nova nesta pasta com `/worksales-migracao:importacao-rapida`. Se o cliente quiser trocar de caminho, siga a seção "Mudar de caminho ou de ideia depois" de `worksales-nivelamento-processo`.

**Confira a leitura antes do de/para:** abra a aba `inventario_origem` e confira se tem **cada etapa de cada pipeline em linha própria**, os campos de contato e de oportunidade (os personalizados e os nativos, como UTMs, origem, valor e responsável) **com os valores usados em `valores_distintos`**, as etiquetas e as carteiras (quando o sistema tem). Se faltar algo (por exemplo, só a contagem de etapas, ou campos sem os valores), não comece o de/para: com conexão, leia de novo as pipelines com as etapas, os campos e as etiquetas e regrave a aba, uma linha por etapa; sem conexão, peça ao cliente só o que falta, uma pergunta por vez. Diga em uma linha o que faltava e que já completou. Projeto de versão anterior com a pasta `1_sistema_antigo/leitura/` cheia de CSVs: passe o conteúdo deles para a aba (uma linha por item; as etapas, que esses arquivos não têm, leia de novo), diga ao cliente que a estrutura agora fica só na planilha e que a pasta `leitura` pode ser apagada por ele.

**Carteiras:** se o sistema antigo tem carteiras (na Front, cada contato fica na carteira de um vendedor ou grupo), elas entram no de/para. Primeiro confirme com o cliente se ele usa carteirização de verdade (o contato tem dono: quem atendeu volta a atender quando ele retorna), porque a leitura mostra que as carteiras existem e quantos contatos têm, não como a regra é usada no dia a dia. Exemplo de pergunta: "Quando um cliente que já foi atendido volta, ele cai de novo com a mesma pessoa?". Se não usa, as carteiras ficam registradas e não viram nada na WorkSales. Se usa: na WorkSales a carteira fica **dentro do time**; para cada carteira, pergunte de qual time ela é e quem cuida dela, e anote na aba `times` (coluna `carteira`) e na `de_para` (`tipo_antigo` carteira). Nunca deixe o campo Carteiras de fora por parecer vazio sem conferir a leitura das carteiras. Como os contatos entram na carteira certa na importação ainda está em aberto: não prometa, diga que o cliente pode perguntar ao time WorkSales.

**Campos de texto que são listas:** quando a aba `inventario_origem` (ou a leitura) mostrar um campo de texto com poucos valores que se repetem ("texto hoje, parece lista"), por exemplo o que chega de um seletor de outra plataforma por webhook, proponha criar na WorkSales um campo de **lista** com essas opções (as grafias diferentes do mesmo valor viram uma opção só, e o de/para dos valores fica na aba `de_para`). Vale nos dois caminhos, porque não muda a operação, só guarda o dado do jeito certo. Mostre as opções com a quantidade de cada uma e peça o ok do cliente.

## Como conduzir a conversa
**Onde estamos:** Etapa 3 · Fazer o de/para.

**Abra assim:** "A leitura do seu sistema antigo já foi feita no começo. Agora vamos olhar a estrutura dele (pipelines, etapas, campos e etiquetas), sem mudar nada lá. Vou te mostrar o que está sujo na estrutura e, para cada coisa, propor um destino na casa nova: levar como está, transformar, juntar com outra, guardar fora ou descartar."

**Pergunte, uma por vez:**
1. (Só se a aba `inventario_origem` estiver vazia.) Você consegue me passar a lista de pipelines e etapas, campos e etiquetas de hoje? Pode copiar da tela de configurações. Contatos e oportunidades ficam para depois, na importação.
2. Quem do time usa esse sistema no dia a dia e pode me explicar o que significa cada coluna e tag estranha?
3. Tem alguma informação que vocês consideram sagrada e não pode se perder?

**Quem decide:** O cliente (dono do negócio) aprova o mapa de/para. Antes de aprovar, mostre ao cliente as transformações delicadas: etapas de espera, pipelines por campanha, tags de estado e opt-outs.

**Traduza os termos quando aparecerem:**
- **De/para**: a tabela que diz "isto do sistema antigo vira aquilo na WorkSales".
- **Sujeira** (nesta etapa, só de estrutura): etapas de espera ("Aguardando", "Follow-up"), etiquetas que marcam estado em vez de marco, campos duplicados ou quase vazios. Duplicados e telefones são de outra etapa (5), com os dados.
- **Anti-padrão**: um jeito de organizar que parece prático mas atrapalha (ex.: coluna "No-show").

**Feche assim:** Resuma em números ("são 4 pipelines com 31 etapas, 46 campos e 23 tags; 23 tags viram 6 campos e 9 etiquetas") e peça a aprovação do mapa. Com o "sim", diga: "Esta parte acabou. Abra uma conversa nova nesta mesma pasta e mande `/worksales-migracao:montar`."

### Regras de conversa (valem em toda a jornada)
- **Chave, token ou senha nunca passam pelo chat.** Se o cliente colar uma, não use nem teste: avise que ela ficou exposta, peça para revogar e gerar outra, e peça para gerar outra chave e colocá-la no campo do plugin. Se não der, siga com a estrutura (pipelines, etapas, campos, etiquetas) passada pelo cliente; contatos, oportunidades e conversas só na etapa 5. A chave do sistema antigo entra só no campo do plugin (`/plugin configure worksales-migracao@worksales`), nunca no chat nem em arquivo do projeto.
- Fale com o cliente em português simples, como um consultor paciente. Explique o porquê de cada passo em uma frase.
- Faça uma pergunta por vez e dê um exemplo de resposta. Se a pessoa não souber, ofereça a opção mais comum e siga.
- Nunca mostre nome de ferramenta, código interno ou nome de gate. Os comandos que o cliente digita (`/worksales-migracao:...`) podem e devem ser mostrados. Fale do efeito: "vou ler seus pipelines", "salvei o desenho na pasta do projeto".
- Antes de qualquer mudança na WorkSales, mostre a prévia em palavras simples e espere um "sim" claro para aquela prévia.
- Ao abrir e ao fechar, diga onde o projeto está no mapa da jornada (veja a skill `worksales-migracao-orquestrador`).
- Registre cada aprovação do cliente no estado do projeto com nome e data. Aprovação é a pessoa dizer, por escrito no chat, que concorda.

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. **Trava extra:** sem o gate `planta_aprovada`, pare: explique que primeiro se desenha a casa nova e indique a conversa "Empresa, operação e times" ("abra uma conversa nova nesta mesma pasta e mande `/worksales-migracao:empresa`"). Se o cliente mandar uma exportação de contatos, oportunidades ou conversas, guarde em `1_sistema_antigo/` sem abrir e avise que ela só é usada na etapa 5. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave no `estado_do_projeto.yaml` só a entrada `onde_parou.raio_x_depara` (relendo o arquivo na hora e trocando só essa entrada; nunca salve a partir de uma cópia lida antes) com skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a lista que ele copiar da tela de configurações ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Base no playbook
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap02-onde-isso-mora.md`, `references/cap12-anti-padroes.md`, `references/cap15-migracao.md`, `references/cap09-plano-de-tags.md`. Se um resumo desta skill divergir do playbook, vale o playbook, exceto nas regras do plugin: ordem dos dados (estrutura antes, contatos e oportunidades só na etapa 5), importação feita pelo cliente na tela, nunca pedir print e nunca chave no chat. Nessas, vale o plugin.

## Objetivo e quando usar
Auditar a estrutura do CRM de origem (sem dados de pessoas), barrar mapeamentos 1 para 1 que transportam bagunça e produzir a matriz de/para transformacional assinada pelo negócio. Use na Etapa 3 (conversa "Raio-x e de/para", comando `/worksales-migracao:raio-x`), somente após o gate `planta_aprovada`.

## Pré-requisitos e entradas
- Gate `planta_aprovada` fechado e pasta `3_documentos/planta_casa_nova/` completa.
- A estrutura do CRM de origem na aba `inventario_origem` (pipelines, etapas, campos, tags, usuários, motivos de perda e quantidades), lida no setup pelo conector ou listada pelo cliente. Sem exportação de contatos, oportunidades ou conversas: ela só vem na etapa 5.
- Abas `pipelines`, `campos`, `tags`, `motivos_perda` e `times` da `controle_migracao.xlsx` preenchidas e aprovadas (`planta_aprovada`).
- Entrevistas curtas com quem opera o CRM antigo para validar o significado real de colunas e tags.

## Passo a passo executável
1. **Usar a leitura do setup:** a estrutura já está na aba `inventario_origem`. Só complete o que faltar, e só estrutura e contagens: se a origem for outra conta WorkSales, `crm_pipeline_read` e `worksales_painel_consultar` (`field_catalog_context`, `contact_tag_usage`); se for Front, Kommo, Clint, Datacrazy, RD Station CRM ou Pipedrive com `origem_conexao` mostrando o sistema conectado, as ferramentas `origem_*` de estrutura (lista em `worksales-migracao-setup/references/origem-por-chave.md`), gravando o lido na mesma aba. **Nunca use `origem_amostra`** nem ferramentas que leem contatos, oportunidades, notas ou conversas nesta etapa. Para outro CRM externo, use a lista que o cliente passou. Se a aba estiver vazia, pergunte a estrutura (pergunta 1).
1b. **Mapa entre pipelines:** se o conector tiver `origem_fluxo_pipelines` (hoje, Front), chame e mostre ao cliente as passagens de contatos de um pipeline para outro: quantos contatos, quantas vezes a oportunidade anterior já estava fechada, quantas ficaram abertas nos dois, o motivo de perda mais comum e os dias entre uma e outra. São só contagens, numa amostra (os números são o mínimo). Pergunte se cada passagem com volume é de propósito e anote em `4_registros/caminho_entre_pipelines.md`. Isso explica como a operação está montada e ajuda a decidir pipelines, etapas e automações. No caminho "manter como está", só mostre e anote. Sem o conector, esse mapa sai da conferência com os dados (ponto 11 de `references/conferencia-com-dados.md`): não antecipe a exportação para isso, siga o de/para com a estrutura.
1b2. **Chatbots e automações:** se o conector tiver `origem_chatbots` (hoje, Front), chame e mostre quantos são de atendimento e de automação, quais estão publicados, canais e time. Grave já na aba `fluxos` (uma linha por chatbot, como no passo 1b da `worksales-migracao-fluxos-ia`): é a lista do que recriar no Flow Builder. Sem o conector (Clint e outros), pergunte ao cliente quais chatbots e automações existem e anote igual.
1c. **Resumo visual:** gere o relatório em HTML com a identidade da WorkSales (`references/relatorio-html.md`, modelo em `assets/raio_x.html`) em `3_documentos/raio_x/raio_x.html` e abra para o cliente. Atualize depois da conferência com os dados.
2. **Preencher a aba `inventario_origem` da `controle_migracao.xlsx`:** listar todo objeto antigo com tipo, onde fica (`fica_no`: `Contato`, `Oportunidade`, `Empresa` ou `-`), pipeline onde aparece, volume, percentual de preenchimento e valores distintos. A WorkSales não tem cadastro de Empresa: o nome da empresa vira o campo de contato `company`, e o resto do que está em Empresa vira campo de contato ou é descartado. A sujeira desta etapa é de estrutura: etapas de espera, etiquetas de estado, campos duplicados ou quase vazios. Duplicados e telefones são tratados na etapa 5 (`worksales-higienizacao-carga`), com os dados exportados.
3. **Passar cada objeto no teste rápido e no detector de anti-padrões** (ver `references/regras-anti-padroes-depara.md`):
   - Etapas "No-show", "Reagendou", "Follow-up", "Aguardando" -> viram evento, campo de contagem ou tarefa.
   - Etapas "MQL", "SQL", "Cliente" -> viram a coluna `estagio_jornada` da aba `pipelines` (3 camadas), nunca etapa com nome de ciclo de vida.
   - Pipeline por campanha/lançamento ou vendedor -> vira campo `campanha_ativa` + tag `campaign_prd_<sigla>*` ou responsável da Oportunidade (aba `times`), ou o Modelo Híbrido de Lançamento.
   - Tags transitórias/com expiração, perfil, origem ou opt-out -> viram campos de lista fechada, origem nativa ou privacidade do contato (como a lista de opt-out entra: a confirmar com o time WorkSales).
4. **Montar a aba `de_para` da `controle_migracao.xlsx`**, uma linha por par origem → destino (um item antigo que vai para dois destinos ocupa duas linhas): `objeto_antigo`, `tipo_antigo`, `pipeline_antigo`, `volume`, `decisao` (`migrar como está`, `transformar`, `juntar com`, `arquivar` ou `descartar`), `objeto_novo` (o nome exato de uma linha das abas `pipelines`, `campos`, `tags`, `motivos_perda` ou `times`, etapa no formato "Vendas › Proposta enviada"; vazio se arquivar ou descartar), `tipo_novo` (a categoria: pipeline, etapa, campo, tag, motivo de perda, usuário, privacidade, situação da oportunidade ou tarefa), `regra_transformacao`, `exemplo`, `dono_aprovador`, `status`, `status_existencia` (`existe`, `existe_diferente`, `proposto`) e `substituto_hoje`.
   - Destinos que não são linha de nenhuma aba (privacidade do contato, situação da oportunidade como ganho/perdido/aberta, tarefa): `objeto_novo` vazio, `tipo_novo` com a categoria e o destino descrito em `regra_transformacao`.
   - `exemplo` é um valor da lista ou um exemplo ilustrativo ("Preço alto" → `preco_fora_orcamento`), nunca dado de uma pessoa.
   - Na aba de destino, a coluna `veio_de` recebe o nome antigo (vários separados por "; "), para o cruzamento ficar dos dois lados. Preencher `veio_de` nas abas aprovadas é só rastreio e não muda o desenho. Se o de/para mostrar que o desenho precisa mudar (uma etapa, campo ou etiqueta a mais ou a menos), isso reabre `planta_aprovada`: ajuste com o cliente na conversa de desenho e peça um novo "sim" antes de seguir.
4b. **Etiquetas:** pergunte se o cliente quer padronizar a escrita e juntar as repetidas, como em `references/padronizar-etiquetas.md`; no caminho "reorganizar" o plano de tags do Playbook pode trocar também o nome.
5. **Tratar destinos que ainda não existem no produto:** marcar diário de eventos, o estágio `oportunidade` no ciclo de vida e escrita em campo personalizado no Flow Builder como `proposto`/`existe_diferente`, indicando o contorno de hoje em `substituto_hoje`.
6. **Submeter para assinatura do negócio** (gate `depara_assinado`).
7. **Conferir o de/para com os dados, antes de criar qualquer coisa na WorkSales** (gate `depara_conferido_com_dados`): pedir a exportação de contatos e oportunidades e conferir o de/para com todos os registros, como em `references/conferencia-com-dados.md`. A WorkSales não precisa estar conectada.

## Regras invioláveis
- **Decisão gravada é do cliente.** Nunca sugira trocar de caminho nem use os números da origem (quantidade de etiquetas, pipelines, negócios) para dizer que a outra opção vale mais. Regra completa em `worksales-migracao-orquestrador/references/decisao-de-caminho.md`.
- Leitura de estrutura é livre; esta skill gera apenas arquivos e **nunca cria, altera, apaga ou envia nada na origem nem na WorkSales** (qualquer mudança real ocorre só a partir da Etapa 4, após aprovação explícita do usuário + releitura pelo MCP).
- Antes do `depara_assinado`, nunca ler contatos, oportunidades ou conversas (nada de `origem_amostra`). Depois dele, a exportação é pedida e lida só para conferir o de/para (passo 7); conversas, só na etapa 5.
- Nunca propor mapeamento 1 para 1 sem checar anti-padrões e o teste rápido dos 7 objetos.
- Nunca migrar tag de opt-out como tag comum (vai para a privacidade do contato; como entra na importação: a confirmar com o time WorkSales).
- Para o cliente, o objeto que anda no pipeline é a **Oportunidade** (nome da tela e do modelo oficial, `entidade = oportunidade`); "card" é sinônimo.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- Aba `inventario_origem` da `controle_migracao.xlsx` com números reais de volume e preenchimento.
- Exportação de contatos e oportunidades pedida só depois do `depara_assinado`, para a conferência com os dados.
- Aba `de_para` da `controle_migracao.xlsx` com 100% dos objetos da origem classificados, uma linha por par origem → destino, sem linha órfã (todo `objeto_novo` preenchido existe com o mesmo nome numa aba de estrutura) e com `status_existencia` + `substituto_hoje`.
- `veio_de` preenchido nas abas de destino, sem mudar o desenho aprovado (ou com `planta_aprovada` reaberta e aprovada de novo).
- Nenhum dado de pessoa na aba `de_para` (coluna `exemplo` só com valores de lista ou ilustrativos).
- Zero anti-padrão aprovado silenciosamente (qualquer exceção exige justificativa escrita e assinatura do dono).
- Gate `depara_assinado` aprovado pelo negócio.
- Gate `depara_conferido_com_dados` fechado: o de/para conferido com todos os contatos e oportunidades, sem ponto em aberto.

## Próxima skill recomendada
- Com `depara_assinado`: montar a WorkSales (`worksales-execucao-assistida`, conversa "Montar e importar"). Diga: "Esta parte acabou. Abra uma conversa nova nesta mesma pasta e mande `/worksales-migracao:montar`." A limpeza dos dados (`worksales-higienizacao-carga`) vem depois, nessa mesma conversa.
