> **Neste arquivo:** 1 · Os 3 níveis de extração conforme a plataforma de origem · 2 · Triagem em 4 baldes (antes de traduzir qualquer fluxo) · 3 · Capacidades reais do MCP da WorkSales v1.5.0 · 4 · Quando virar Agente de IA em vez de árvore rígida · 5 · Checklist de migração de automações · 6 · Pré-Pipeline (Flow Builder) × Pipeline (Card): a passagem de bastão + benchmark HubSpot · 7 · Migração de Agentes de IA: do agente antigo para as camadas nativas da WorkSales

## 18 · Migração de automações, chatbots externos e agentes de IA

**Status: Existe hoje, sem importador de chatbot externo**. Não existe importador nativo de chatbot externo na WorkSales: `import_automation_template` é só para templates internos. O MCP v1.5.0 cria automações sempre como rascunho e tem ciclo completo de agentes de IA em rascunho.

Resumo direto: **a estratégia depende de como a plataforma de origem entrega o fluxo**. Quem exporta JSON (API ou arquivo) permite tradução quase direta. O ManyChat, usado por quase todos os clientes, não exporta fluxo em JSON, então entra num caminho híbrido de API pública + navegador. E nem todo fluxo vira fluxo: conversa aberta costuma funcionar melhor como **agente de IA**.

> **Em resumo:** Antes de traduzir um fluxo, extraia a definição dele. Se a plataforma de origem entrega JSON, a tradução é quase direta. Se não entrega (caso do ManyChat), o cliente abre o fluxo na tela dele e descreve as regras, com atenção aos nós que escondem detalhes. E, antes de traduzir, decida se o fluxo ainda é usado.

### 1 · Os 3 níveis de extração conforme a plataforma de origem

| Nível | Plataformas | Como extrair | Esforço |
| --- | --- | --- | --- |
| **Nível 1 · JSON completo** via API ou arquivo | n8n, Make, FrontCRM, Landbot, Chatfuel | **n8n:** REST API `GET /api/v1/workflows?includeParentFolder=true&limit=250` + `GET /api/v1/workflows/{id}`, CLI `n8n export:workflow --all --separate`, ou MCP do n8n. **Make:** blueprint JSON. **FrontCRM:** JSON inline, sem upload de arquivo. **Landbot:** Bots API `v0-alpha` + MCP oficial. **Chatfuel:** Public API GraphQL `flow(flowID)`, que devolve `blocks`, `blockElements` e `connections`. | Baixo na extração; o trabalho está na tradução e na triagem. |
| **Nível 2 · Híbrido** API pública + navegador na interface normal | ManyChat (caso de quase 100% dos clientes) | ManyChat não exporta fluxo em JSON nem na tela nem na API: `getFlows` só devolve `ns`, nome e pasta, e a tela só oferece **Share > Export as PNG** ou link de template de ManyChat para ManyChat. Caminho seguro, sem API interna não documentada e sem raspar cookies: API pública (plano Pro+): `getFlows`, `getTags`, `getCustomFields`, `getBotFields` e `getGrowthTools` para o inventário completo. Limite de 10 a 100 requisições por segundo; estourar pode bloquear por 24h. Triagem dos fluxos ativos com o cliente (em geral 20% a 30% do total). Login assistido do cliente (Meta/2FA/Cloudflare) na tela, com sessão persistente. O cliente abre cada fluxo na tela dele e descreve as regras, uma pergunta por vez, com atenção aos nós que escondem detalhes (condições, External Requests/webhooks, campos, palavras-chave); salvar checkpoint por `flow_ns`. Traduzir para `automation_draft_create` ou `ai_agent_draft_save`, sempre como rascunho. | Médio: o cliente descreve fluxo por fluxo. |
| **Nível 3 · Sem API e sem exportação visual** | Ferramentas fechadas, automações feitas sob medida | Reconstrução guiada: o cliente descreve as regras de negócio (gatilho, condições, ações, mensagens), uma pergunta por vez. | Alto; depende da qualidade da documentação do cliente. |

### 2 · Triagem em 4 baldes (antes de traduzir qualquer fluxo)

Em lotes grandes (ex.: 30 fluxos de n8n ou Make), classifique cada fluxo num dos 4 baldes e crie **1 rascunho por vez**:

#### **[Migra 1:1]**

Fluxo ativo, linear ou com condições simples, cujos gatilhos e ações têm equivalente na WorkSales. Vira rascunho de automação.

