---
name: worksales-nivelamento-processo
description: 'Desenha com o cliente como a operação comercial vai funcionar na WorkSales (pipelines, etapas, campos, tags, motivos de perda, ciclo de vida, prazos e quem é quem no time) antes de mexer em qualquer dado, sem copiar a bagunça do CRM antigo. Use quando o cliente disser "quero organizar meu comercial", "como monto meus pipelines", "vou começar na WorkSales", "quero migrar mas antes arrumar o processo", ou no início de qualquer implantação ou migração.'
---

# WorkSales Migração: Nivelamento de Processo (v1.0)


**Caminho escolhido (leia antes de tudo):** leia `caminho` no `estado_do_projeto.yaml`. Se estiver vazio, não siga: faça a pergunta da decisão exatamente como está em `worksales-migracao-orquestrador/references/decisao-de-caminho.md` (sem recomendar nenhuma opção), grave a resposta em `caminho` (`completo` ou `importar_como_esta`) e anote no `LEIA-ME.md`. Nunca force o de/para. Esta skill é do caminho "reorganizar (de/para)": se `caminho` for `importar_como_esta`, não rode; diga que no caminho "manter como está" esta etapa não existe e indique abrir uma conversa nova nesta pasta com `/worksales-migracao:importacao-rapida`. Se o cliente quiser trocar de caminho, siga a seção "Mudar de caminho ou de ideia depois" de `worksales-nivelamento-processo`.

## Como conduzir a conversa
**Onde estamos:** Etapa 2 · Mapear a operação.

**Abra assim:** "Antes de levar qualquer dado, vamos desenhar como o seu comercial funciona hoje de verdade. É como planejar a casa nova antes da mudança: assim a bagunça do sistema antigo não vem junto. Leva umas 2 conversas e no fim você aprova o desenho."

**Pergunte, uma por vez:**
1. O que você vende e como a pessoa compra (checkout direto, conversa no WhatsApp, aplicação com call, seleção)?
2. Quem atende em cada momento (você, SDR, closer, CS, suporte)? Depois, pessoa por pessoa: papel, time, em quais pipelines trabalha e de onde recebe leads.
3. Por onde os contatos chegam e quantos por mês, mais ou menos?
4. O que acontece depois da venda (onboarding, acompanhamento, renovação)?
5. Onde hoje mais se perde venda ou se esquece de alguém?

**Quem decide:** O cliente aprova o desenho final da operação. O assistente aplica o teste das 6 coisas ao número de pipelines, ao ciclo de vida e aos campos da Oportunidade e explica o resultado ao cliente.

**Traduza os termos quando aparecerem:**
- **Pipeline**: o caminho que um tipo de atendimento percorre, do começo ao fim.
- **Etapa (coluna)**: um marco que aconteceu, nunca uma espera ("Proposta enviada", não "Aguardando").
- **Oportunidade** (também chamada de card): cada negociação ou atendimento que anda no pipeline.
- **Campo × tag**: campo guarda como a pessoa está agora; tag marca algo que já aconteceu.
- **Ciclo de vida** (coluna `estagio_jornada`): em que ponto da relação a pessoa fica ao entrar na etapa: lead, mql, sql, cliente ou mantem (não muda).
- **Motivo de perda**: lista fechada do porquê não fechou, uma por pipeline.

