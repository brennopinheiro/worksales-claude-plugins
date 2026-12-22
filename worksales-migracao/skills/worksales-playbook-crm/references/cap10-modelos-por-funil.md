> **Neste arquivo:** Modelo 1 · Low ticket / checkout · Modelo 2 · Low/mid no WhatsApp · Modelo 3 · High ticket / aplicação + call · Modelo 4 · Backend / ascensão · Modelo 5 · High-end / mentoria · Modelo 6 · Onboarding / entrega · Pipeline nova ou mesma pipeline com campo/tag?

## 10 · Modelos prontos por tipo de funil

**Status: Existe hoje**. Pipelines, colunas, probabilidades e critérios existem hoje. Na última coluna (ciclo de vida), alinhe journey_stage em ordem crescente.

Seis modelos de pipeline para a escala de valor de um negócio digital, do low ticket automatizado ao high-end com seleção, mais onboarding. **As probabilidades são ponto de partida para calibrar com o seu histórico** (share de cards que chegaram à coluna e fecharam), não benchmark de mercado. SLA e campos obrigatórios são sugestões de operação para adaptar. A última coluna de cada tabela mostra o **ciclo de vida resultante** no contato ao atingir aquela coluna (capítulo 7), repare que ele fica parado por várias colunas e só anda no marco.

> **Em resumo:** Cada processo de venda pode pedir uma pipeline diferente: produto de baixo ticket tem poucas etapas e muita automação; mentoria de alto valor tem etapa de seleção e closer humano. Copie o modelo mais parecido com a sua venda e ajuste os prazos com o seu histórico.

### Modelo 1 · Low ticket / checkout

#### Low ticket, checkout e recuperação

Alto volume, automação primeiro, humano só na exceção. Quem compra direto nem precisa de card manual: o card nasce do evento de checkout/boleto para fins de recuperação. “Carrinho abandonado” é evento/tag que alimenta a recuperação, não necessariamente coluna separada se já existe Pagamento pendente. Nunca crie coluna por gateway ou forma de pagamento (isso é campo). Versão enxuta: 4 colunas (Checkout iniciado → Pagamento pendente → Em recuperação → Ganho/Perdido).

**Lead captado** (5%) → **Checkout iniciado** (25%) → **Pagamento pendente** (45%) → **Em recuperação** (55%) → **Ganho** (100%) → **Perdido** (0%)

| Coluna | Critério de entrada | Critério de saída | Prob.* | SLA / rotting | Campos obrigatórios | Tarefas / automações | Ciclo de vida resultante |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Lead captado | Entrou na página/lista ou iniciou cadastro | Iniciou o checkout ou saiu sem iniciar (timeout) | 5% | Automação imediata; sem SLA humano | Produto, origem/UTM (card) | Sequência de nutrição/lembrete | **Lead** |
| Checkout iniciado | Evento de checkout iniciado (gateway/página) | Gerou pagamento ou abandonou | 25% | 1h sem concluir → lembrete | Produto, valor, link de checkout | Mensagem de recuperação do checkout | **Lead** |
| Pagamento pendente | Boleto/Pix gerado e não pago | Pago, vencido ou cancelado | 45% | Até o vencimento + 1 dia | Forma de pagamento, ID da transação, vencimento | Lembretes D-1, D0, D+1; oferta de Pix/cartão | **Lead (pagamento pendente é do card)** |
| Em recuperação | Venceu/abandonou e entrou em contato ativo (automação intensiva ou humano) | Pagou, recusou ou esgotou a cadência | 55% | Cadência de 3–5 dias | Motivo/objeção (se houver contato) | Tarefas de contato humano nos casos de maior valor | **Lead** |
| Ganho | Pagamento confirmado pelo gateway | - (cria tags cliente_ e goal__comprou e card de onboarding, se houver) | 100% | - | Valor fechado, ID do pedido | Tags `cliente_prd` e `goal_prd_comprou` automáticas; acesso liberado | **Cliente** |
| Perdido | Cadência esgotada, recusou ou pagamento cancelado | - | 0% | - | Motivo de perda (obrigatório) | Entra em nutrição; tags cumulativas permanecem | **Mantém Lead** |

