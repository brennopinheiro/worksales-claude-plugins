> **Neste arquivo:** 1 · WhatsApp Business API (Meta): confirmar o modelo da conta antes do runbook · 1.1 · Coexistência com o app WhatsApp Business: limites exatos · 1.2 · Importar o histórico de mensagens na WorkSales · 2 · Instagram Direct, E-mail e Privacidade na WorkSales · 3 · Deduplicação entre canais: o 9º dígito do WhatsApp

## 16 · Canais, conversas e consentimento na migração

**Status: Regras Meta/Google + WorkSales hoje**. WhatsApp, e-mail e privacidade por canal existem no painel WorkSales. Instagram segue com lacuna de status via MCP v1.5.0. Regras oficiais Meta e Google abaixo valem em qualquer migração.

Este capítulo elimina a dependência de playbooks externos: reúne tudo o que quebra na migração de **WhatsApp, Instagram, e-mail e consentimento**, com base direta na documentação oficial da Meta e do Google.

> **Em resumo:** Migrar contatos não resolve os canais. No WhatsApp e no Instagram, se o roteamento de conversas não apontar para a WorkSales, o canal aparece conectado, mas as mensagens continuam chegando no sistema antigo.

### 1 · WhatsApp Business API (Meta): confirmar o modelo da conta antes do runbook

> **Atenção obrigatória antes de escrever o runbook:** a Meta lançou o **novo modelo de contas** em 23/09/2026 (rollout em etapas). Confirme no WhatsApp Manager qual modelo a conta do cliente usa, as regras de troca de parceiro são diferentes.

Passo a passo em

capítulo 15, seção 8

.

| Tema | O que fazer e o que esperar (fontes oficiais Meta) | Risco se ignorar |
| --- | --- | --- |
| **Modelo novo (desde 23/09/2026) × antigo** | No **modelo novo**, a conta WhatsApp (número, nome, quality rating) fica separada da conta de mensagens (templates, cobrança, webhooks). **Migrar número entre parceiros não é suportado**: o cliente *compartilha* a conta WhatsApp com o novo parceiro, sem downtime (e o parceiro antigo não sai sozinho). No modelo antigo (WABA única), existia migração de número entre parceiros. | Tentar migração programática em conta no modelo novo é rejeitado pela Meta. |
| **Conversation Routing (roteamento)** | Depois de conectar a WorkSales, ajustar explicitamente o **Conversation Routing** no Meta Business Suite para o novo parceiro responder às conversas. O parceiro novo não substitui automaticamente o anterior. | Canal aparece “Ready”, mas mensagens seguem indo para o provedor antigo (BSPs como 360dialog documentam o erro `#131070`: outro app controlando a thread). |
| **Templates e rampa de 2–4 semanas** | Templates pertencem à conta de mensagens e não são compartilhados. Copie aprovados (qualidade verde/desconhecida) via Template Migration API ou recrie com antecedência. Ao migrar para uma nova conta de mensagens, **quality rating e tier voltam à linha de base**, com rampa de **2 a 4 semanas**, e passam por nova checagem de categoria. | Campanhas travam na semana da virada ou templates úteis viram rejeitados/marketing. |
| **Tier de mensagens** | O limite pertence ao *business portfolio* (compartilhado entre os números). Reaproveite o portfólio verificado existente sempre que possível: um portfólio novo começa em **250/dia** e precisa subir para 2.000 por verificação ou volume de templates de alta qualidade. | Operação que disparava milhares por dia fica presa em 250/dia. |
| **Histórico (30 dias) e Coexistence** | A Cloud API guarda mensagens por no máximo **30 dias** (não puxa histórico longo da Meta). Se o cliente vem do **app WhatsApp Business**: sem *coexistence*, desregistrar o app apaga o histórico do aparelho (faça backup antes); com parceiro que suporta coexistence, app e API funcionam juntos preservando o histórico. Para histórico longo do CRM antigo, importe via `crm_import` (`messages`) com `sent_at` real. | Perda irreversível do histórico no celular ou expectativa falsa de que a Meta “puxa tudo”. |
| **Opt-in, opt-out e janela de 24h** | A Meta exige **opt-in** comprovável antes de enviar mensagem ativa (e a LGPD exige base legal). Migre data, canal e evidência do opt-in + lista de supressão/opt-out no passo 4. Mensagens livres só valem dentro da janela de 24h após a última mensagem do cliente; fora dela, apenas template aprovado. | Bloqueio de número, queda de quality rating e passivo LGPD logo na primeira semana. |

