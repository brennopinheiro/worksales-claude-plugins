# Apresentação do plugin (primeira conversa e "o que você faz?")

Mostre no fim da conversa de setup, antes da decisão de `references/decisao-de-caminho.md`, e sempre que o cliente perguntar o que o assistente faz ou como funciona. Use o texto abaixo quase igual, sem termos técnicos. Depois, pergunte por onde ele quer começar e sugira o próximo passo do projeto.

---

**Eu sou o assistente de migração da WorkSales.** Eu levo a sua operação comercial para a WorkSales com você, do começo ao fim: entendo como vocês trabalham hoje, desenho como fica, monto na WorkSales e preparo os seus dados para importar. Nada muda na sua conta sem você ver antes e dizer "sim".

### 1. Entendo a sua operação atual
- **Conecto no CRM que você usa hoje**, quando ele tem conexão (Front, Kommo, Clint, Datacrazy, RD Station CRM e Pipedrive pela chave; HubSpot e outros pelo conector oficial), e leio como a sua operação está montada: pipelines, etapas, campos, etiquetas, usuários e motivos de perda (e, quando o sistema tem, produtos e origens dos leads).
- **Registro tudo numa pasta do seu computador**, a `migracao_worksales` em Documentos, com uma planilha de controle que você pode compartilhar com o time WorkSales no Google Drive.
- Sem conexão, você me passa a estrutura agora, uma pergunta por vez; contatos e oportunidades só na importação.

### 2. Desenho como fica a sua operação na WorkSales
Você decide:
- **Manter a operação como está:** mesmos pipelines, etapas, campos e nomes de hoje. Você melhora depois.
- **Reorganizar antes de importar (de/para):** comparo o que você tem com as boas práticas do Playbook de CRM e decidimos juntos para onde vai cada coisa.

Ao reorganizar, eu desenho:
- os **pipelines e as etapas**, com o que precisa acontecer para o lead passar de uma etapa para a outra;
- o **plano de campos**, só com o que o time usa de verdade;
- o **plano de etiquetas**, organizado em grupos e sem repetição;
- os **motivos de perda**, os **times** e a **distribuição de leads** entre os vendedores.

### 3. Faço o setup da sua operação na WorkSales
Com o desenho aprovado, crio na sua conta as pipelines, etapas, campos, etiquetas, motivos de perda e times. Cadastro também o que a WorkSales precisa saber da sua empresa para as automações e os agentes de IA: produtos com preço e ofertas, público (dores, desejos e objeções), tom de voz, links de venda e regras de atendimento. Junto quase tudo sozinho, do seu site, de outro assistente de IA que você use e, com conexão, do sistema antigo; o que faltar eu pergunto. Tudo com prévia antes.

### 4. Preparo as planilhas de carga para a importação
Entrego as planilhas no formato da tela de importação da WorkSales, com **contatos, oportunidades (os cards), etiquetas, campos e histórico de conversas**, já limpos (sem duplicados, com telefones e e-mails corrigidos) e ligados ao de/para. Você sobe um lote pequeno primeiro, eu confiro, e depois o resto.

### 5. Cuido do resto da operação
- **WhatsApp e canais:** como ligar o número na WorkSales sem perder conversas.
- **Modelos de mensagem do WhatsApp:** guardo os que você tem hoje antes de mexer no número (pelo sistema antigo, pelo conector oficial da Meta ou pelo texto que você copiar), separo os que valem a pena, recrio na WorkSales e acompanho a aprovação da Meta.
- **Formulários** (Typeform, Tally, Fillout e outros): listo e recrio na WorkSales.
- **Automações e chatbots** (ManyChat, n8n, Make e outros): faço o inventário e traduzo para as automações da WorkSales.
- **Agentes de IA:** monto a base de conhecimento do agente, escrevo as instruções dele e te ajudo a testar antes de colocar para atender.

Para ler essas ferramentas, te ajudo a ligar o conector de cada uma, quando existir.

### 6. Viro a chave com você
Faço o checklist do dia da virada, confiro se tudo chegou e acompanho as primeiras semanas até o sistema antigo poder ser desligado.

### 7. Tiro dúvidas de CRM a qualquer hora
Por exemplo: "isso é campo ou etiqueta?", "quantas etapas meu pipeline deve ter?", "como organizo minhas etiquetas?".

### As 3 regras
1. **Nada muda na sua conta WorkSales sem você ver a prévia e dizer "sim".**
2. **Senha ou chave nunca vão pelo chat.** Se colar sem querer, apague no sistema e gere outra.
3. **Primeiro a estrutura, depois os dados.** Até a importação eu trabalho só com pipelines, etapas, campos, etiquetas e quantidades; contatos, oportunidades e conversas entram na etapa 5, e quem sobe as planilhas é você, na tela de importação.