* Probabilidade inicial para calibrar com o histórico (cards que chegaram à coluna e fecharam). Onboarding não tem probabilidade de ganho, tem SLA de ativação.

### Modelo 2 · Low/mid no WhatsApp

#### Low/mid ticket, vendas no WhatsApp (inside sales)

Venda conversacional com vendedor. “Aguardando resposta” não é coluna: é tarefa de follow-up com SLA. A coluna só muda quando o comprador faz algo (responde, recebe a oferta, negocia, gera pagamento).

**Novo lead** (10%) → **Em atendimento / Qualificando** (25%) → **Oferta apresentada** (45%) → **Negociação / Objeção** (60%) → **Pagamento pendente** (80%) → **Ganho / Perdido** (100% / 0%)

| Coluna | Critério de entrada | Critério de saída | Prob.* | SLA / rotting | Campos obrigatórios | Tarefas / automações | Ciclo de vida resultante |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Novo lead | Lead entrou (anúncio, orgânico, indicação) | Primeira conversa iniciada | 10% | Primeiro contato ≤ 15 min (horário comercial) | Produto de interesse, origem (card) | Tarefa de abordagem imediata | **Lead** |
| Em atendimento / Qualificando | Conversa iniciada e necessidade em levantamento | Necessidade e fit confirmados (ou desqualificado) | 25% | Resposta em até 1h útil; follow-up diário | Necessidade, perfil básico | Cadência de follow-up se silêncio | **Lead → MQL se fit mínimo confirmado** |
| Oferta apresentada | Preço e condições apresentados ao lead | Lead respondeu: aceitou, objetou ou pediu tempo | 45% | Follow-up em 24h | Valor proposto, produto | Lembrete de validade da oferta | **Oportunidade** |
| Negociação / Objeção | Objeção ativa em tratamento | Aceite ou recusa definitiva | 60% | Resolução em 2 dias | Objeção principal (lista fechada) | Tarefa de contorno com material de apoio | **Oportunidade** |
| Pagamento pendente | Link/boleto/Pix gerado | Pago ou vencido | 80% | Até vencimento + 1 dia | Forma de pagamento, ID da transação | Lembretes de pagamento | **Oportunidade** |
| Ganho / Perdido | Pagamento confirmado / recusa ou silêncio após cadência | - | 100% / 0% | - | Valor fechado ou motivo de perda | Tags `cliente_prd` e `goal_prd_comprou` / nutrição | **Cliente / mantém o estágio atingido** |

* Probabilidade inicial para calibrar com o histórico (cards que chegaram à coluna e fecharam). Onboarding não tem probabilidade de ganho, tem SLA de ativação.

### Modelo 3 · High ticket / aplicação + call

#### High ticket, aplicação + call com closer

Aqui “Call agendada” é coluna legítima: é o marco de conversão do funil de aplicação. O desfecho da call (compareceu/no-show/reagendou) é campo + atividade + contador, capítulo 4. Score e respostas são campos do card desta aplicação.

**Aplicação recebida** (10%) → **Em triagem / Qualificação** (20%) → **Call agendada** (35%) → **Call realizada / Qualificado** (55%) → **Proposta apresentada** (70%) → **Negociação** (85%) → **Contrato / Pagamento** (95%) → **Ganho / Perdido** (100% / 0%)

