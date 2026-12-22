## 17 · Migração de formulários externos para a WorkSales

**Status: Existe hoje (com gaps a ajustar na tela)**. O MCP v1.5.0 cria e edita formulários com prévia e aprovação (`crm_form_create`, `crm_form_fields_save`) e define pipeline, etapa, produto e origem pelo painel. Redirect pós-envio, código de embed e URL pública não aparecem expostos no MCP.

Resumo direto: **para a maioria das plataformas de formulário você nem precisa de navegador**, porque elas têm API pública oficial que devolve o formulário inteiro em JSON. O navegador entra só como plano B. O gargalo não é extrair as perguntas: é **o que o formulário faz além das perguntas** (lógica, campos ocultos, integrações e destino pós-envio).

> **Em resumo:** Antes de recriar um formulário, levante o que ele faz além das perguntas: destino do lead, integrações de saída, campos ocultos e lógica condicional. Se a plataforma de origem entrega a definição pela API, use a API. O navegador entra só quando essa definição não estiver disponível.

### 1 · Ranking verificado de facilidade de extração (API primeiro, navegador só como plano B)

| # | Plataforma de origem | O que dá para extrair em JSON | Precisa de navegador? | Riscos e limites |
| --- | --- | --- | --- | --- |
| 1 | **Typeform** | `GET /forms/{form_id}` devolve tudo: `fields`, validações, `hidden`, `variables` (score/price), `welcome_screens`, `thankyou_screens` e a árvore completa de `logic` (saltos, operadores, cálculos). Webhooks também via API. | **[Não]** | Baixíssimo. Só precisa de Personal Access Token ou OAuth do cliente. |
| 2 | **Tally** | `GET /forms/{formId}` devolve todos os `blocks`, incluindo `HiddenFieldsBlock`, `ConditionalLogicBlock`, `CalculatedFieldsBlock` e `PageBreakBlock`, mais `GET /webhooks`. | **[Não]** | Baixo. Limite de 100 requisições por minuto. |
| 3 | **Google Forms** | `GET /v1/forms/{formId}` devolve `items[]` (perguntas, tipos, obrigatoriedade, opções com `goToSectionId`/`goToAction` e `grading`), `linkedSheetId` e `responderUri`. | **[Só se usar Apps Script]** | Exige OAuth Google (`forms.body.readonly`). Não tem webhook nativo: integrações costumam ficar em Apps Script ou na planilha vinculada. |
| 4 | **Landbot Forms** | Bots API `v0-alpha` (`GET /bots/{id}/draft`) e MCP oficial (`mcp.landbot.io/mcp`) devolvem `nodes`, `connections` e `bricks`. | **[Quase nunca]** | API `v0-alpha` sujeita a ajuste de schema; validar widgets especiais. |
| 5 | **Jotform** | `GET /form/{id}/questions` + properties e webhooks devolvem perguntas, tipos, validações e webhooks. | **[Para lógica pesada]** | Regras condicionais complexas (mostrar/esconder, calcular) e widgets de terceiros podem exigir conferência rápida no editor. |
| 6 | **Fillout** | `GET /v1/api/forms/{formId}` (em todos os planos) devolve `questions`, `calculations`, `urlParameters`, `scheduling`, `payments` e `quiz`. | **[Para lógica e webhooks]** | A API de metadados não expõe a árvore completa de lógica condicional nem integrações detalhadas. |
| 7 | **Sem API** (Elementor, RD Station, Leadlovers, formulários próprios) | Sem API de schema: leitura visual. | **[Sim]** | Se for linear, basta ler a **URL pública** sem login. Se tiver lógica, scoring, campos ocultos ou webhooks, login assistido do cliente na tela. |

Formulário de lead da Meta não é um link público. Na WorkSales existe `meta_lead_forms` para conectar formulários de lead da Meta diretamente.

### 2 · Processo recomendado em 6 passos