#### **[Reescreve como Agente de IA]**

Conversa aberta, muitas ramificações por intenção, FAQ ou qualificação que hoje depende de árvore rígida difícil de manter.

#### **[Mantém fora via webhook]**

Processamento pesado, integração com terceiros sem conector, loops ou código. Continua no n8n/Make e conversa com a WorkSales por `http.request`, `webhook.send` ou `crm.external.received`.

#### **[Descarta]**

Rascunho abandonado, fluxo de campanha encerrada, duplicado ou teste. Registra a decisão no inventário para não voltar a aparecer.

### 3 · Capacidades reais do MCP da WorkSales v1.5.0

#### Automações (flow builder)

- `automation_draft_create`: 1 fluxo por chamada, sempre em rascunho.
- Aceita `graph_json` inline (até 500.000 caracteres) e `graph_patch` (até 200.000 caracteres, para fluxos com mais de 40 nós).
- Limite de **200 nós e 400 arestas** por fluxo.
- `automation_publish` exige aprovação e bloqueia templates de WhatsApp não aprovados.
- **36 gatilhos**, incluindo `crm.external.received`, `automation.schedule_due`, `hotmart.purchase.event`, `crm.form.submitted` e `instagram.comment.received`.
- **39 ações**, incluindo `http.request`, `webhook.send`, `automation.continue_flow`, `data.set_variable`, `data.format`, operações de data e matemática, `agent.handoff` e `conversation.handoff_human`.

#### Limites atuais e contorno

- Sem nós de código (JavaScript/Python).
- Sem iteradores ou loops de array.
- Sem conectores nativos de terceiros além da Hotmart.
- **Contorno:** manter o processamento pesado fora e integrar via `http.request` / `webhook.send`, ou pelo gatilho `crm.external.received`.
- Fluxo que passe de 200 nós precisa ser dividido em fluxos menores ligados por `automation.continue_flow`.

### 4 · Quando virar Agente de IA em vez de árvore rígida

Use agente quando o valor está em entender intenção, responder com base de conhecimento e qualificar em conversa livre. Use automação quando a regra é determinística (gatilho, condição, ação).

| Etapa | Ferramentas do MCP v1.5.0 | Cuidado |
| --- | --- | --- |
| Criar e rascunhar | `ai_agent_create` + `ai_agent_draft_save` (`system_prompt` inline até 131.072 caracteres, `tool_grants`, `channel_policy`, `design_summary`) | Reescrever as instruções pelas boas práticas do CRM novo, não copiar o prompt antigo. |
| Comportamento e conhecimento | `ai_agent_behavior_save`, `ai_agent_skills_save` (até 8 skills), `ai_knowledge_base_save` | Definir escopo, limites e regras de escalonamento humano. |
| Testar | `ai_agent_test_prepare` | Testar com conversas reais representativas antes da virada. |
| Publicar e conectar | `ai_agent_publish`, `ai_agent_channel_connect` (modos `shadow`, `suggest` ou ativo) | Começar em `shadow` ou `suggest`; publicar e ativar só com ok do cliente. Monitorar handoffs nas 2 a 4 semanas de hipercare. |

### 5 · Checklist de migração de automações

- Inventário completo da origem com nível de extração de cada plataforma.
- Triagem em 4 baldes aprovada pelo cliente, com decisão registrada por fluxo.
- Campos, tags e etapas usados pelo fluxo antigo já mapeados no de-para (cap. 15).
- Cada fluxo recriado como rascunho, dentro de 200 nós e 400 arestas.
- Dependências externas (webhooks, integrações) listadas e testadas.
- Automações e agentes mantidos desligados durante a carga e ligados por último, um de cada vez.
- Publicação só com aprovação explícita do cliente.

<a id="pre-pipeline"></a>

### 6 · Pré-Pipeline (Flow Builder) × Pipeline (Card): a passagem de bastão + benchmark HubSpot

> **Regra central:** o pré-pipeline (fluxos de aquecimento, isca, nutrição, escala de consciência) **não cria Card**. Enquanto a pessoa está ali, só existe **Contato**.