| Coluna | Critério de entrada | Critério de saída | Prob.* | SLA / rotting | Campos obrigatórios | Tarefas / automações | Ciclo de vida resultante |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Aplicação recebida | Formulário de aplicação enviado | Triagem concluída (aprovado ou desqualificado) | 10% | Triagem em até 4h úteis | Score da aplicação, respostas, origem | Tarefa de triagem; mensagem de confirmação | **MQL se a aplicação aprova; senão Lead** |
| Em triagem / Qualificação | Aplicação em análise ou contato de pré-qualificação | Aprovado para call ou desqualificado com motivo | 20% | 24h | Critérios de fit preenchidos | Contato de qualificação se faltar dado | **MQL** |
| Call agendada | Call marcada com closer (data/hora confirmadas) | Call realizada ou esgotadas as remarcações | 35% | Lembretes 24h e 1h antes | Data da call, closer, resultado_ultima_call, qtd_no_shows | Lembretes; no-show → tarefa de remarcação | **SQL** |
| Call realizada / Qualificado | Compareceu e fit confirmado na call | Proposta apresentada ou desqualificado | 55% | Proposta em até 24h | Diagnóstico, orçamento/faixa, decisor | Tarefa de montar/apresentar proposta | **SQL** |
| Proposta apresentada | Preço e condições apresentados | Resposta do comprador (aceite/objeção/ajuste) | 70% | Follow-up em 24–48h | Valor proposto, condições | Follow-up programado | **Oportunidade** |
| Negociação | Ajustes de escopo/preço/pagamento em curso | Aceite final ou recusa | 85% | 3 dias | Objeção principal, desconto | - | **Oportunidade** |
| Contrato / Pagamento | Aceite dado; contrato e/ou pagamento em andamento | Assinado e pago (ou desistência) | 95% | 48h | Link de pagamento/contrato, forma de pagamento | Lembrete de assinatura/pagamento | **Oportunidade** |
| Ganho / Perdido | Pago / recusou, desqualificado ou 2+ no-shows sem remarcação | - (ganho cria card de onboarding) | 100% / 0% | - | Valor fechado ou motivo de perda | Onboarding automático / nutrição | **Cliente / mantém o estágio atingido** |

* Probabilidade inicial para calibrar com o histórico (cards que chegaram à coluna e fecharam). Onboarding não tem probabilidade de ganho, tem SLA de ativação.

### Modelo 4 · Backend / ascensão

#### Backend, ascensão da base de clientes

Estrutura canônica de expansão, a mesma do catálogo [CS] Renovação & Upsell (Expansão) e da aba de templates. Elegibilidade não é coluna: é segmento/campo (produto comprado, tempo como cliente, engajamento, resultado, 60 a 90 dias antes do vencimento). O card nasce quando a pessoa entra no ciclo de renovação ou expansão, um card por ciclo. A base inteira não mora dentro da pipeline.

**Mapeado** (15%) → **QBR / Revisão de Valor** (35%) → **Proposta de Expansão** (55%) → **Negociação** (75%) → **Renovado / Churn** (100% / 0%)

| Coluna | Critério de entrada | Critério de saída | Prob.* | SLA / rotting | Campos obrigatórios | Tarefas / automações | Ciclo de vida resultante |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mapeado | Faltam 60 a 90 dias para o vencimento, ou o cliente atingiu um sinal de expansão; card criado | Revisão de valor agendada | 15% | Preparar a revisão de valor em até 5 dias | contrato_atual, data_vencimento, valor_atual, valor_proposto, tipo_renovacao (renovacao/upsell), motivo_churn | Tarefa de preparar a revisão de valor; alerta se o health score estiver baixo | **Cliente** |
| QBR / Revisão de Valor | Reunião de revisão de valor realizada | Proposta de renovação ou expansão apresentada | 35% | Proposta em até 5 dias após a revisão | contrato_atual, data_vencimento, valor_atual, valor_proposto, tipo_renovacao (renovacao/upsell), motivo_churn | Revisão de valor com o cliente | **Cliente** |
| Proposta de Expansão | Proposta apresentada | Cliente responde: aceite, objeção ou pedido de ajuste | 55% | Follow-up em 3 dias | contrato_atual, data_vencimento, valor_atual, valor_proposto, tipo_renovacao (renovacao/upsell), motivo_churn | Envio da proposta de renovação ou expansão | **Cliente** |
| Negociação | Ajustes de valor, prazo ou escopo em curso | Aceite final ou recusa | 75% | 5 dias | contrato_atual, data_vencimento, valor_atual, valor_proposto, tipo_renovacao (renovacao/upsell), motivo_churn | Acompanhamento da negociação | **Cliente** |
| Renovado / Churn | Desfecho do ciclo | Renovado: novo ciclo registrado. Churn: motivo obrigatório | 100% / 0% | - | contrato_atual, data_vencimento, valor_atual, valor_proposto, tipo_renovacao (renovacao/upsell), motivo_churn | Renovado: atualiza LTV e novo ciclo no CS. Churn: motivo obrigatório | **Cliente (ascensão não muda o global)** |