| Passo | O que se faz | Saída |
| --- | --- | --- |
| **1 · Catálogo** | Uma linha por formulário: ferramenta de origem, link público, página de embed, acesso, forma de extração, volume de envios em 90 dias, lógica, scoring, campos ocultos/UTMs, integrações de saída, pós-envio, pixel/GTM e destino atual no CRM. | Catálogo preenchido (CSV no cap. 19) |
| **2 · Triagem** | O cliente escolhe quais formulários realmente migram e descarta testes, eventos antigos e duplicados. | Lista de formulários a migrar, com prioridade |
| **3 · Extração** | API ou export da definição quando existir. Sem API: URL pública para formulário linear; login assistido só quando houver lógica escondida. Em formulário multi-etapa que exige preencher para avançar, usar dados de teste combinados com o cliente e nunca enviar formulário real sem combinar. | Perguntas extraídas, uma linha por pergunta |
| **4 · JSON intermediário** | Padronizar perguntas, tipos, obrigatoriedade, opções, nota por opção, faixas de nota, saltos, telas finais, campos ocultos/UTMs e destino (pipeline, etapa, tags). | JSON intermediário revisado |
| **5 · Recriar como rascunho** | Criar na WorkSales com prévia e aprovação (ver item 3). Nunca publicar sem ok. | Formulário em rascunho na WorkSales |
| **6 · Validar e trocar o link** | Percorrer cada ramo com envio de teste, conferir destino no funil, tags e score, fechar o checklist pós-migração e só então trocar o link ou embed nas páginas e anúncios. | Formulário publicado e validado + link trocado |

### 3 · Destino no MCP da WorkSales v1.5.0

#### Ferramentas dedicadas de formulário

- `crm_form_create` e `crm_form_fields_save`: escrita com prévia e `approval_id`; salvam como rascunho.
- Suportam layout `one_per_screen` ou `classic`, saltos (`jumps`), nota por opção (`option_scores`), faixas de nota (`score_bands`), telas de fim e tags.
- `submission_mode`: `create_opportunity` ou `contact_only`.
- Pela ferramenta dedicada, publicar criando oportunidade exige o produto do lead (`product_name`) com pipeline.
- `crm_form_read` lê formulários persistidos (hoje a conta devolve `forms: []`).

#### Área `forms` do painel

- `save_form_draft` aceita `target_pipeline_id`, `target_initial_stage_id`, `target_product_id` e `target_source_id`: é onde o destino direto no funil é definido.
- O schema lê chaves como `steps`, `blocks`, `logic`, `show_if`, `jumps`, `validation`, `allow_other` e `scale_labels`.
- `publish_form` é alteração sensível; `ensure_form_source` cria a origem do formulário.
- Webhook de saída do formulário antigo vira automação: gatilho `crm.form.submitted` seguido da ação `webhook.send` (cap. 18).

### 4 · Checklist pós-migração (gaps do MCP v1.5.0)

- **Redirecionamento pós-envio:** não há parâmetro de URL de redirecionamento exposto no MCP; as ferramentas dedicadas têm `success_message`. Se o formulário antigo redirecionava (ex.: página de obrigado com pixel), ajustar na tela da WorkSales e confirmar com a software house.
- **URL pública e código de embed:** não aparecem expostos no MCP (`public_hosts` e `tenant_domains` existem em leitura e hoje estão vazios). Pegar na tela da WorkSales antes de trocar o link.
- **Mapeamento de campos:** a WorkSales tem campos personalizados de contato e de card nativamente **[FATO]**, inclusive no MCP. O `form_mapping_catalog` pode devolver só campos de card quando a conta ainda não tem campo de contato criado; isso não é limitação do produto. Gap real verificado: `crm_form_fields_save` ainda não documenta explicitamente o parâmetro de vínculo direto da pergunta com um `custom_field_id`. Confira na tela em qual campo, de contato ou de card, cada resposta foi gravada.
- **Campos ocultos e UTMs:** catalogar os parâmetros do link (`utm_*`, `gclid`, `fbclid`) e conferir se a WorkSales os captura no formulário.
- **Pixel / GTM:** fica na página que hospeda o formulário. Registrar o ID do GTM e os eventos de conversão do cliente (`acquisition_gtm` existe; container nulo hoje).
- **Respostas antigas:** recriar o formulário não traz as respostas já recebidas. Recomendação: importar como campos de card/contato ou arquivar, conforme a matriz de-para.
- **Integrações de saída:** inventariar com o cliente para onde cada envio vai (CRM, planilha, e-mail, Zapier/Make) e recriar as necessárias.

<a id="automacoes"></a>
