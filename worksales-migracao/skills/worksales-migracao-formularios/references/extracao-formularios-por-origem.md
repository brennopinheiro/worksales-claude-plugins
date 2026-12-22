# Extração de Formulários por Origem e Gaps MCP v1.5.0 (v1.0)

## Ranking de extração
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
