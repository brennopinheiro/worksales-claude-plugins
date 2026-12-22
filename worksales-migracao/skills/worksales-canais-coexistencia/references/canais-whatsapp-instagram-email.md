# Playbook de Canais na Migração (v1.0)

## WhatsApp Business API (Meta)
- **Novo modelo de contas (desde 23/09/2026):** migrar número entre Solution Partners não é suportado. O cliente compartilha a conta WhatsApp de forma aditiva com o novo parceiro e decide quando remover o antigo.
- **Conversation Routing:** com dois parceiros no número, o roteamento no Meta Business Suite define quem recebe mensagens de entrada. Sempre testar enviando mensagem de um número próprio logo após conectar.
- **Coexistência (app WhatsApp Business):** sincroniza chats 1:1 de até 180 dias (texto) e mídia dos 14 dias anteriores ao onboarding; grupos não sincronizam; parceiro precisa iniciar sincronização em até 24h. Não serve para número já exclusivo em Cloud API.
- **Retenção:** Cloud API retém no máximo 30 dias. Exportar histórico do CRM antigo antes da troca.

## Importação de histórico na WorkSales
- Operação de painel `crm_import` com `kind: messages`, `options.channel_id`, `preview-messages`, stage em lotes de até 100 linhas.
- Campos: `external_id`, `conversation_external_id`, `contact_external_id` ou `contact_phone`, `body`, `direction` (`inbound`/`outbound`), `sent_at` (ISO com fuso), `sender_name`.
- Exportação por origem: Kommo (API External chat history), RD Conversas (Pro/Advanced, criptografado), HubSpot/Chatwoot/Evolution (API paginada), uazapi (7 dias locais), app WhatsApp (1 conversa por vez em texto).

## Instagram e E-mail
- **Instagram:** detalhe de 20 mensagens recentes por conversa; token expira em 60 dias.
- **E-mail:** configurar SPF, DKIM e DMARC, aquecer domínio e importar todos os opt-outs em `crm_contact_privacy` antes de qualquer disparo.
