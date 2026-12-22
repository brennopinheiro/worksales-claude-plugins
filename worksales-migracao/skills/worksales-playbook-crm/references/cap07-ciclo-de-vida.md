## 07 · Ciclo de vida / jornada do contato

**Status: Existe diferente hoje**. Hoje o journey_stage fica vinculado à coluna da pipeline, não como campo livre do contato. Contorno hoje: configurar journey_stage em ordem crescente nas colunas (sem regressão) e usar campo/tag auxiliar quando precisar separar cliente de lead em outro produto.

Veredito sobre o desenho: **está coerente, e é exatamente o modelo do HubSpot.** Atrelar o status da jornada a marcos da pipeline, com o mesmo status persistindo por várias colunas até o próximo marco, é o desenho certo. Há três correções importantes (pagamento, jornada por produto e regressão), detalhadas nas pontas soltas abaixo.

> **Em resumo:** O ciclo de vida é da pessoa, não da oportunidade. Ele avança quando a pessoa atinge um marco (respondeu o formulário, foi aprovada na call, pagou) e não regride porque um card foi perdido. O card pode passar por várias etapas com o mesmo ciclo de vida, que só avança no marco seguinte.

> **Oportunidade no ciclo de vida × Card no pipeline:** aqui, **Oportunidade** é um estágio comercial do ciclo de vida do contato: existe negociação ativa, por exemplo proposta apresentada ou em fechamento. Não é o nome do item que anda no pipeline. Esse item é o **Card**, porque a WorkSales usa pipelines também para atendimento, CS, onboarding e conteúdo. **[FATO]** No MCP, o card ainda aparece com nomes legados (`crm_opportunity_*`, `entity_type: "deal"`).

**Lead** (converteu / entrou na base) → **MQL** (marketing qualificou) → **SQL** (vendas qualificou) → **Oportunidade** (negociação ativa) → **Cliente** (pagamento confirmado)

