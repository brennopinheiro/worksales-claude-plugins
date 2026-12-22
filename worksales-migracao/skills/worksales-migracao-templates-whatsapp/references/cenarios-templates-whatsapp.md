# Cenários A, B e C de Migração de Templates WhatsApp (v1.0)

## Regra de ouro [FATO]
- `automation_publish` bloqueia automações com template não aprovado pela Meta.
- `campaign_whatsapp_draft_save` exige template `approved`.
- `whatsapp_template_draft_create` cria apenas **rascunho** no editor oficial; revisão e envio à Meta são visuais na tela do canal.

## Cenário A: Mesma conta de mensagens (WABA)
1. Confirmar que a WABA conectada à WorkSales é a mesma que guarda os templates.
2. Listar os modelos antigos pelos caminhos de `ler-modelos-antigos.md`.
3. Conferir via `whatsapp_template_catalog_read`; recriar via `whatsapp_template_draft_create` apenas ausentes ou rejeitados.

## Cenário B: Duas WABAs no mesmo Meta Business
1. Conferir limite de templates e método de pagamento no destino.
2. Filtrar elegíveis: `status: APPROVED` e `quality_score` `GREEN` ou `UNKNOWN`.
3. Copiar em lotes de até 500: `POST /{destination_waba_id}/migrate_message_templates` (`source_waba_id`, `page_number`, `count <= 500`, `template_ids <= 500`).
4. Tratar `failed_templates` (ex.: "Incorrect category", "Formatting error - dangling parameter") corrigindo e recriando via `whatsapp_template_draft_create` ou repetindo com `template_ids`.
5. Conferir rechecagem de categoria (`status: rejected`) e qualidade `UNKNOWN` nas primeiras 24h (rampa de 2 a 4 semanas).

## Cenário C: Troca de Meta Business ou limpeza de legado
1. Guardar o catálogo antigo antes de perder acesso (caminhos de `ler-modelos-antigos.md`).
2. Descartar duplicados, campanhas encerradas e rejeitados antigos; limpar variáveis, categoria e botões.
3. Subir rascunhos via `whatsapp_template_draft_create` (1 por template, com confirmação humana) e enviar na tela do canal.