| Errado | Certo |
| --- | --- |
| Abrir Card na pipeline comercial para todo lead frio que entra num fluxo de 3 etapas no Flow Builder. Isso entope o Kanban, destrói a taxa de conversão e gera ruído para o time comercial. | Durante o pré-pipeline, o avanço fica no **Contato**: campo `checkpoint_*` (`iniciou`, `p1`, `p2`, `p3`, `completou`, `abandonou`) + `lead_score` / engajamento global + tags cumulativas de marcos (`lm_*`, `webinar_*`). |
| Criar dezenas de tags para marcar em qual pergunta do fluxo a pessoa parou. | Checkpoint é estado atual, então é campo: ele guarda o último passo em que a pessoa parou. A coluna da pipeline mostra o macro estágio do card; o checkpoint mostra o micro passo da conversa. |

#### A passagem de bastão

| Camada | Objeto ativo | Onde fica o avanço | Onde fica a temperatura | O que vira tag |
| --- | --- | --- | --- | --- |
| **1 · Pré-pipeline** (aquecimento, nutrição, escala de consciência) | Só Contato (ainda sem Card) | Campo `checkpoint_*` no Contato | Engajamento / consciência com a marca (`lead_score`, `engagement_recency`, `engagement_frequency`) no Contato | Marcos cumulativos (`lm_*`, `webinar_*`, `topic_*`) |
| **Gatilho de passagem** (qualificação / levantada de mão: bateu o score, aplicou no formulário, pediu call ou iniciou checkout) | O Flow Builder cria o Card | Atualiza `lifecycle_prd` = `mql` no Contato e abre o Card na 1ª coluna | A temperatura inicial daquela oferta passa para o Card | `goal_prd_virou_mql` ou `goal_prd_aplicou` |
| **2 · Dentro da pipeline** (venda ativa) | Contato + Card | Colunas da pipeline (macro) + `checkpoint_*` no Card (micro fluxo comercial) | Temperatura comercial daquela oferta (Quente / Morno / Frio) no Card | `goal_prd_agendou_call`; `cliente_prd` ao ganhar |

Com isso, o Kanban comercial não enche de lead frio em aquecimento, dá para medir abandono passo a passo pelo `checkpoint_*` e fica separada a consciência com a marca (Contato) da intenção de compra daquela oferta (Card).

#### Benchmark de mercado: HubSpot

A HubSpot separa o desenho em três camadas:

1. **Contato**, com Fit Score e Engagement Score. Quem entra num chatflow de WhatsApp ou Instagram cria ou atualiza o contato e a conversa na Inbox.
2. **Conversa / Lead** no Prospecting Workspace, onde o SDR trabalha o aquecimento e a pré-qualificação.
3. **Deal** somente no ramo qualificado do chatflow, quando a pessoa levanta a mão, agenda reunião ou bate o critério.

Para medir onde a pessoa parou, a boa prática continua sendo gravar uma propriedade de checkpoint no contato, nunca tag e nunca um deal falso. Na WorkSales, o campo `checkpoint_*` no Contato cumpre esse papel.

> **Taxa de passagem no Flow Builder da WorkSales:** a versão em produção ainda não tem relatório nativo de taxa de passagem por bloco, mas o recurso já existe no protótipo. Mesmo com a taxa de passagem nativa, o campo `checkpoint_*` continua útil quando se quer retomar a conversa exatamente de onde a pessoa parou ou segmentar uma recuperação cirúrgica para quem travou numa pergunta específica.

#### Jornada × colunas, também no fluxo

