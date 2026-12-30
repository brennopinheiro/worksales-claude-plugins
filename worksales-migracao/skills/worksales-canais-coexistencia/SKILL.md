---
name: worksales-canais-coexistencia
description: 'Planeja os canais na mudança: WhatsApp (app Business, API oficial, coexistência e compartilhamento de conta Meta), Instagram e e-mail, o histórico de conversas e a ordem de religar as automações e os chatbots sem perder mensagem. Use quando o cliente perguntar "o que acontece com meu WhatsApp", "vou perder minhas conversas", "posso usar o mesmo número", "como ligo o Instagram", ou logo no começo do projeto.'
---

# WorkSales Migração: Canais, Coexistência e Histórico (v1.0)

## Como conduzir a conversa
**Onde estamos:** Frente paralela A · Canais e WhatsApp.

**Conversa certa:** esta frente roda na sua própria conversa (comando `/worksales-migracao:canais`). Se esta não é a conversa deste tema e já existe `onde_parou.canais`, responda só a dúvida e indique a conversa certa: "abra a conversa dos canais (ou uma conversa nova nesta pasta) e mande `/worksales-migracao:canais`".

**Abra assim:** "O WhatsApp é o coração da sua operação, então ele tem um plano próprio. Vamos ver qual número você usa, como ele está ligado hoje e o que fazer com as conversas antigas, para nenhum cliente ficar sem resposta na troca."

**Pergunte, uma por vez:**
1. **Número por número:** cada WhatsApp de vocês é oficial (API da Meta, por outra empresa) ou não oficial (aplicativo comum ou Business no celular, ligado por QR code)? (Se não souber, me diga onde vocês respondem as mensagens daquele número.)
2. Quem é o dono do Meta Business da empresa e consegue entrar nele? O número vai continuar no mesmo Meta Business ou muda de empresa?
3. As conversas antigas precisam vir para a WorkSales, ficar guardadas fora ou podem ficar para trás? Onde elas estão hoje (sistema antigo, celular, outra plataforma)?
4. Vocês usam Instagram Direct e e-mail com clientes? Por qual domínio enviam e-mail?

**Quem decide:** O cliente decide o destino do histórico e o plano do número. O cliente confere o modelo de conta da Meta e faz o teste com mensagem real depois de conectar, com o assistente guiando.

**Traduza os termos quando aparecerem:**
- **Coexistência**: usar o mesmo número no app Business e na WorkSales ao mesmo tempo.
- **Histórico**: as conversas antigas. Aqui só decidimos o destino e anotamos onde elas estão; a exportação e a subida são feitas pelo cliente na etapa 5, na tela de importação.
- **Conta de mensagens**: a conta de WhatsApp da empresa dentro da Meta, onde ficam os modelos. Nunca use a sigla técnica com o cliente.
- **Religar em ondas**: ligar automações e chatbots uma de cada vez, depois da virada.

**Feche assim:** Entregue o plano por canal em linguagem simples (o que muda, quando, o que o cliente precisa fazer) e registre a decisão do histórico.