* Probabilidade inicial para calibrar com o histórico (cards que chegaram à coluna e fecharam). Onboarding não tem probabilidade de ganho, tem SLA de ativação.

### Modelo 5 · High-end / mentoria

#### High-end / mentoria, jornada longa com seleção

Poucos cards, alto valor, gate real de aprovação: por isso existe etapa de seleção. “Adiado” é motivo de perda + tarefa de retomada com data, só vira coluna se houver processo ativo de nurture com dono e SLA (aí é processo, não gaveta).

**Indicação / Aplicação** (15%) → **Entrevista / Diagnóstico** (35%) → **Aprovado para proposta** (60%) → **Proposta / Condições** (75%) → **Contrato e pagamento** (95%) → **Ganho / Perdido** (100% / 0%)

| Coluna | Critério de entrada | Critério de saída | Prob.* | SLA / rotting | Campos obrigatórios | Tarefas / automações | Ciclo de vida resultante |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Indicação / Aplicação | Aplicação ou indicação recebida | Entrevista agendada ou recusado na triagem | 15% | Resposta em 24h úteis | Origem (indicação de quem), perfil, faturamento (contato) | Tarefa de triagem do mentor/closer | **MQL** |
| Entrevista / Diagnóstico | Entrevista realizada ou em curso | Decisão de aprovação registrada | 35% | Decisão em até 5 dias | Diagnóstico, fit, momento do negócio | - | **MQL** |
| Aprovado para proposta | Aprovado na seleção | Proposta e condições apresentadas | 60% | Proposta em 48h | Turma/coorte pretendida | Envio de proposta personalizada | **SQL** |
| Proposta / Condições | Investimento, formato e condições apresentados | Aceite ou recusa | 75% | Follow-up em 3 dias | Valor, condições, vaga reservada até | Lembrete de prazo da vaga | **Oportunidade** |
| Contrato e pagamento | Aceite dado; contrato/pagamento em andamento | Assinado e primeira parcela paga | 95% | 5 dias | Contrato, forma de pagamento | Acompanhamento de assinatura | **Oportunidade** |
| Ganho / Perdido | Pago / recusou, não aprovado ou adiou | - (ganho cria card de onboarding da mentoria) | 100% / 0% | - | Valor fechado ou motivo (incl. “não aprovado” e “adiado”) | Onboarding / lista de espera com retomada | **Cliente / mantém o estágio atingido** |

* Probabilidade inicial para calibrar com o histórico (cards que chegaram à coluna e fecharam). Onboarding não tem probabilidade de ganho, tem SLA de ativação.

### Modelo 6 · Onboarding / entrega

#### Onboarding, ativação e primeiro resultado

Não é pipeline de vendas: sem probabilidade de ganho, com SLA de ativação. Não estenda a pipeline de vendas com colunas de entrega (o HubSpot separa deal de projeto/entrega justamente por qualidade de dado). O ganho da venda cria este card automaticamente. “Em risco” é campo de status do cliente + tarefa de resgate, só vira coluna se houver processo de resgate com dono próprio.

**Boas-vindas** (-) → **Setup & Acesso** (-) → **1º Valor Entregue** (-) → **Acompanhamento** (-) → **Concluído / Risco** (-)