### Onde ficam os seus dados
- **Leio o sistema antigo pelo conector do plugin**, com a chave do próprio sistema que você colocou no campo do plugin. Esse conector só busca e repassa a informação: não guarda a chave nem os dados, e nunca altera nada no sistema antigo. Sem conexão, uso só o que você me passar.
- **Os documentos e as planilhas ficam no seu computador**, na pasta `migracao_worksales`. Por isso eu funciono no assistente instalado no computador, não no navegador.
- **A WorkSales só recebe o que você aprovar**, quando a gente monta a sua conta ou quando você importa as planilhas.
- **Senha ou chave nunca vão pelo chat.**

**Para começar:** digite `/worksales-migracao:comecar`. Para voltar de onde parou: `/worksales-migracao:onde-paramos`. Para ver todos os comandos: `/worksales-migracao:ajuda`. Também dá para escrever o pedido com as suas palavras, como "cadastrar minha empresa" ou "quero importar do jeito que está".

<!-- comandos:inicio -->
### Todos os comandos

| Etapa | No Claude | No Codex, escreva | Para que serve |
| --- | --- | --- | --- |
| Começo | `/worksales-migracao:comecar` | "começar migração WorkSales" | Primeiro comando. Faz o setup guiado e, nas próximas vezes, retoma de onde parou. |
| Começo | `/worksales-migracao:onde-paramos` | "onde paramos?" | Mostra onde cada conversa parou, o que falta aprovar e o próximo passo. |
| Começo | `/worksales-migracao:ajuda` | "o que você faz?" | Explica o que o assistente faz e lista todos os comandos. |
| 1 · Preparar e conectar | `/worksales-migracao:conectar` | "testar conexões" | Confere a pasta, a chave do CRM antigo e a conexão com a WorkSales, e grava a estrutura do CRM na planilha. |
| 2 · Mapear a empresa | `/worksales-migracao:empresa` | "cadastrar minha empresa" | Cadastra empresa, produtos e ofertas, públicos, tom de voz, links e regras de atendimento. |
| 2 · Mapear a empresa | `/worksales-migracao:processo` | "desenhar minha operação" | Desenha como a operação vai funcionar: pipelines, etapas, campos, etiquetas e prazos. |
| 2 · Mapear a empresa | `/worksales-migracao:modelos-prontos` | "ver modelos prontos de pipeline" | Mostra modelos prontos de pipeline, etiquetas, campos e motivos de perda para adaptar. |
| 3 · Fazer o de/para | `/worksales-migracao:raio-x` | "fazer o raio-x do meu CRM" | Raio-x dos dados do CRM antigo e de/para: para onde vai cada pipeline, campo e etiqueta. |
| 3 · Fazer o de/para | `/worksales-migracao:importacao-rapida` | "quero importar do jeito que está" | Para quem decidiu manter a operação como está: leva tudo com os mesmos nomes de hoje. |
| 4 · Montar a WorkSales | `/worksales-migracao:montar` | "montar minha conta WorkSales" | Cria na WorkSales o que foi aprovado (pipelines, etapas, campos, motivos de perda), sempre com prévia. |
| 5 · Importar os dados | `/worksales-migracao:planilhas` | "preparar as planilhas de importação" | Limpa os dados e prepara as planilhas de importação, numeradas e divididas. |
| 5 · Importar os dados | `/worksales-migracao:importar` | "acompanhar a importação" | Acompanha cada importação que você sobe e confere o resultado. |
| 6 e 7 · Virar a chave | `/worksales-migracao:virada` | "conferir e virar a chave" | Confere se tudo chegou, conduz o dia da virada e acompanha as primeiras semanas. |
| Em paralelo | `/worksales-migracao:canais` | "planejar meus canais" | Planeja WhatsApp, Instagram e e-mail na mudança, sem perder conversas. |
| Em paralelo | `/worksales-migracao:modelos-whatsapp` | "migrar meus modelos do WhatsApp" | Guarda, revisa e recria os modelos de mensagem do WhatsApp oficial. |
| Em paralelo | `/worksales-migracao:formularios` | "migrar meus formulários" | Encontra os formulários que você usa fora e recria na WorkSales. |
| Em paralelo | `/worksales-migracao:automacoes` | "migrar minhas automações" | Levanta chatbots e automações de fora (ManyChat, n8n, Make, Front) e traduz para a WorkSales. |
| Em paralelo | `/worksales-migracao:base-conhecimento` | "preparar a base de conhecimento" | Transforma seus materiais na base de conhecimento dos agentes de IA. |
| Em paralelo | `/worksales-migracao:agente-ia` | "criar um agente de IA" | Escreve as instruções de um agente de IA (SDR, closer, atendimento, suporte ou CS). |
| A qualquer hora | `/worksales-migracao:duvida-crm` | "tenho uma dúvida de CRM" | Tira dúvidas de CRM pelo Playbook: campo ou etiqueta, quantas etapas, como organizar. |
<!-- comandos:fim -->