### 1.1 · Coexistência com o app WhatsApp Business: limites exatos

Coexistência é conectar à Cloud API um número que já está no **app WhatsApp Business**, mantendo os dois funcionando. Exige app na versão 2.24.17 ou maior e parceiro que seja Solution Partner ou Tech Provider. Também está prevista no novo modelo de contas.

| Ponto | Regra oficial da Meta | O que fazer |
| --- | --- | --- |
| **Aceite do histórico** | O dono do app escolhe se compartilha o histórico de conversas no momento do onboarding. | Combinar antes com o cliente para ele aceitar o compartilhamento. |
| **Janela de 24 horas** | A sincronização não é automática: depois do onboarding, o parceiro precisa iniciá-la pela SMB App Data API em até **24 horas**. Se não fizer, o cliente precisa ser desconectado e refazer o fluxo. | Agendar a conexão com quem vai iniciar a sincronização do lado da WorkSales. |
| **Mensagens de texto** | Os webhooks `history` descrevem todas as mensagens enviadas ou recebidas nos **180 dias** anteriores ao onboarding, só em conversas 1:1. Grupos não sincronizam. A sincronização vem em fases (dia 0 a 1, dia 1 a 90, dia 90 a 180) até `progress` = 100. | Esperar `progress` = 100 antes de considerar o histórico completo. |
| **Mídia** | Os IDs de mídia chegam em webhooks separados e **só para mídias dos 14 dias** anteriores ao onboarding. | Não prometer áudios, imagens e documentos mais antigos que 14 dias. |
| **Recusa do cliente** | Se o cliente recusou, volta o erro 2593109 (sincronização de histórico desligada pelo negócio no app). | Refazer o onboarding com o aceite, se o histórico for necessário. |
| **Limitações no app** | Throughput fixo de 20 mensagens por segundo em coexistência. Listas de transmissão, mensagens temporárias, ver uma vez e localização em tempo real ficam desativadas no app. | Avisar o time do cliente antes da conexão. |
| **Embedded Signup** | As versões v2 e v3 foram descontinuadas em 15/10/2026; as sessões rodam como v4. | Usar o fluxo de conexão atual da WorkSales. |

> **Coexistência não resolve número que já está na API Oficial por outro CRM.** Ela vale para número que está no app. Número que já está só na Cloud API por outro parceiro entra por **compartilhamento** no modelo novo, e o histórico vem por **exportação do CRM antigo**: compartilhar o número não leva para a WorkSales as mensagens guardadas no banco do sistema anterior.

Na WorkSales, o painel tem a consulta `whatsapp_coexistence` (hoje `sync: []`) e existe conexão alternativa por QR Code (`whatsapp_unofficial_connection_prepare`). Ainda falta confirmar com a software house se a WorkSales suporta coexistência oficial e número compartilhado no modelo novo.

### 1.2 · Importar o histórico de mensagens na WorkSales

#### Como funciona (`crm_import`, tipo `messages`)

- Só **Dono ou Admin**. Três etapas: `create` (`kind: messages`, com `options: {channel_id}`) → `stage` (até **100 linhas** por chamada) → `confirm`.
- Prévia antes de gravar: `preview-messages` (`source`, `channel_id`, `rows`).
- Payload por mensagem: `external_id`, `conversation_external_id`, `contact_external_id` ou `contact_phone`, `body`, `direction` (`inbound`/`outbound`), `sent_at` (ISO **com fuso**) e `sender_name`.
- Ordem: **contatos antes das conversas** e oportunidades. Acompanhamento por `list`, `errors` e `crm_import_read`.

#### Ainda a confirmar antes da carga

- Qual `channel_id` usar para histórico (a conta hoje tem 0 canais conectados).
- Se mídia entra: o payload documentado só tem `body`.
- Se reprocessar o mesmo `external_id` duplica e se a importação dispara automação.
- Como a conversa importada aparece na inbox.
- Se a importação de mensagens pode ser feita pelo MCP ou só pela tela.