**Feche assim:** Mostre o desenho em uma tabela curta por pipeline (etapas e o que marca cada uma), os motivos de perda e o quadro do time, e peça a aprovação: "Esse desenho representa como vocês trabalham? Posso marcar como aprovado?".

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

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave no `estado_do_projeto.yaml` só a entrada `onde_parou.empresa_operacao` (relendo o arquivo na hora e trocando só essa entrada; nunca salve a partir de uma cópia lida antes) com skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Base no playbook
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap01-sete-objetos.md`, `references/cap02-onde-isso-mora.md`, `references/cap03-regras-colunas.md`, `references/cap04-reuniao-no-show.md`, `references/cap07-ciclo-de-vida.md`, `references/cap08-campo-contato-card.md`, `references/cap09-plano-de-tags.md`, `references/cap10-modelos-por-funil.md`, `references/cap11-quantas-pipelines.md`, `references/cap12-anti-padroes.md`, `references/cap13-metricas-governanca.md`. Se um resumo desta skill divergir do playbook, vale o playbook, exceto nas regras do plugin: ordem dos dados (estrutura antes, contatos e oportunidades só na etapa 5), importação feita pelo cliente na tela, nunca pedir print e nunca chave no chat. Nessas, vale o plugin.

## Objetivo e quando usar
Desenhar a estrutura ideal da WorkSales a partir dos processos reais do cliente antes de olhar o CRM antigo ("desenhar a casa nova primeiro"). Use na Etapa 2 (conversa "Empresa, operação e times", comando `/worksales-migracao:processo`) de qualquer implantação ou migração no caminho "reorganizar (de/para)".

## Pré-requisitos e entradas
- Modelo de negócio e processos comerciais reais (checkout, WhatsApp, aplicação + call, seleção/mentoria, ascensão, onboarding/CS, lançamentos).
- Estrutura do time (SDR, closer, CS, suporte), tickets, canais de entrada e volumes mensais.
- Acesso de leitura ao destino na WorkSales (para saber o que já existe, nunca como modelo a copiar).

## Passo a passo executável
1. **Ler destino (somente leitura):** consultar `crm_pipeline_read`, `crm_pipeline_setup_read`, `crm_pipeline_folders_read`, `crm_account_catalog_read`, `crm_catalog_read`, `crm_members_read`, `crm_distribution_read` e `worksales_painel_consultar` (`field_catalog_context`, `list_roles`).
2. **Conduzir discovery e gravar `3_documentos/contexto_empresa/discovery.md`:** mapear os processos reais de ponta a ponta, passagens de bastão (SDR -> Closer na mesma pipeline comercial; Closer -> CS/Onboarding encerrando a Oportunidade comercial em Ganho e abrindo Oportunidade nova em pipeline separada) e regra de downsell na call.
3. **Definir quantas pipelines existem pelo Teste das 6 coisas** (ver `references/teste-6-coisas-e-lifecycle.md`): só criar pipeline nova se mudarem processo/etapas, critérios, SLA, time ou ciclo; campanha/lançamento, produto ou vendedor não justificam pipeline. Em lançamento, aplicar o **Modelo Híbrido** (funil pré-pipeline no Contato + pipeline de recuperação opcional sem colunas de Inscrito/Engajado).
4. **Desenhar quem é quem e preencher a aba `times`** (uma pergunta por vez, uma pessoa por vez): pessoa, e-mail de login, papel (SDR, closer, CS, suporte, gestor), time, carteira (se o sistema antigo tem carteiras: na WorkSales a carteira fica dentro do time; use as linhas `carteira` da aba `inventario_origem`), pipelines em que trabalha, de onde recebe leads (a distribuição: formulário, WhatsApp, rodízio entre closers etc.) e o usuário correspondente no sistema antigo (`usuario_antigo`, das linhas `usuario` da aba `inventario_origem`). É isso que a conversa "Empresa, operação e times" entrega. Nada é criado aqui: convites, times e regras de distribuição são criados na Etapa 4 (`worksales-execucao-assistida`), a partir desta aba.
5. **Instanciar templates base** com apoio de `worksales-templates-biblioteca` e **preencher a aba `pipelines` da `controle_migracao.xlsx`**: uma linha por etapa de cada pipeline, com pasta, time dono, o que a oportunidade representa, ordem, `tipo_etapa` (`aberta`, `ganho` ou `perdido`: Ganho e Perdido são linhas com esse tipo, não etapas comuns), quando entra, quando sai, probabilidade (só em vendas), `sla_horas` (inteiro de 1 a 120), campos obrigatórios na etapa, etiquetas que a etapa aplica, `estagio_jornada` e `produto` (o produto que o pipeline vende, com o nome do Catálogo; vazio em atendimento). Detalhes longos (tarefas, roteiros) ficam em `3_documentos/planta_casa_nova/`.
6. **Aplicar o ciclo de vida em 3 camadas:** (1) Conceito no Contato (SQL = aceite e qualificação por vendas, nunca evento de agenda: "Call agendada" fica em `mantem`); (2) Quando nasce a **Oportunidade**; (3) Coluna `estagio_jornada` de cada etapa, só com `lead`, `mql`, `sql`, `cliente` ou `mantem` (1 critério por estágio, nunca 2 estágios na mesma etapa, intermediárias em `mantem`, Ganho em `cliente`, Perdido em `mantem`, nunca regredir). **Nunca usar `pagamento`** (pagamento pendente é etapa da Oportunidade); `oportunidade` não existe na lista: a etapa de proposta fica em `sql` ou `mantem`.
7. **Classificar campos pelo Teste da segunda aplicação e preencher a aba `campos`** (uma linha por campo, nas colunas do modelo oficial de campos: `nome`, `entidade` `contato` ou `oportunidade`, `tipo` da lista da WorkSales (`text`, `number`, `currency`, `date`, `boolean`, `url`, `phone`, `single_select`, `multi_select`, `user`), `opcoes` separadas por "; ", `grupo`, `pipelines`, `etapas` e `obrigatorio_em` no formato "Vendas › Proposta enviada"; mais `quando_preencher` e `status_existencia`; o mesmo nome usado em `campos_obrigatorios_na_etapa` da aba `pipelines`): se o valor continua o mesmo numa segunda compra/aplicação, é **contato** (perfil, ICP, faturamento atual, `status_cliente_prd`, `campanha_ativa`, `estagio_lancamento`); se muda por negociação, é **oportunidade** (dor, urgência, orçamento daquela compra, `produto_aplicacao`, `tipo_fechamento`). `status_existencia`: `existe` (a conta já tem), `existe_diferente` (existe de outro jeito, com contorno) ou `proposto` (será criado).
8. **Aplicar plano de tags do Cap. 9 e preencher a aba `tags`** (nome, pasta e cor como no modelo oficial; o que marca, quem aplica, quando e em qual pipeline e etapa; o mesmo nome usado em `tags_aplicadas_na_etapa`): estado atual = campo de lista fechada; marco histórico = tag cumulativa permanente (nunca removida, nunca expira). Quem não quer receber mensagens nunca vira etiqueta: fica na privacidade do contato (como essa lista entra na importação: a confirmar com o time WorkSales).
9. **Preencher a aba `motivos_perda`**: uma lista fechada por pipeline que tem etapa `perdido`, partindo do padrão da tabela A.6 do playbook (`references/anexo-a-csvs.md`: código, rótulo, definição e ação pós-perda) e ajustando ao vocabulário do cliente. Motivo de perda nunca vira etiqueta nem etapa.
10. **Rodar checklist de aceite do nivelamento** e mostrar ao cliente as abas `pipelines`, `campos`, `tags`, `motivos_perda` e `times` (é isso que ele aprova). Confira o cruzamento: todo campo e etiqueta citado numa etapa existe na sua aba, todo campo de oportunidade diz em qual pipeline aparece, toda pipeline com etapa `perdido` tem motivos e toda pipeline tem time dono. Marque `situacao` = `aprovado` nas linhas aprovadas. Depois, gate `planta_aprovada`.

## Mudar de caminho ou de ideia depois
- **Do caminho "manter como está" para o completo:** grave `caminho: completo`, rode esta skill do começo (o que já foi importado continua na conta) e use a estrutura que já existe na WorkSales só como `status_existencia` (`existe`), nunca como modelo. O de/para do caminho "manter como está" fica guardado como referência.
- **Do completo para o rápido:** grave `caminho: importar_como_esta`, arquive as abas `pipelines`, `campos`, `tags`, `motivos_perda` e `times` (copie para `3_documentos/planta_casa_nova/desenho_arquivado.xlsx` antes de o caminho "manter como está" regravá-las; viram referência para melhorar depois), reabra `planta_aprovada` se estava assinada e indique `/worksales-migracao:importacao-rapida`.
- **Mudar o desenho depois de `planta_aprovada`:** reabra o gate (`planta_aprovada` volta a aberto, com data e motivo no estado do projeto), ajuste só as linhas afetadas, volte a `situacao` delas para `proposto` e peça um novo "sim". Se o de/para já foi assinado, ele também reabre nas linhas que apontam para o que mudou. Linhas que saem do desenho são arquivadas, não perdidas: copie-as para `3_documentos/planta_casa_nova/retirados.md` com data e motivo e só então tire da aba, para a aba mostrar só o desenho em vigor.
- **Se a estrutura já foi criada na WorkSales:** nada se apaga nem se renomeia sem prévia em palavras simples e um "sim" para aquela prévia, na conversa "Montar e importar" (`/worksales-migracao:montar`). Prefira renomear ou arquivar a apagar, e confira antes se há oportunidades ou contatos usando o item.

## Regras invioláveis
- Leitura é livre; **nunca criar, alterar ou apagar** pipelines, campos, tags, motivos de perda, usuários ou times nesta etapa (a criação fica na Etapa 4, sempre após prévia e aprovação explícita + releitura pelo MCP).
- Nunca usar a estrutura atual da conta ou do CRM antigo como modelo.
- Zero anti-padrões (colunas "No-show", "Follow-up", "Aguardando", "MQL", "SQL", pipeline por campanha/vendedor, tag com expiração ou tag de opt-out).
- O objeto que anda no pipeline se chama **Oportunidade** para o cliente (é o nome da tela e do modelo oficial, `entidade = oportunidade`); "card" é sinônimo.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- `3_documentos/contexto_empresa/discovery.md` completo e abas `pipelines`, `campos`, `tags`, `motivos_perda` e `times` da `controle_migracao.xlsx` preenchidas, cruzadas entre si e aprovadas.
- Nenhuma exportação de contatos, oportunidades ou conversas pedida nesta etapa.
- 100% das etapas com ficha completa (`tipo_etapa`, entrada, saída, `sla_horas` de 1 a 120) e time dono por pipeline.
- `estagio_jornada` sem regressão, só com `lead`, `mql`, `sql`, `cliente` ou `mantem`, sem `pagamento` e seguindo as 3 camadas.
- 100% dos campos com `entidade` (`contato` ou `oportunidade`), `tipo` da lista da WorkSales e `status_existencia` (`existe`, `existe_diferente` ou `proposto`) na aba `campos`.
- Motivos de perda em lista fechada por pipeline na aba `motivos_perda`.
- Aba `times` com papel, time, pipelines e distribuição de cada pessoa.
- Gate `planta_aprovada` assinado pelo negócio.

## Próxima skill recomendada
- Se precisa de templates prontos para instanciar: `worksales-templates-biblioteca`.
- Com `planta_aprovada`: diga "Esta parte acabou. Abra uma conversa nova nesta mesma pasta e mande `/worksales-migracao:raio-x`" (skill `worksales-origem-auditoria-depara`).
