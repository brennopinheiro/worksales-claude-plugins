# Extração de Formulários por Origem e Gaps MCP v1.5.0 (v1.0)

## Ordem dos caminhos
1. **Arquivo exportado (primeiro a tentar):** se o sistema do cliente tiver opção de exportar ou baixar o formulário em arquivo (.json, .yaml, .csv ou outro formato estruturado), o cliente exporta e arrasta para a conversa. Guardar em `1_sistema_antigo/formularios/`. Ler só a estrutura (perguntas, tipos, opções, lógica, pontuação, telas de fim, destinos); ignorar respostas e listas de pessoas. Não afirme que um sistema específico tem essa opção sem fonte: pergunte "o seu sistema tem essa opção?".
2. **URL pública:** para formulário linear, sem lógica escondida.
3. **Descrição guiada:** o cliente abre a tela e descreve, uma pergunta por vez; pode copiar e colar o texto. Nunca print.

## Referência técnica por origem (só se houver acesso já configurado; chave nunca no chat)
- **Nível A (100% API, sem navegador):**
  - Typeform: `GET /forms/{form_id}` (fields, hidden, variables/score, welcome/thankyou, logic jumps, webhooks).
  - Tally: `GET /forms/{formId}` + `GET /webhooks` (100 req/min).
  - Google Forms: `GET /v1/forms/{formId}` (OAuth; navegador só se houver Apps Script).
  - Landbot Forms: Bots API `v0-alpha` + MCP oficial.
- **Nível B (API + navegador só para lógica pesada/webhooks):** Jotform (`GET /form/{id}/questions`), Fillout (`GET /v1/api/forms/{formId}`).
- **Nível C (sem API):** Elementor, RD Station, Leadlovers, proprietários -> URL pública para linear; login assistido do cliente só para lógica escondida.

## Gaps reais do MCP v1.5.0 (checklist pós-migração)
- Campos personalizados de Contato e Card existem nativamente (`crm_custom_field_create` com `entity_type: "contact"` ou `"deal"`).
- Conferir na tela da WorkSales: `redirect_url` (redirecionamento pós-envio), `embed_code`, `public_url` e vínculo explícito de cada pergunta ao `custom_field_id` (limite atual: conferir na tela).