#### De onde tirar o histórico do sistema de origem

| Origem | Caminho real | Limite prático |
| --- | --- | --- |
| App WhatsApp Business (celular) | Exportar conversa, uma conversa por vez, em arquivo de texto | Manual; sem exportação em massa nativa. |
| App WhatsApp Business + coexistência | Sincronização pela Meta para o parceiro novo | 180 dias de conversas 1:1, mídia só 14 dias, sem grupos, janela de 24h. |
| Outro BSP / API Oficial | Exportar do banco do BSP/CRM | A Meta não entrega histórico além dos 30 dias de retenção da Cloud API. |
| Kommo | API `GET /api/v4/talks/{talk_id}/messages` (escopo "External chat history", até 250 por página) | A exportação da tela não inclui conversas. A coexistência do Kommo traz só chats ativos nos últimos 30 dias. |
| RD Station Conversas | API v2 `GET /v2/messages/history`, até 100 por página | Só planos Pro e Advanced; resposta criptografada (JWE). |
| HubSpot, Chatwoot, Evolution API | APIs de conversas e mensagens de cada plataforma | Precisa de token com escopo e paginar conversas e mensagens. |
| uazapi | `POST /message/find`, `POST /chat/find`, `POST /message/history-sync` | Retenção local de até 7 dias; salvar o bruto logo após recuperar. |

**Recomendação:** exportar o histórico **antes** de qualquer troca, pela API quando existir, e guardar o bruto. Onde não há exportação em massa, manter o sistema antigo em leitura por um período e levar para a WorkSales só as conversas ativas relevantes. Rodar `preview-messages`, depois 1 conversa, depois o piloto, e só então a carga.

### 2 · Instagram Direct, E-mail e Privacidade na WorkSales

#### **[Instagram Direct (Meta)]**

- **Elegibilidade:** conta profissional (business ou creator), via Página vinculada ou Instagram Login.
- **Token expira em 60 dias:** agende renovação automática e alerta antes de vencer, senão o canal cai sem aviso.
- **Janela de resposta:** 24h padrão (até 7 dias para Click-to-Direct). Conversa migrada fora da janela não pode ser retomada livremente.
- **Limites de histórico pela API:** apenas as **20 mensagens mais recentes** por conversa; solicitações na pasta *Requests* inativas há **30 dias** somem; pastas (*Primary/General/Requests*) não vêm na API.
- **Vários apps:** configure *Conversation Routing* (o antigo Handover Protocol foi descontinuado) para evitar resposta duplicada.

#### **[E-mail (remetente & entrega)]**

- **Autenticação obrigatória:** SPF ou DKIM para todo remetente; acima de 5.000/dia para Gmail exige **SPF + DKIM + DMARC + PTR + TLS** e taxa de spam abaixo de **0,30%** no Postmaster Tools.
- **Aquecimento:** ao trocar de infraestrutura ou domínio/remetente, suba o volume em degraus monitorando bounce e deferral.
- **Supressão antes do envio:** importe descadastrados (opt-outs) e hard bounces antes de ativar qualquer automação de e-mail.
- **Teste real:** valide entrega na caixa de entrada em Gmail, Outlook e domínio próprio, não confie só no status “enviado”.

#### **[Privacidade por canal na WorkSales]**

- **Antes de liberar o inbox:** defina quem vê qual canal (ex.: time comercial vê WhatsApp de vendas; CS vê WhatsApp de suporte; diretoria vê tudo).
- **Vínculo contato × conversa:** garanta telefone em formato E.164 na carga para a primeira mensagem nova no WhatsApp casar automaticamente com o contato migrado sem criar duplicata.
- **Aviso ao time no Instagram:** responder por app externo move a conversa para a pasta *General* no app do Instagram e mensagens via API só marcam como lidas após resposta.

### 3 · Deduplicação entre canais: o 9º dígito do WhatsApp

O mesmo contato pode chegar pelo e-mail do gateway, pelo telefone do formulário com o 9º dígito, pelo `wa_id` do WhatsApp que pode vir sem o 9º dígito e pelo @ do Instagram. A regra de normalização e o teste com número brasileiro real estão em [Os 4 pontos cegos da virada, no capítulo 15](#pontos-cegos).

<a id="formularios"></a>
