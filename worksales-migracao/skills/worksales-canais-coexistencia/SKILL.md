---
name: worksales-canais-coexistencia
description: 'Planeja os canais na mudança: WhatsApp (app Business, API oficial, coexistência e compartilhamento de conta Meta), Instagram e e-mail, o histórico de conversas e a ordem de religar as automações e os chatbots sem perder mensagem. Use quando o cliente perguntar "o que acontece com meu WhatsApp", "vou perder minhas conversas", "posso usar o mesmo número", "como ligo o Instagram", ou logo no começo do projeto.'
---

# WorkSales Migração: Canais, Coexistência e Histórico (v1.0)

## Como conduzir a conversa
**Onde estamos:** Frente paralela A · Canais e WhatsApp.

**Abra assim:** "O WhatsApp é o coração da sua operação, então ele tem um plano próprio. Vamos ver qual número você usa, como ele está ligado hoje e o que fazer com as conversas antigas, para nenhum cliente ficar sem resposta na troca."

**Pergunte, uma por vez:**
1. Seu WhatsApp é o aplicativo Business no celular ou a API oficial por outra empresa? (Se não souber, me diga onde vocês respondem as mensagens.)
2. Quem é o dono do Meta Business da empresa e consegue entrar nele?
3. As conversas antigas precisam vir para a WorkSales, ficar guardadas fora ou podem ficar para trás?
4. Vocês usam Instagram Direct e e-mail com clientes? Por qual domínio enviam e-mail?

**Quem decide:** O cliente decide o destino do histórico e o plano do número. O cliente confere o modelo de conta da Meta e faz o teste com mensagem real depois de conectar, com o assistente guiando.

**Traduza os termos quando aparecerem:**
- **Coexistência**: usar o mesmo número no app Business e na WorkSales ao mesmo tempo.
- **Histórico**: as conversas antigas; algumas plataformas guardam só por pouco tempo, por isso exportamos antes.
- **Religar em ondas**: ligar automações e chatbots uma de cada vez, depois da virada.

**Feche assim:** Entregue o plano por canal em linguagem simples (o que muda, quando, o que o cliente precisa fazer) e registre a decisão do histórico.

