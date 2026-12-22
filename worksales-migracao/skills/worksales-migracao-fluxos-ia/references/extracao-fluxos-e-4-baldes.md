# Extração de Fluxos, ManyChat Híbrido e Limites do Flow Builder (v1.0)

## 3 Níveis de extração
1. **Nível 1 (JSON completo sem navegador):** n8n (REST API / CLI / MCP), Make (blueprint JSON), FrontCRM (JSON inline), Landbot (Bots API `v0-alpha` + MCP), Chatfuel (GraphQL `flow(flowID)`).
2. **Nível 2 Híbrido (ManyChat):** API pública `getFlows`, `getTags`, `getCustomFields`, `getBotFields`, `getGrowthTools` (respeitar 10 a 100 req/s; estourar bloqueia 24h) + triagem dos 20% a 30% ativos + login assistido do cliente na tela + abrir por URL do `ns`, exportar PNG em Share e inspecionar só blocos com lógica escondida + checkpoint JSON por `flow_ns`.
3. **Nível 3 (sem API/export):** reconstrução guiada com o cliente.

## Limites reais do Flow Builder (MCP v1.5.0)
- Catálogo: 36 gatilhos e 39 ações (incluindo `http.request`, `webhook.send`, `automation.continue_flow`, `automation.cancel_related_runs`, `crm.external.received`, `hotmart.purchase.event`, `whatsapp.group.add`, `crm.conversation.group_message_received`).
- Sem nó de código JS/Python e sem loop de array -> vão para o Balde 3 (n8n/Make).
- Máximo de 200 nós e 400 conexões por fluxo (acima de 40 nós usar `graph_json` + `graph_patch`). Dividir com `automation.continue_flow`, nunca com tag disparadora interna.
- **Limites atuais do produto:** campos personalizados ainda fora do gatilho "Campo alterado" e ações "Atualizar contato/oportunidade"; sem gatilho nativo "Entrou no grupo por link de convite".