### Regras de conversa (valem em toda a jornada)
- **Chave, token ou senha nunca passam pelo chat.** Se o cliente colar uma, não use nem teste: avise que ela ficou exposta, peça para revogar e gerar outra, e peça para gerar outra chave e colocá-la no campo do plugin. Se não der, siga com a estrutura (pipelines, etapas, campos, etiquetas) passada pelo cliente; contatos, oportunidades e conversas só na etapa 5. A chave do sistema antigo entra só no campo do plugin (`/plugin configure worksales-migracao@worksales`), nunca no chat nem em arquivo do projeto.
- **Para o sistema antigo, só as ferramentas de leitura do plugin** (as que começam com `origem_`). Nunca use outro conector do sistema antigo que esteja instalado. Erro de permissão numa leitura não se repete: diga ao cliente o que não deu para ler e siga sem. Se precisar de algo que uma ferramenta já devolveu (por exemplo, depois que a conversa foi resumida), leia de novo com a ferramenta ou use a aba `inventario_origem`; nunca leia os arquivos internos da conversa.
- **Decisão do projeto fica na pasta do projeto** (planilha, `estado_do_projeto.yaml` ou `3_documentos/`), nunca na memória do assistente: outra conversa ou outra pessoa do time precisa achar ali. Ex.: o padrão de escrita das etiquetas fica na aba `tags` e no `LEIA-ME.md`.
- Fale com o cliente em português simples, como um consultor paciente. Explique o porquê de cada passo em uma frase.
- Faça uma pergunta por vez e dê um exemplo de resposta. Se a pessoa não souber, ofereça a opção mais comum e siga.
- Nunca mostre nome de ferramenta, código interno ou nome de gate. Os comandos que o cliente digita (`/worksales-migracao:...`) podem e devem ser mostrados. Fale do efeito: "vou ler seus pipelines", "salvei o desenho na pasta do projeto".
- Antes de qualquer mudança na WorkSales, mostre a prévia em palavras simples e espere um "sim" claro para aquela prévia.
- Ao abrir e ao fechar, diga onde o projeto está no mapa da jornada (veja a skill `worksales-migracao-orquestrador`).
- Registre cada aprovação do cliente no estado do projeto com nome e data. Aprovação é a pessoa dizer, por escrito no chat, que concorda.

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave no `estado_do_projeto.yaml` só a entrada `onde_parou.canais` (relendo o arquivo na hora e trocando só essa entrada; nunca salve a partir de uma cópia lida antes) com skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Base no playbook
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap16-canais-consentimento.md`, `references/cap05-entrou-contatado-whatsapp.md`, `references/cap15-migracao.md`. Se um resumo desta skill divergir do playbook, vale o playbook, exceto nas regras do plugin: ordem dos dados (estrutura antes, contatos e oportunidades só na etapa 5), importação feita pelo cliente na tela, nunca pedir print e nunca chave no chat. Nessas, vale o plugin.

## Objetivo e quando usar
Inventariar canais e comportamentos no início do projeto, definir a estratégia de virada por número de WhatsApp (novo modelo Meta, compartilhamento, coexistência e Conversation Routing), conduzir a decisão do histórico de mensagens (destino e onde ele existe hoje; a exportação e a subida ficam para a etapa 5) e planejar o religamento em ondas. O catálogo de templates oficiais de WhatsApp é delegado à skill `worksales-migracao-templates-whatsapp`.

## Pré-requisitos e entradas
- Canais do cliente: WhatsApp (app Business, Cloud API por outro parceiro ou não oficial), Instagram e e-mail.
- Donos dos ativos: Meta Business Portfolio, número, conta de mensagens e DNS do domínio de e-mail.
- Inventário de comportamento: automações, agentes de IA, sequências, SLA, webhooks de gateway e regras de distribuição.

## Passo a passo executável
1. **Ler estado atual na WorkSales (somente leitura):** `crm_inbox_list`, `whatsapp_template_catalog_read`, `automation_catalog_read`, `ai_agent_lifecycle_read`, `crm_distribution_read`, `crm_webhook_read`. Para canais conectados, coexistência e e-mail, consultar pelo painel (`worksales_painel_buscar` → `worksales_painel_consultar`), sem supor o nome do subcomando.
2. **Gerar `3_documentos/canais/inventario_canais.md`:** documentar modelo de conta WhatsApp (novo modelo Meta de 23/09/2026 usa compartilhamento aditivo com o novo parceiro, não migração de número), limites do Instagram (20 mensagens recentes por conversa, token 60 dias) e DNS de e-mail (SPF, DKIM, DMARC e aquecimento).
3. **Definir plano por número de WhatsApp:** para cada número, o tipo (oficial ou não oficial).
   - **Oficial:** escolher entre compartilhamento de conta, coexistência (número no app Business: 180 dias de texto 1:1, mídia só dos últimos 14 dias, sem grupos, janela de 24h para iniciar sincronização) ou corte limpo. Incluir checagem de **Conversation Routing** no Meta Business Suite e teste com mensagem real de número próprio após conectar.
   - **Não oficial:** não tem modelos de mensagem. A conexão é feita aqui, pela ferramenta de conexão de WhatsApp não oficial da WorkSales (`whatsapp_unofficial_connection_prepare`), com prévia e o "sim" do cliente; o cliente lê o QR code no celular. Avise que, se mais tarde esse número (ou essas mensagens) for para um número oficial, as mensagens que iniciam conversa passam a exigir modelo aprovado (frente B).
4. **Passagem para a frente B (modelos):** na aba `canais` da `controle_migracao.xlsx`, grave por número `tipo_numero` (oficial|nao_oficial), `business_destino`, `conta_whatsapp_destino` e, quando a conta de destino for conectada à WorkSales, `data_conexao_worksales`. A frente B lê dali e não pergunta de novo. A conexão da conta oficial de destino precisa sair com folga antes do Dia D (pelo menos uma semana), porque a Meta pode levar dias para aprovar os modelos.
5. **Decidir o histórico de mensagens (gate `historico_mensagens_decidido`):** o cliente escolhe migrar, arquivar fora (consultável) ou assumir a perda, e você anota onde o histórico existe hoje (sistema antigo, celular, outra plataforma) e o risco de prazo (a Cloud API guarda no máximo 30 dias; algumas plataformas guardam pouco). Nesta frente **não** se exporta nem se importa conversa pelo MCP. Se o cliente decidiu migrar, a exportação e a subida (arquivo `05_conversas_parteNN.csv`, modelo Conversas) acontecem na etapa 5 pela tela Contatos › Importações, feitas pelo cliente (`/worksales-migracao:planilhas` e `/worksales-migracao:importar`). Se houver risco de o histórico sumir antes da etapa 5, registre a data-limite no `inventario_canais.md` e em `onde_parou.canais` para a trilha principal.
6. **Montar a aba `canais` e webhooks em modo sombra:** classificar cada comportamento antigo (redesenhar, aposentar, adiar). Planejar webhooks de gateway (Hotmart, Kiwify, Stripe, Asaas) em modo sombra por 3 a 7 dias testando os 5 eventos críticos com idempotência.
7. **Planejar religamento em ondas:** automações e agentes ficam desligados na carga e voltam um por vez **só depois do `go_nogo`**, verificando a regra de "lead já tem dono" antes de ligar rodízio. Antes de religar, confira no `estado_do_projeto.yaml` se o gate `go_nogo` está fechado; se estiver aberto, grave em `onde_parou.canais` o `pendente_do_cliente`: "aguardando etapa 6 (go/no-go)" e pare.

## Regras invioláveis
- Leitura é livre; **nunca enviar mensagem (`channel_message_send`), publicar automação (`automation_publish`), publicar agente (`ai_agent_publish`) ou disparar campanha sem aprovação explícita** + releitura pelo MCP.
- `automation_draft_create` salva rascunho direto sem prévia: só chamar com pedido explícito.
- Nenhum envio em e-mail ou WhatsApp antes de a lista de quem não quer receber mensagens estar na WorkSales. Como essa lista entra na WorkSales é a confirmar com o time WorkSales; não importe nem grave nada em massa pelo MCP.
- Nesta frente não se exporta nem se importa histórico. Histórico só entra na etapa 5, pela tela, **depois dos contatos importados**: se alguém pedir antes, confira o gate `piloto_aprovado` no `estado_do_projeto.yaml` e, na aba `importacoes`, se os arquivos `03_contatos_parteNN.csv` já subiram; se faltar qualquer um, grave `pendente_do_cliente`: "aguardando etapa 5 (contatos importados)" e pare.
- **Número trocado:** se o cliente trocou o número de alguém (ou vai trocar o da empresa), a conversa não muda telefone: o `contact_phone` das conversas só localiza o contato. Anote em `3_documentos/canais/inventario_canais.md` quem trocou de número; na etapa 5, a troca entra importando Contatos de novo com o mesmo `external_id` e o telefone novo, escolhendo atualizar os que já existem, antes de subir as conversas.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- `3_documentos/canais/inventario_canais.md`, aba `canais` da `controle_migracao.xlsx` e plano de religamento em ondas prontos.
- Decisão de histórico formalizada (gate `historico_mensagens_decidido`), com onde ele está hoje e o prazo de risco anotados.
- Aba `canais` com `tipo_numero`, `business_destino`, `conta_whatsapp_destino` e `data_conexao_worksales` por número.
- Teste de Conversation Routing e webhooks em modo sombra previstos no runbook de virada.

## Próxima skill recomendada
Diga ao cliente o que fazer, sem rodar aqui:
- Modelos do WhatsApp oficial: "abra uma conversa nova nesta pasta e mande `/worksales-migracao:modelos-whatsapp`".
- Automações e chatbots: "abra uma conversa nova nesta pasta e mande `/worksales-migracao:automacoes`".
- Go/no-go e virada: "na conversa principal, mande `/worksales-migracao:virada`".