### Regras de conversa (valem em toda a jornada)
- **Chave, token ou senha nunca passam pelo chat.** Se o cliente colar uma, não use nem teste: avise que ela ficou exposta, peça para revogar e gerar outra, e ofereça o conector com login (botão Conectar) ou a exportação em planilha. A chave do sistema antigo entra só no campo do plugin (`/plugin configure worksales-migracao@worksales`), nunca no chat nem em arquivo do projeto.
- Fale com o cliente em português simples, como um consultor paciente. Explique o porquê de cada passo em uma frase.
- Faça uma pergunta por vez e dê um exemplo de resposta. Se a pessoa não souber, ofereça a opção mais comum e siga.
- Nunca mostre nome de ferramenta, comando, código interno ou nome de gate. Fale do efeito: "vou ler seus pipelines", "salvei o desenho na pasta do projeto".
- Antes de qualquer mudança na WorkSales, mostre a prévia em palavras simples e espere um "sim" claro para aquela prévia.
- Ao abrir e ao fechar, diga onde o projeto está no mapa da jornada (veja a skill `worksales-migracao-orquestrador`).
- Registre cada aprovação do cliente no estado do projeto com nome e data. Aprovação é a pessoa dizer, por escrito no chat, que concorda.

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave, no bloco `onde_parou` do `estado_do_projeto.yaml`, só a entrada desta conversa (skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Base no playbook
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap16-canais-consentimento.md`, `references/cap05-entrou-contatado-whatsapp.md`, `references/cap15-migracao.md`. Se um resumo desta skill divergir do playbook, vale o playbook.

## Objetivo e quando usar
Inventariar canais e comportamentos no início do projeto, definir a estratégia de virada por número de WhatsApp (novo modelo Meta, compartilhamento, coexistência e Conversation Routing), conduzir a decisão e importação do histórico de mensagens e planejar o religamento em ondas. O catálogo de templates oficiais de WhatsApp é delegado à skill `worksales-migracao-templates-whatsapp` (2.11).

## Pré-requisitos e entradas
- Canais do cliente: WhatsApp (app Business, Cloud API por outro parceiro ou não oficial), Instagram e e-mail.
- Donos dos ativos: Meta Business Portfolio, número, conta de mensagens (WABA) e DNS do domínio de e-mail.
- Inventário de comportamento: automações, agentes de IA, sequências, SLA, webhooks de gateway e regras de distribuição.

## Passo a passo executável
1. **Ler estado atual na WorkSales (somente leitura):** `crm_inbox_list`, `whatsapp_template_catalog_read`, `automation_catalog_read`, `ai_agent_lifecycle_read`, `crm_distribution_read`, `crm_webhook_read`, `crm_import_read` e `worksales_painel_consultar` (`list_connected_channel_accounts`, `get_whatsapp_admin_snapshot`, `email_channel`, `whatsapp_coexistence`, `list_automations`, `list_automation_runs`, `list_deal_operational_slas`).
2. **Gerar `3_documentos/canais/inventario_canais.md`:** documentar modelo de conta WhatsApp (novo modelo Meta de 23/09/2026 usa compartilhamento aditivo com o novo parceiro, não migração de número), limites do Instagram (20 mensagens recentes por conversa, token 60 dias) e DNS de e-mail (SPF, DKIM, DMARC e aquecimento).
3. **Definir plano por número de WhatsApp:** escolher entre compartilhamento de conta, coexistência (número no app Business: 180 dias de texto 1:1, mídia só dos últimos 14 dias, sem grupos, janela de 24h para iniciar sincronização) ou corte limpo. Incluir checagem de **Conversation Routing** no Meta Business Suite e teste com mensagem real de número próprio após conectar.
4. **Decidir histórico de mensagens (gate `historico_mensagens_decidido`):** alinhar com o cliente (migrar, arquivar consultável ou assumir perda). Exportar o bruto antes de qualquer troca (Cloud API retém no máximo 30 dias). Quando migrar, transformar no payload `messages` para `crm_import` (`kind: messages`), rodar `preview-messages`, testar 1 conversa, piloto e carga (sempre após contatos).
5. **Montar a aba `canais` da `controle_migracao.xlsx` e webhooks em modo sombra:** classificar cada comportamento antigo (redesenhar, aposentar, adiar). Planejar webhooks de gateway (Hotmart, Kiwify, Stripe, Asaas) em modo sombra por 3 a 7 dias testando os 5 eventos críticos com idempotência.
6. **Planejar religamento em ondas:** automações e agentes ficam desligados na carga e voltam um por vez após o Go/No-Go, verificando regra de "lead já tem dono" antes de ligar rodízio.

## Regras invioláveis
- Leitura é livre; **nunca enviar mensagem (`channel_message_send`), publicar automação (`automation_publish`), publicar agente (`ai_agent_publish`) ou disparar campanha sem aprovação explícita** + releitura pelo MCP.
- `automation_draft_create` salva rascunho direto sem prévia: só chamar com pedido explícito.
- Importar opt-outs (`crm_contact_privacy`) e prova de opt-in antes de qualquer envio em e-mail ou WhatsApp.
- Histórico de mensagens só entra após os contatos e após `preview-messages` aprovado.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- `3_documentos/canais/inventario_canais.md`, aba `canais` da `controle_migracao.xlsx` e plano de religamento em ondas prontos.
- Decisão de histórico formalizada (gate `historico_mensagens_decidido`) e bruto exportado antes da troca de parceiro.
- Teste de Conversation Routing e webhooks em modo sombra previstos no runbook de virada.

## Próxima skill recomendada
- Para o catálogo de templates oficiais de WhatsApp: `worksales-migracao-templates-whatsapp` (2.11).
- Para fluxos e agentes de IA: `worksales-migracao-fluxos-ia` (2.9).
- Para Go/No-Go e validação pós-virada: `worksales-validacao-golive` (2.7).
