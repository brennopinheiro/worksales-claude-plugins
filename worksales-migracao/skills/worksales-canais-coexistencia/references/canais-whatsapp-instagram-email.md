# Playbook de Canais na Migração (v1.0)

## WhatsApp Business API (Meta)
- **Novo modelo de contas (desde 23/09/2026):** migrar número entre Solution Partners não é suportado. O cliente compartilha a conta WhatsApp de forma aditiva com o novo parceiro e decide quando remover o antigo.
- **Conversation Routing:** com dois parceiros no número, o roteamento no Meta Business Suite define quem recebe mensagens de entrada. Sempre testar enviando mensagem de um número próprio logo após conectar.
- **Coexistência (app WhatsApp Business):** sincroniza chats 1:1 de até 180 dias (texto) e mídia dos 14 dias anteriores ao onboarding; grupos não sincronizam; parceiro precisa iniciar sincronização em até 24h. Não serve para número já exclusivo em Cloud API.
- **Retenção:** Cloud API retém no máximo 30 dias. Anote onde o histórico está e o prazo de risco; a exportação é feita pelo cliente na etapa 5.
- **Número não oficial (QR code):** não tem modelos de mensagem. Conexão pela frente A (`whatsapp_unofficial_connection_prepare`, com prévia e sim do cliente).

## Histórico de conversas: onde está e quando sobe
- Nesta frente só se decide o destino (gate `historico_mensagens_decidido`) e se anota onde o histórico existe. Nada é exportado nem importado pelo MCP.
- Na etapa 5, o cliente exporta e sobe pela tela Contatos › Importações, depois dos contatos, no modelo Conversas: `external_id;contact_external_id;contact_phone;conversation_external_id;deal_external_id;body;direction;sent_at;sender_name` (arquivo `05_conversas_parteNN.csv`).
- Onde o histórico costuma existir por origem: Kommo (API de histórico de chat externo), RD Conversas (Pro/Advanced, criptografado), HubSpot/Chatwoot/Evolution (API paginada), uazapi (7 dias locais), app WhatsApp (1 conversa por vez em texto).

## Instagram e E-mail
- **Instagram:** detalhe de 20 mensagens recentes por conversa; token expira em 60 dias.
- **E-mail:** configurar SPF, DKIM e DMARC, aquecer o domínio e ter a lista de quem não quer receber mensagens na WorkSales antes de qualquer disparo (como essa lista entra: a confirmar com o time WorkSales).