O lifecycle não é a coluna, nem no pré-pipeline nem dentro da pipeline. A WorkSales permite configurar a etapa para disparar a mudança do `journey_stage` quando o card entra nela, mas várias colunas podem continuar no mesmo lifecycle, e só a coluna do marco real altera a jornada. O detalhe e o comparativo Errado × Certo estão no [capítulo 7](#ciclo).

<a id="migracao-agentes"></a>

### 7 · Migração de Agentes de IA: do agente antigo para as camadas nativas da WorkSales

| Errado | Certo |
| --- | --- |
| Copiar o “prompt gigante” do CRM antigo, colar tudo num bloco só e ligar o agente em modo autônomo no Dia D. | Desmontar o agente antigo nas camadas nativas da WorkSales e subir pela escada de autonomia: rascunho e Playground, publicar, `shadow`, `suggest` e só então `autonomous`. |

#### Desmontar o agente antigo nas 6 camadas

| # | Camada | Ferramenta do MCP | O que fazer na migração [FATO] |
| --- | --- | --- | --- |
| 1 | Papel, prompt e tom | `ai_agent_draft_save` | Salva o rascunho completo (prompt, modelo, ferramentas, conhecimento, limites e handoff). Separe a instrução de conversa da regra de negócio e do CRM. A amostra de tom do WhatsApp (`ai_agent_design_context_read`) é opcional e só deve ser pedida após consentimento explícito. |
| 2 | Base de conhecimento | `ai_knowledge_base_save` | Tire FAQ, tabela de preços, política e objeções de dentro do prompt e coloque em bases com até 5 fontes de texto ou link por chamada. O agente só usa o conteúdo depois que a fonte é lida. |
| 3 | Skills | `ai_agent_skills_save` | Até 8 Skills por agente, só Skills revisadas, para procedimentos padronizados. Substitui a lista atual e só vale depois de publicar. |
| 4 | Permissões por ferramenta | `tool_grants` em `ai_agent_draft_save` | Define, por ferramenta, se o agente usa sozinho, pede aprovação humana ou não usa. Comece restrito e libere depois da validação. **[A CONFIRMAR]** os nomes exatos dos modos de permissão não aparecem no schema publicado do MCP. |
| 5 | Guardrails e handoff humano | `ai_agent_behavior_save` | Salva a função do agente, o que ele nunca faz (`guardrails`), quando transferir para uma pessoa (`handoff_rules`), a mensagem ao contato na transferência (`handoff_message`) e o time que recebe (`handoff_squad_name`). **[A CONFIRMAR]** o limite de 12 guardrails e 12 regras de handoff não aparece no schema publicado. |
| 6 | Escopo de canal e pipeline | `ai_agent_channel_connect` | Liga o agente publicado a uma conta de WhatsApp (`whatsapp_customer`) ou Instagram (`instagram_customer`, que começa pausado). `fallback_mode`: `human_queue` ou `silent`. `pipeline_name` restringe o agente a contatos com card numa pipeline específica, ou `null` para todas as conversas da conta. |

#### A escada de virada segura em 5 passos

1. **Rascunho + Playground** (`ai_agent_test_prepare`): testar objeções, casos de borda e gatilhos de handoff com 1 a 3 mensagens de teste por vez. Nada sai para contatos.
2. **Publicar** (`ai_agent_publish`): resolver antes os `publish_blockers` mostrados em `ai_agent_lifecycle_read`. Publicar não liga nenhum canal.
3. **Modo `shadow`** (só observa): conectar no canal sem o agente responder ao cliente, para validar como ele reagiria com leads reais.
4. **Modo `suggest`** (copiloto, padrão recomendado): o agente redige e a pessoa revisa antes de enviar.
5. **Modo `autonomous`**: só depois de validar acerto, guardrails e transferência para o time humano. **[FATO]** avançar qualificação, registrar qualificação e corrigir resposta do formulário só agem com o canal em `autonomous`.

Use `ai_agent_lifecycle_read` antes de cada etapa para ler o estado do agente e não inventar nomes de Skills, bases, canais ou times.

<a id="contexto-base"></a>

#### Contexto × Base de Conhecimento e boas práticas de preparação de fontes (Q&A / RAG)

A migração de agentes é a hora de arrumar a base de conhecimento do cliente. Na WorkSales, o agente se apoia em dois lugares diferentes, e misturar os dois cria contradição.

**Tela de Contexto** (`context_read`). **[FATO]** O MCP lê o Contexto em 6 seções: `empresa`, `experts`, `publicos`, `variaveis`, `links` e `regras`. **[RECOMENDAÇÃO]** Trate o Contexto como a fonte única de verdade estruturada da operação.

| Seção do Contexto | O que guarda [FATO] |
| --- | --- |
| `empresa` | Perfil, processos de venda, tom, cadastro, marca e dados institucionais. Os dados institucionais (nome, site, horário, WhatsApp, e-mail, Instagram, endereço, CNPJ) viram as variáveis `{{empresa.*}}`. |
| `experts` | Quem fala pela marca. |
| `publicos` | Perfil do público: `who_is`, `desires`, `pains`, `objections`. Cada público é vinculado a produtos e pode ter critérios sobre campos reais de contato ou card (oportunidade): `descriptive`, `equals`, `number_range` ou `contains_any`. |
| `links` | Links de cada produto, por tipo: Página de vendas, Checkout, Captura, Conteúdo, Afiliado, Entrega, Área de membros, Grupo de WhatsApp, Suporte ou tipo criado pela empresa. |
| `variaveis` | Variáveis da empresa usadas como `{{workspace.chave}}` em mensagens e automações. |
| `regras` | Regras seguidas pelo Operador e pelos agentes em toda conversa. Tipos: `prometer` (nunca prometer), `fazer` (nunca fazer), `sempre`, `pessoa` (passar para uma pessoa quando), `comercial` (limite de desconto até 50, parcelas até 24 ou garantia até 90 dias), `escopo` e `dados`. Texto até 280 caracteres, por produto ou para a empresa toda. |

**Base de Conhecimento** (`ai_knowledge_base_save`). **[FATO]** Aceita fontes de texto (`text`) ou link (`url`), até 5 fontes por chamada, e pode ligar a base ao rascunho de um agente. As fontes entram numa fila de leitura, e o agente só usa o conteúdo depois dessa leitura. **[A CONFIRMAR]** o limite de 60.000 caracteres por fonte de texto não aparece no schema publicado do MCP. **[RECOMENDAÇÃO]** A base guarda conhecimento de consulta sob demanda e não deve duplicar o que já está no Contexto, para nunca existir uma regra do Contexto contradizendo um texto velho da base.

**Boas práticas de preparação dos arquivos**

| Errado | Certo |
| --- | --- |
| Subir o PDF cru da operação antiga, cheio de cabeçalho, rodapé, tabela quebrada e copy institucional. | Transformar o material antigo em arquivos limpos de TXT ou Markdown. |
| Enfiar tudo num arquivão único gigante. | Separar por tema, por exemplo `01_faq_e_objecoes_qa.md`, `02_fichas_produtos_e_entrega.md` e `03_politicas_e_suporte.md`, na faixa prática de 5 a 20 mil caracteres por arquivo, para facilitar a manutenção e reduzir ruído na busca. |
| Duplicar na base preço, parcelamento ou links que já estão no Contexto. | Deixar preço, limites comerciais e links oficiais só no Contexto, e a base apontar para eles. |

- **Q&A (pergunta e resposta)** para FAQ, objeções reais do WhatsApp e dúvidas recorrentes. Cada bloco curto e autocontido, na faixa prática de 100 a 300 palavras, **repetindo o nome do produto ou plano dentro do bloco**, para não perder o contexto quando o trecho for recuperado. A pergunta escrita fica parecida com o jeito que o lead pergunta.
- **Fichas estruturadas curtas em Markdown** para detalhes profundos de produto, entregáveis, cronograma e regras condicionais, também autocontidas por produto.
- **Higiene zero contradição:** atualizar num só lugar. Nunca deixar regra ou preço antigo convivendo com o novo em duas fontes diferentes.

> **[A CONFIRMAR] com a engenharia / produto da WorkSales:** como o motor interno combina Contexto e Base de Conhecimento em tempo de execução. Se os itens do Contexto entram fixos no prompt ou via busca, qual é o tamanho de chunk (fatiamento), quantos trechos voltam na busca e qual prevalece em caso de conflito entre Contexto e Base de Conhecimento.

<a id="prompt-humanizado"></a>

#### Boas práticas de Prompt enxuto, referência à Base de Conhecimento e Conversas Humanizadas (Anti-AI Slop)

Vale para agentes de SDR, Closer, Atendimento e Suporte. Cada ponto separa o que o MCP da WorkSales mostra (**[FATO]**), o que é prática com fonte oficial de engenharia de prompts e RAG (**[FONTE]**), o que é recomendação nossa (**[RECOMENDAÇÃO]**) e o que depende do motor interno (**[A CONFIRMAR]**).

#### 1 · Prompt enxuto, sem virar texto gigante

**[RECOMENDAÇÃO]** O prompt monolítico, com regra de negócio, preço, FAQ e tom de voz tudo junto, fica frágil e difícil de manter: cada mudança mexe num texto enorme e as instruções disputam atenção. **[FONTE]** A Anthropic recomenda system prompts claros, em linguagem simples e direta, na “altitude certa”: nem lógica rígida demais, nem orientação vaga demais. E recomenda começar com um prompt mínimo, adicionando instruções e exemplos conforme os erros aparecem nos testes ([Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).

**[RECOMENDAÇÃO]** Estrutura enxuta, em vez de redação longa:

1. **Papel e objetivo único** (2 a 3 linhas). **[FONTE]** A documentação da Anthropic diz que definir um papel no system prompt foca o comportamento e o tom, e que até uma frase faz diferença.
2. **Fluxo de conversa em passos curtos** (4 a 6 passos: abertura → descoberta/qualificação → resposta/direcionamento → próximo passo ou handoff). **[FONTE]** O guia prático de agentes da OpenAI recomenda quebrar tarefas em passos menores e claros, com cada passo ligado a uma ação específica, e prever casos de borda com ramificações, como o que fazer quando falta uma informação.
3. **Critérios explícitos de decisão:** quando avançar, quando encerrar, quando chamar uma pessoa. Remeta às `handoff_rules` e a `Contexto > Regras` sem repetir tudo no prompt.
4. **Restrições críticas:** o que nunca inventar ou prometer.
5. **3 a 5 exemplos curtos (few-shot) de diálogo real.** **[FONTE]** A Anthropic chama exemplos de uma das formas mais confiáveis de guiar formato, tom e estrutura, recomenda de 3 a 5 exemplos relevantes e diversos, e desaconselha encher o prompt com uma lista enorme de casos de borda. A OpenAI também orienta incluir exemplos de entrada com a saída desejada. **[FONTE]** A xAI (Grok) recomenda colocar o conteúdo estático primeiro: system prompt, exemplos few-shot e documentos de referência no início da entrada formam um prefixo estável, reaproveitado em todos os turnos ([Best practices guide](https://docs.x.ai/developers/model-capabilities/text/best-practices)).

**[FATO] WorkSales, pelo MCP:** as regras globais ficam em `Contexto > Regras`, seguidas pelo Operador e pelos agentes em toda conversa. Os procedimentos reutilizáveis ficam em Skills, até 8 Skills revisadas por agente (`ai_agent_skills_save`). O conteúdo de consulta fica na Base de Conhecimento (`ai_knowledge_base_save`). É essa divisão que deixa o `system_prompt` curto e afiado.

#### 2 · O prompt deve apontar para a Base de Conhecimento e citar nomes de arquivos?

**Sim para “quando consultar” e “o que fazer se não achar”.** **[RECOMENDAÇÃO]** Escreva no prompt os gatilhos de consulta: antes de responder sobre preço, condições, garantia, detalhe de entrega ou objeção, consultar a Base de Conhecimento. Se a resposta não estiver lá, avisar que vai confirmar com o time e nunca improvisar. Isso evita resposta “de cabeça” e evita busca desnecessária em cumprimento simples.

**Cuidado ao citar o nome exato do arquivo** (ex.: `01_faq.md`):

- **[FONTE]** No RAG clássico descrito pela Anthropic, a base é dividida em chunks, geralmente de até poucas centenas de tokens, e a busca traz os chunks mais parecidos com a pergunta por similaridade semântica. A própria Anthropic aponta que o RAG tradicional perde contexto ao codificar os trechos, e por isso propôs o Contextual Retrieval, que acrescenta a cada chunk um contexto curto do documento de origem ([Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)). Por isso a recomendação de repetir o nome do produto dentro de cada bloco.
- **[RECOMENDAÇÃO]** Nesse tipo de busca, citar o nome do arquivo no prompt não filtra a busca para aquele arquivo, e vira acoplamento frágil se alguém renomear a fonte depois. O que ajuda a recuperação é dizer ao agente **quais temas existem na base** e usar termos concretos na consulta (nome do produto + dúvida).
- **[FONTE]** Há um caso em que referências a arquivos fazem sentido: a Anthropic descreve agentes que guardam identificadores leves, como caminhos de arquivo, e carregam os dados sob demanda com ferramentas. Isso vale quando a ferramenta abre o arquivo indicado, não quando a busca é por similaridade.
- **[RECOMENDAÇÃO]** Citar o nome da base ou da fonte só compensa quando a ferramenta de busca expõe filtro explícito por nome da base ou do arquivo.
- **[FONTE]** A xAI confirma o mesmo desenho nas Collections: busca semântica por significado e contexto, e não só por palavra-chave, com chunking configurável. As Collections aceitam campos de metadados que permitem **filtrar a busca** por critério (ex.: `author="Sandra Kim"`) e **injetar metadados nos chunks**, como o título do documento, para melhorar a recuperação ([Collections](https://docs.x.ai/developers/files/collections)). A ferramenta de busca em Collections é indicada, entre outros usos, para chatbots de atendimento que respondem com base na documentação do produto ([Collections search tool](https://docs.x.ai/developers/tools/collections-search)). Ou seja: quando o motor oferece filtro por metadado, a referência útil é o metadado da fonte, não o nome do arquivo escrito no prompt.
- **[A CONFIRMAR]** com a engenharia da WorkSales: se o motor de busca do agente aceita filtro por nome da fonte ou da base, ou faz busca semântica global sobre todas as bases ligadas ao agente.

#### 3 · Como evitar “AI slop” e garantir conversas humanizadas no WhatsApp e no Instagram

| Errado (AI slop clássico) | Certo (conversa humana real) |
| --- | --- |
| Abrir com “Excelente pergunta!”, “Com certeza!”, “Fico à disposição!”. | Ir direto ao ponto, com mensagens curtas e conversacionais: 1 a 3 frases curtas por envio, no ritmo do WhatsApp. |
| Mandar textão com bullet points, emoji em todo parágrafo e negrito de artigo. | Sem formatação de documento: evitar listas numeradas, títulos e marcadores no meio de um papo 1:1. |
| Disparar 3 ou 4 perguntas numeradas de uma vez, com cara de formulário ou interrogatório. | Uma pergunta por vez, escutando antes de puxar a próxima qualificação. |
| Repetir a mesma frase de empatia artificial. | Espelhar o nível de formalidade do lead, sem forçar gíria nem virar telemarketing. |

- **Few-shot real no prompt:** 3 a 5 exemplos de mensagens reais que o time mandaria no WhatsApp. **[FONTE]** A Anthropic diz que exemplos são uma das formas mais confiáveis de guiar o tom, e recomenda exemplos relevantes, que espelhem o caso de uso real.
- **[FATO] WorkSales:** `ai_agent_design_context_read` oferece uma amostra de tom do WhatsApp, opcional e só mediante consentimento explícito. Use para calibrar os exemplos com o jeito real do time.
- **[FONTE]** A xAI descreve a chamada de ferramentas assim: uma descrição clara da ferramenta ajuda o modelo a decidir quando usá-la ([Function calling](https://docs.x.ai/developers/tools/function-calling)). Isso reforça escrever com clareza, no prompt ou na descrição da busca, quando consultar a base.
- **[FONTE]** Pedir concisão de forma explícita funciona: a documentação da Anthropic observa que alguns modelos escrevem respostas longas por padrão e recomenda pedir concisão explicitamente no prompt.
- **[RECOMENDAÇÃO]** As regras específicas de conversa humanizada acima (sem elogio de abertura, uma pergunta por vez, sem formatação de documento) são recomendação nossa para WhatsApp e Instagram, e devem ser validadas no Playground com conversas reais.

#### 4 · Exemplos de conversa: no System Prompt × na Base de Conhecimento

|  | No System Prompt | Na Base de Conhecimento |
| --- | --- | --- |
| **Quando entra no contexto** | Sempre ativo, em todos os turnos. | Só quando a busca recupera o trecho, sob demanda. |
| **O que colocar** | 3 a 5 exemplos curtos (few-shot) de **tom de voz, ritmo de WhatsApp e formato anti-AI slop**: cumprimento, condução com 1 pergunta por vez, encerramento e handoff. | Biblioteca de **objeções e respostas por assunto específico**: “está caro no produto X”, “posso parcelar?”, “como funciona a garantia?”, “qual a diferença do plano A para o B”. |
| **Por quê** | O tom precisa valer em qualquer assunto. Se esses exemplos ficarem na Base de Conhecimento, a busca só os traz quando o assunto coincidir, e nos outros turnos o agente volta ao tom robótico. | Essas respostas só precisam entrar no contexto quando aquela dúvida ou objeção aparecer, e assim o prompt continua enxuto. |

**[FONTE]** A divisão conversa com as fontes: a Anthropic recomenda poucos exemplos canônicos no prompt para guiar tom e estrutura, e a xAI trata system prompt e exemplos few-shot como conteúdo estático do início da entrada. **[RECOMENDAÇÃO]** A separação entre exemplos de tom no prompt e objeções por assunto na base é recomendação nossa. **[A CONFIRMAR]** com a engenharia da WorkSales se o system prompt do agente é reenviado em todos os turnos e se a busca da base pode trazer exemplos de conversa.

<a id="arquitetura-agente"></a>

#### Arquitetura de Indústria: Prompt × Skills × Tools × Base de Conhecimento (e pontos de evolução do produto WorkSales)

> **Princípio:** a régua primeiro é a **boa prática da indústria** (Anthropic, OpenAI e xAI/Grok). Onde a WorkSales ainda tiver gap ou desenho subótimo, o guia aponta como **ponto de verificação ou limite atual**, em vez de moldar a operação a uma limitação.

**Por que nunca colocar 20 ou 30 tools num único agente, nem o manual delas no System Prompt**

- **[FONTE]** A Anthropic diz que tools demais, ou tools que se sobrepõem, distraem o agente e o confundem sobre qual usar, e recomenda escolher com cuidado quais tools construir e quais não construir ([Writing effective tools for AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents)). Na engenharia de contexto, ela também recomenda um conjunto mínimo viável de tools ([Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).
- **[RECOMENDAÇÃO]** Excesso de tools no mesmo agente infla o contexto em todo turno, degrada a precisão da escolha de ferramenta e aumenta custo e latência. E o manual de cada tool não precisa ser repetido no prompt: o contrato técnico já vai na definição da própria ferramenta.

**Pilar 1 · Especialização de agentes**

- **[RECOMENDAÇÃO]** Cada agente especialista fica com poucas tools essenciais. Quando o escopo cresce, divida por papel (ex.: triagem/roteador, SDR, suporte, financeiro) e tire regras fixas para fluxos determinísticos fora do LLM.
- **[FONTE]** A Anthropic separa workflows, em que LLM e tools seguem caminhos de código predefinidos, de agentes, em que o LLM decide dinamicamente o processo e o uso de tools. Ela recomenda a solução mais simples possível e o workflow de roteamento quando há categorias distintas, melhor tratadas separadamente, com prompts mais especializados ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)).
- **[FONTE]** A OpenAI descreve handoffs, em que um agente delega a tarefa a outro, úteis quando agentes diferentes se especializam em áreas distintas, como status de pedido, reembolso e FAQ num atendimento ([OpenAI Agents SDK: Handoffs](https://openai.github.io/openai-agents-python/handoffs/)).

**Pilar 2 · Carregamento sob demanda (Progressive Disclosure)**

- **[FONTE]** Nas Agent Skills da Anthropic, o agente carrega no início só o nome e a descrição de cada skill, o primeiro nível de progressive disclosure: o suficiente para saber quando usar cada uma, sem carregar tudo no contexto. O conteúdo completo da skill só é lido quando ela é relevante para a tarefa. A Anthropic chama isso de princípio central de design que torna as skills flexíveis e escaláveis ([Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)).
- **[RECOMENDAÇÃO]** Em vez de despejar todos os procedimentos e schemas no contexto inicial, o agente vê um índice curto e carrega a Skill, o procedimento e as ferramentas necessárias só quando aquela situação acontece.

**As 4 camadas: o que vai onde**

| Camada | O que mora aqui | Quando entra no contexto |
| --- | --- | --- |
| **System Prompt** | Orquestração curta: papel, fluxo principal em 4 a 6 passos, critérios de decisão, tom + 3 a 5 exemplos few-shot. | Sempre, em todos os turnos. |
| **Skills / Playbooks sob demanda** | Procedimentos multi-passo: qual sequência de ações e ferramentas chamar em cenários específicos. | Quando a situação daquela skill aparece. |
| **Schema / Definição da Tool** | Contrato técnico: o que a ferramenta faz, parâmetros, limites e quando chamar. Não repetir no prompt. | Junto das ferramentas disponíveis para o agente. |
| **Base de Conhecimento (RAG)** | Fatos, catálogo detalhado, políticas e biblioteca de objeções por assunto. | Sob demanda, quando a dúvida ou objeção aparece. |

**[FATO] WorkSales, pelo MCP:** cada agente pode ter até 8 Skills revisadas (`ai_agent_skills_save`), e as permissões por ferramenta ficam em `tool_grants`. Isso ajuda a manter o agente especialista enxuto. **[RECOMENDAÇÃO]** O limite de 8 não é motivo para enfiar procedimentos dentro do prompt: se o agente precisa de muito mais procedimentos ou tools, o sinal é dividir por papel.

**Pontos de validação e limites atuais na WorkSales**

- **[A CONFIRMAR]** O motor da WorkSales hoje injeta todas as Skills e schemas de tools de uma vez em todo turno, ou faz carregamento sob demanda (progressive disclosure)? Se injetar tudo junto, vira backlog prioritário de melhoria do motor.
- **[A CONFIRMAR]** A plataforma suporta handoff ou roteamento fluido entre agentes especialistas, para ninguém ser obrigado a montar um super agente único com dezenas de tools?
- **[A CONFIRMAR]** Como o motor gerencia o orçamento de contexto somando Contexto + System Prompt + Skills + Tools + Base de Conhecimento sem degradar a precisão?

<a id="templates"></a>
