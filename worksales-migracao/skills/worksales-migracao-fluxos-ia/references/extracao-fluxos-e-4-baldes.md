# Extração de Fluxos, ManyChat Híbrido e Limites do Flow Builder (v1.0)

## 3 Níveis de extração
1. **Nível 1 (arquivo exportado, primeiro a tentar):** se o sistema do cliente tiver opção de exportar a automação em arquivo (.json, .yaml, .csv ou outro formato estruturado), o cliente exporta e arrasta para a conversa; guardar em `1_sistema_antigo/automacoes/`. Ler gatilhos, condições, ações, mensagens, campos e destinos; ignorar contatos, listas e conversas que venham junto. Não afirme que um sistema específico tem essa opção sem fonte: pergunte "o seu sistema tem essa opção?". Referência técnica, só se o acesso já existir: n8n (REST API / CLI / MCP), Make (blueprint JSON), FrontCRM (JSON inline), Landbot (Bots API `v0-alpha` + MCP), Chatfuel (GraphQL `flow(flowID)`).
2. **Nível 2 Híbrido (ManyChat):** API pública `getFlows`, `getTags`, `getCustomFields`, `getBotFields`, `getGrowthTools` só com a chave já no plugin (respeitar 10 a 100 req/s; estourar bloqueia 24h) + triagem dos 20% a 30% ativos + para os blocos com lógica escondida, o cliente abre o fluxo na tela dele e descreve as regras + checkpoint JSON por `flow_ns`.
3. **Nível 3 (sem arquivo):** o cliente abre a tela e descreve as regras, uma pergunta por vez (gatilho, condições, ações, mensagens); pode copiar e colar o texto das mensagens. Nunca print.

A triagem dos 4 baldes vai na aba `fluxos` da `controle_migracao.xlsx` (coluna `balde`).

## Limites reais do Flow Builder (MCP v1.5.0)
- Catálogo: 36 gatilhos e 39 ações (incluindo `http.request`, `webhook.send`, `automation.continue_flow`, `automation.cancel_related_runs`, `crm.external.received`, `hotmart.purchase.event`, `whatsapp.group.add`, `crm.conversation.group_message_received`).
- Sem nó de código JS/Python e sem loop de array -> vão para o Balde 3 (n8n/Make).
- Máximo de 200 nós e 400 conexões por fluxo (acima de 40 nós usar `graph_json` + `graph_patch`). Dividir com `automation.continue_flow`, nunca com tag disparadora interna.
- **Limites atuais do produto:** campos personalizados ainda fora do gatilho "Campo alterado" e ações "Atualizar contato/oportunidade"; sem gatilho nativo "Entrou no grupo por link de convite".