**Fato de fonte:** no HubSpot, *Lifecycle stage* é propriedade do **contato/empresa** (não do deal), nesta ordem: Subscriber → Lead → MQL → SQL → Opportunity → Customer → Evangelist. MQL é quem o marketing qualificou como pronto para vendas; SQL é quem vendas qualificou como cliente potencial, com sub-estágios no campo *Lead Status* (New, Open, In Progress, Open Deal, Unqualified, Attempted to Contact, Connected, Bad Timing); Customer é quem tem pelo menos um deal fechado. As ferramentas do HubSpot só movem o lifecycle **para frente**, e há propriedades calculadas de data de entrada/saída e tempo em cada estágio, usáveis em segmentos, automações e relatórios ([use lifecycle stages](http://knowledge.hubspot.com/records/use-lifecycle-stages)). No Salesforce, o Account Engagement (Pardot) define Visitor → Prospect → MQL → SQL → Won opportunity ([lifecycle stages](https://developer.salesforce.com/docs/marketing/pardot/guide/lifecycle-stage-v5.html)); no Salesforce core, o equivalente é Lead Status + conversão do lead em conta/contato/oportunidade + estágio da oportunidade, não é um campo único de lifecycle no contato. O Pipedrive não tem lifecycle nativo equivalente: simula-se com labels/campo personalizado + marketing status.

### Ciclo de vida em 3 camadas: conceito, objeto e mapeamento

#### Camada 1 · Conceito: o ciclo de vida do Contato

**Lead** (entrou na base) → **MQL** (marketing ou triagem confirmou fit ou sinal mínimo, pronto para vendas olhar) → **SQL** (vendas aceitou e qualificou) → **Oportunidade** (negociação comercial real em aberto, com escopo ou oferta, valor e previsão) → **Cliente** (pagamento confirmado).

**SQL é uma decisão de aceite e qualificação por vendas**, tomada pelo critério comercial escrito (fit, dor, intenção). **Não é um evento de agenda**: call agendada, call realizada, triagem do SDR ou conversa no WhatsApp são só o *evento comprovante*, que varia por modelo. **[FONTE]** No HubSpot, MQL é quem o marketing qualificou como pronto para vendas e SQL é quem vendas qualificou como cliente potencial, sem citar reunião ([Use lifecycle stages](http://knowledge.hubspot.com/records/use-lifecycle-stages)). No Salesforce, qualificar o lead e abrir a Opportunity são momentos separados ([Convert Qualified Leads](https://help.salesforce.com/s/articleView?id=sales.leads_convert.htm&language=en_US&type=5)).

#### Camada 2 · Objeto: o Card

O **Card** é o objeto genérico que anda na pipeline. Ele não é o estágio **Oportunidade** do ciclo de vida: um Card pode nascer antes ou depois de a pessoa virar Oportunidade, conforme o processo.

| Processo | Quando o Card nasce | Ciclo de vida no nascimento |
| --- | --- | --- |
| High ticket com SDR + closer | Na aplicação ou no lead que o SDR vai trabalhar dentro da pipeline | Lead ou MQL |
| Pré-atendimento ou Flow Builder qualifica antes | Quando a qualificação pré-pipeline termina e passa o bastão para vendas (capítulo 18) | SQL |
| Closer único | Depois da conversa de descoberta, quando há negociação real | Oportunidade |
| Low ticket / checkout | No checkout iniciado, boleto ou Pix gerado, para recuperação | Lead |

#### Camada 3 · Mapeamento: Coluna → Lifecycle

**Sim, vale vincular a coluna ao `journey_stage`**, como conveniência operacional e de interface, para o vendedor não atualizar dois lugares (o HubSpot faz o mesmo na sincronização de estágio do deal com o lifecycle). O mapeamento não define o conceito: primeiro a empresa escreve o critério de cada estágio, depois escolhe qual coluna dispara cada marco.

- **1 critério claro por estágio**, escrito e com dono.
- **Nunca 2 estágios na mesma coluna**: uma coluna dispara no máximo um marco.
- **Colunas intermediárias ficam em `mantem`**, e o ciclo de vida nunca regride.

| Modelo | MQL | SQL | Oportunidade |
| --- | --- | --- | --- |
| High ticket (SDR + closer) | `Qualificado` (triagem/score) | `Call agendada`, quando vendas aceitou ali; ou `Call realizada`, se a operação só considera o aceite depois da call | `Proposta enviada` |
| Closer único | Lead com fit confirmado | Closer confirmou fit e dor | `Proposta enviada` |
| Low/mid no WhatsApp | Fit mínimo confirmado na conversa | Vendedor assumiu e confirmou fit e dor | `Oferta apresentada` |
| High-end / mentoria | Aplicação com perfil | `Aprovado para proposta` (aprovado na seleção, depois da entrevista/diagnóstico) | `Proposta / Condições` |
| Low ticket / checkout | Não se aplica | Não se aplica | Não se aplica: vai de `Lead` direto para `Cliente` |

Cada modelo do capítulo 10 traz a coluna **“Ciclo de vida resultante”** ao lado de cada coluna da pipeline, seguindo esta tabela.

**[FATO] WorkSales hoje:** o `journey_stage` nativo tem só `lead`, `mql`, `sql`, `pagamento`, `cliente` e `mantem`. **Orientação prática:** vincule nas colunas `lead`, `mql`, `sql`, `cliente` e `mantem`; **não use `pagamento` como ciclo de vida** (pagamento pendente é etapa do Card). O estágio `oportunidade` ainda não existe no nativo: enquanto isso, a coluna de proposta fica em `mantem`. Incluir `oportunidade` e rever `pagamento` ainda não existe no produto.

### As pontas soltas, e como fechar cada uma

#### 1 · “Em pagamento” não é ciclo de vida

Pagamento pendente é etapa do **card**, não da pessoa. O contato só vira Cliente com pagamento confirmado (deal ganho); antes disso é SQL/Oportunidade. Se quiser visibilidade do checkout em andamento, use evento + campo de estado do checkout no Card (`checkout_status_prd`), sem poluir o lifecycle.

#### 2 · Ciclo de vida global × jornada por produto

O contato pode ser **Cliente** (comprou o low ticket) e, ao mesmo tempo, **SQL da mentoria**. O campo global guarda o maior marco já atingido e nunca regride por entrar num funil novo. A jornada por produto vive no card (coluna) e, se precisar segmentar por produto, em campo por produto (ex.: `jornada_mentoria` = SQL) ou numa relação contato-produto. Sem essa separação, ou perde-se o status de cliente, ou perde-se a qualificação da mentoria.

#### 3 · Só avança, não regride sozinho

Perder um deal, dar no-show ou entrar numa campanha nova **não** volta Cliente→Lead nem SQL→MQL. Regressão só por regra explícita e rara: reembolso total/chargeback pode tirar o Cliente se foi a única compra; desqualificação devolve o SQL para nutrição via Lead Status/motivo, mantendo o histórico. Registre a **data de entrada em cada estágio** (campos de data derivados: `virou_mql_em`, `virou_sql_em`, `virou_cliente_em`…) para medir conversão e tempo entre Lead→MQL→SQL→Cliente.

#### 4 · MQL e SQL precisam de critério e dono

**MQL** = critério de marketing (formulário/score: fit + intenção), dono: marketing. **SQL** = decisão de aceite e qualificação por vendas, pelo critério comercial escrito (fit, dor, intenção). O evento comprovante varia por modelo (call agendada, call realizada, triagem do SDR ou conversa no WhatsApp), mas a definição é a decisão de vendas, não a agenda. Dono: vendas. Sem critério escrito, lifecycle vira opinião e a segmentação apodrece. Alteração manual é exceção governada, com motivo registrado; a fonte da verdade é o marco/automação.

#### 5 · Não confundir com os vizinhos

**Lead Status** detalha a situação *dentro* do SQL (tentando contato, conectado, timing ruim). **Coluna** é do card. **Status do cliente** (ativo, em risco, churn, ex-cliente) é dimensão de pós-venda/CS, não continue o lifecycle comercial infinitamente; no máximo Cliente → Evangelista/indicador. E opt-in/consentimento é outra coisa: não misture com lifecycle.

#### 6 · Priorizar exige mais que lifecycle

Use **lifecycle + recência de evento + coluna do card + score**. Lifecycle sozinho não prioriza: SQL de seis meses atrás não é SQL de hoje. Segmentos que isso destrava: MQL sem card aberto; SQL sem próxima tarefa; Cliente elegível a backend; Lead com evento de checkout nas últimas 24h.

> **Campos do ciclo de vida (no contato):** `ciclo_vida` (lista ordenada) · `lead_status` (detalhe dentro do SQL) · datas de entrada por estágio (`virou_lead_em`, `virou_mql_em`, `virou_sql_em`, `virou_cliente_em`) · `jornada_<produto>` quando precisar da jornada por oferta · `status_cliente` para o pós-venda. Todos derivados por automação a partir de eventos/marcos, nenhum preenchido “na mão” no dia a dia.

<a id="campos"></a>