| Coluna | Critério de entrada | Critério de saída | Prob.* | SLA / rotting | Campos obrigatórios | Tarefas / automações | Ciclo de vida resultante |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Boas-vindas | Pagamento confirmado; card criado a partir do ganho | Acesso liberado, boas-vindas enviadas e primeiro acesso ou kickoff feito | - | Acesso em até 1h (automático); primeiro acesso em 48h | plano_contratado, pedido_origem, data_primeiro_acesso, data_kickoff, status_setup, marco_entregue, status_cliente | Liberação de acesso e boas-vindas; lembrete se não acessar | **Cliente** |
| Setup & Acesso | Cliente fazendo a configuração inicial | Setup concluído e acesso em uso | - | Kickoff em até 7 dias da compra | plano_contratado, pedido_origem, data_primeiro_acesso, data_kickoff, status_setup, marco_entregue, status_cliente | Lembrete de kickoff; tarefa do CS | **Cliente** |
| 1º Valor Entregue | Cliente usando a entrega | Primeiro marco de valor atingido e registrado | - | Ativação em 14 a 30 dias (definir por produto) | plano_contratado, pedido_origem, data_primeiro_acesso, data_kickoff, status_setup, marco_entregue, status_cliente | Revisar checklist de ativação; acompanhamento semanal | **Cliente** |
| Acompanhamento | CS acompanha uso e resultado | Ciclo de onboarding encerrado, ou sinal de risco com plano de resgate | - | Check-in conforme o ciclo; alerta de inatividade | plano_contratado, pedido_origem, data_primeiro_acesso, data_kickoff, status_setup, marco_entregue, status_cliente | Acompanhamento do CS; alerta de inatividade | **Cliente** |
| Concluído / Risco | Desfecho do onboarding | Concluído: entra na rotina de CS ou na jornada de mentoria. Risco: resgate com dono e motivo | - | - | plano_contratado, pedido_origem, data_primeiro_acesso, data_kickoff, status_setup, marco_entregue, status_cliente | Concluído: depoimento/NPS e entrada na rotina de CS. Risco: resgate com dono | **Cliente** |

* Probabilidade inicial para calibrar com o histórico (cards que chegaram à coluna e fecharam). Onboarding não tem probabilidade de ganho, tem SLA de ativação.

### Pipeline nova ou mesma pipeline com campo/tag?

#### **[Pipeline nova]**

Quando o **processo** é outro: pelo teste das 6 coisas (capítulo 11), pelo menos 3 mudam, colunas/portões, time/dono, SLA/ciclo, campos obrigatórios, definição de ganho, permissão, e há volume para gerir. Ex.: vendas × onboarding; low ticket automatizado × high ticket com closer. (Salesforce: processo de venda diferente = Sales Process + Record Type diferentes; Pipedrive: times com processos diferentes = pipelines múltiplas.)

#### **[Mesma pipeline]**

Quando só muda **produto, campanha, vendedor, origem ou mês**: isso é campo, tag, segmento ou responsável, não pipeline. Reativação de base, lançamento e Black Friday são campanhas: o card nasce na pipeline comercial normal, marcado com a campanha. Pipeline extra fragmenta relatório e esconde o funil real (capítulo 11). Nunca crie uma pipeline por lançamento: o funil do lançamento roda no Contato (modelo híbrido, capítulo 19). Só se houver recuperação humana na janela de carrinho, use a pipeline única e opcional *[Vendas] Recuperação de Carrinho de Lançamentos (Opcional)* (capítulo 19), diferenciando cada edição pela tag `campaign_prd_*` e pelo campo `campanha_ativa`.

Nomeação: `[Área] Processo` · ex.: *Vendas | High ticket, Aplicação + call*, *CS | Onboarding*. Recorte só entra no nome se o recorte for o processo.

Passagens de bastão: SDR → Closer fica na mesma pipeline comercial; Closer → CS / Onboarding fecha o Card em Ganho e cria um novo Card na pipeline de Onboarding / CS. Veja [Passagens de bastão no capítulo 11](#handoffs).

<a id="mapa"></a>
