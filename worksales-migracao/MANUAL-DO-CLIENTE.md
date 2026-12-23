# Manual do cliente · Migração para a WorkSales com o Claude

Este manual mostra, passo a passo, como instalar o assistente de migração da WorkSales no Claude. Leva uns 15 minutos. Faça um passo de cada vez.

> Usa o ChatGPT? Veja o [Guia de instalação](https://github.com/brennopinheiro/worksales-claude-plugins/blob/main/GUIA-DE-INSTALACAO.md).

## O que o assistente faz

Ele leva a sua operação comercial para a WorkSales com você, do começo ao fim, em português simples e uma pergunta por vez:

1. **Entende a sua operação atual.** Conecta no CRM que você usa hoje, quando ele tem conexão, e lê só a estrutura: pipelines, etapas, campos, etiquetas, usuários e motivos de perda. Sem conexão, você mesmo passa essa estrutura, respondendo uma pergunta por vez. Registra tudo em documentos e planilhas numa pasta do seu computador.
2. **Desenha como fica a sua operação na WorkSales.** Você escolhe: levar do jeito que está ou melhorar com as boas práticas do Playbook de CRM. Ele entrega o de/para (para onde vai cada coisa), as pipelines e as etapas, o plano de campos, o plano de etiquetas, os motivos de perda, os times e a distribuição de leads.
3. **Faz o setup da sua operação na WorkSales:** cria pipelines, etapas, campos, etiquetas, motivos de perda e times, e cadastra o que a WorkSales precisa saber da empresa (produtos com preço, público, tom de voz e regras de atendimento). Sempre com uma prévia e o seu "sim".
4. **Prepara as planilhas de carga para a importação:** contatos, oportunidades (os cards), etiquetas, campos e histórico de conversas, já limpos. Contatos e oportunidades só entram nessa etapa, depois do desenho aprovado. Você sobe aos poucos e ele confere cada lote.
5. **Cuida do resto:** WhatsApp e canais, modelos de mensagem do WhatsApp, formulários, automações de chatbot e fluxos (ManyChat, n8n, Make) e agentes de IA, com base de conhecimento e instruções prontas para testar.
6. **Vira a chave com você** e acompanha as primeiras semanas.
7. **Tira dúvidas de CRM** a qualquer hora.

**Onde ficam os seus dados:** o sistema antigo é lido pelo conector do plugin, com a chave do próprio sistema (ou passado por você, sem conexão); o conector só repassa a informação, não guarda a chave nem os dados e nunca altera nada lá. Documentos e planilhas ficam no seu computador. A WorkSales só recebe o que você aprovar.

Na primeira conversa, ele mesmo explica tudo isso. Para ver de novo, escreva **o que você faz?**.

## Use no computador, não no navegador

A migração roda no **Claude Code**, no aplicativo Claude Desktop (aba **Code**) ou no terminal. Ele cria e organiza a pasta da migração no seu computador e prepara as planilhas de importação ali.

**Não use o Claude pelo navegador (claude.ai) para a migração.** Pelo navegador o assistente não consegue gravar arquivos no seu computador.

## Antes de começar

- [ ] O aplicativo **Claude Desktop** instalado no computador ([baixar aqui](https://claude.ai/download)).
- [ ] O seu login da WorkSales, de preferência de administrador.
- [ ] O nome do sistema que você usa hoje (Front, HubSpot, RD Station, Pipedrive, Kommo, planilha...).
- [ ] **Crie você mesmo** a pasta `migracao_worksales` dentro de **Documentos** (Mac: `Documentos/migracao_worksales`; Windows: `C:\Users\<seu usuário>\Documents\migracao_worksales`, ou `OneDrive\Documentos\migracao_worksales` se o seu Documentos estiver no OneDrive). Tudo minúsculo, sem acento, com `_`. Ela fica sempre em Documentos.

## Passo 1 · Abrir a pasta no Claude

1. Abra o **Claude Desktop**.
2. Clique na aba **Code**.
3. Escolha a pasta `migracao_worksales`, em Documentos.

> Use sempre essa mesma pasta: toda conversa da migração é aberta nela. É nela que o Claude guarda onde vocês pararam. No primeiro uso ele confere a pasta e cria dentro dela:
> - `controle_migracao.xlsx`: a planilha do projeto, que você compartilha com o time WorkSales no Google Drive;
> - `1_sistema_antigo`: onde você salva o que baixar do sistema antigo;
> - `2_importacao_worksales`: as planilhas prontas para subir na WorkSales, em **Contatos › Importações**, na ordem dos números;
> - `3_documentos` e `4_registros`: textos do projeto e anotações do assistente.
>
> Prefere o **Cowork**? Funciona também: crie um projeto com **Usar pasta existente** e escolha a mesma pasta.

## Passo 2 · Instalar o assistente

1. No app Claude (ou em claude.ai), abra **Plugins** no menu da esquerda.
2. Clique em **Adicionar** e escolha **Adicionar marketplace**. Não escolha "Conector personalizado": esse é para outra coisa.
3. Digite `brennopinheiro/worksales-claude-plugins` e confirme.
4. Procure **worksales-migracao** na lista e clique em **Instalar**.

Pronto quando o plugin aparecer como instalado.

> Usa o Claude Code no terminal? Mande, uma de cada vez: `/plugin marketplace add brennopinheiro/worksales-claude-plugins` e depois `/plugin install worksales-migracao@worksales`.

## Passo 3 · Conectar a WorkSales

Se você já conectou a WorkSales em claude.ai (**Configurações › Conectores**), pule este passo. Senão (qual dos dois é o caminho oficial: a confirmar com o time WorkSales):

1. Escreva `/mcp` e aperte Enter.
2. Escolha **worksales** na lista.
3. Clique para entrar. O navegador abre: faça login na WorkSales e autorize.
4. Pronto quando aparecer **Conectado**. Você não copia nenhuma chave.

> No Cowork: abra o plugin, seção **Conectores**, e clique em **Conectar** no **worksales**.

## Passo 4 · Conectar o seu sistema antigo

Veja na tabela da seção **"Como conectar o seu sistema antigo"**, mais abaixo, qual é o caminho do seu sistema.

**Vem do Front, Kommo, Clint, Datacrazy, RD Station CRM ou Pipedrive?** O conector já vem no assistente. Só falta a sua chave:

1. Gere a chave no seu sistema, com um usuário administrador (o caminho de cada um está na tabela mais abaixo).
2. Ao instalar pelo menu **Plugins**, o Claude abre a janela **Adicionar conector personalizado** para o conector `origem`. Em **Chave de API**, cole a chave e clique em **Adicionar**. Se o seu sistema não for o Front, clique em **Adicionar cabeçalho extra**, escreva `x-origem-crm` no nome e o nome do sistema no valor (ex.: `Kommo`). No Kommo, mais um cabeçalho extra: `x-kommo-subdominio`, com só a parte antes de `.kommo.com` (em `minhaempresa.kommo.com`, é `minhaempresa`).
3. Instalou pelo terminal? Escreva `/plugin configure worksales-migracao@worksales`, cole a chave em **Chave do seu CRM**, escreva o nome do sistema em **Qual é o seu CRM** (no Front pode deixar vazio) e salve. Depois de salvar, o campo aparece vazio: é normal, a chave ficou guardada.
4. Abra uma **conversa nova** na pasta `migracao_worksales`. A chave só vale em conversa aberta depois de salvar.

> **Nunca cole a chave na conversa.** Só na janela ou no campo dos passos 2 e 3.

**Seu sistema não tem conexão** (Ploomes, Agendor, planilha...)? Pule este passo: na primeira conversa você passa a estrutura do sistema (pipelines, etapas, campos, etiquetas, quem usa e motivos de perda), uma pergunta por vez.

## Passo 5 · Começar e testar

Na pasta `migracao_worksales`, mande `/worksales-migracao:comecar`. O Claude confere a pasta, o seu sistema e a WorkSales, um passo por vez, e responde com um sinal para cada item:

- 🟢 **Verde:** tudo certo.
- 🟡 **Amarelo:** falta um detalhe. Ele diz qual.
- 🔴 **Vermelho:** não conectou. Ele mostra o caminho mais simples.

O teste só lê. Nada muda na WorkSales nem no seu sistema antigo.

## Passo 6 · Uma conversa por tema

Cada tema da migração tem a sua conversa, sempre aberta na mesma pasta `migracao_worksales` (aba **Code** › **Nova sessão** › pasta `migracao_worksales`). O Claude não abre conversas: no fim de cada parte ele diz qual abrir e o que mandar nela. Para saber onde cada uma parou, mande `/worksales-migracao:onde-paramos` em qualquer conversa.

| Conversa | O que mandar | Quando |
| --- | --- | --- |
| 1. Setup | `/worksales-migracao:comecar` | primeira |
| 2. Empresa, operação e times | `/worksales-migracao:empresa`, depois `/worksales-migracao:processo` | depois do setup |
| 3. Raio-x e de/para | `/worksales-migracao:raio-x` | com a estrutura nova aprovada |
| 4. Montar e importar | `/worksales-migracao:montar`, depois `/worksales-migracao:planilhas`, depois `/worksales-migracao:importar` | com o de/para assinado |
| 5. Virada | `/worksales-migracao:virada` | com a importação conferida |
| A. Canais e WhatsApp | `/worksales-migracao:canais` | em paralelo, desde o setup |
| B. Modelos de mensagem do WhatsApp | `/worksales-migracao:modelos-whatsapp` | em paralelo, desde o setup |
| C. Formulários | `/worksales-migracao:formularios` | em paralelo; rascunho depois da estrutura criada |
| D. Automações e chatbots | `/worksales-migracao:automacoes` | em paralelo; rascunho depois da estrutura criada |
| E. Agentes de IA | `/worksales-migracao:base-conhecimento`, depois `/worksales-migracao:agente-ia` | em paralelo, depois da conversa 2 |

**Caminho "manter como está"** (levar do jeito que está): 1. Setup › 2. `/worksales-migracao:empresa` › 3. `/worksales-migracao:importacao-rapida`, depois `/worksales-migracao:importar` › 4. `/worksales-migracao:virada`. As frentes A a E são as mesmas.

Dúvida de CRM a qualquer hora: `/worksales-migracao:duvida-crm` (ex.: "por que isso é campo e não etiqueta?").

## Como conectar o seu sistema antigo

Primeiro, ache o seu sistema na tabela. Depois siga a coluna **O que fazer**.

| Seu sistema | Tem conector? | O que fazer |
| --- | --- | --- |
| **Front** | Sim, já vem no assistente | Gere a chave em **Ajustes > Integrações > Integração via API (Configurar) > Novo** e siga o Passo 4. |
| **HubSpot** | Sim, oficial | Abra [o conector do HubSpot](https://claude.ai/directory/875dee50-9b3f-452b-af8c-fbc839966273), clique em **Conectar** e entre com a sua conta HubSpot. [Ajuda do HubSpot](https://www.hubspot.com/claude/connector) |
| **Pipedrive** | Sim, já vem no assistente | Copie o token em **Preferências pessoais > API** e siga o Passo 4. Se você já usa o conector oficial do Pipedrive no Claude, pode seguir com ele; o assistente só lê a estrutura. |
| **ActiveCampaign** | Sim, oficial | Abra [o conector do ActiveCampaign](https://claude.ai/directory/adf5273a-9e9f-414c-a213-2b64a4aa36ae), clique em **Conectar** e digite o nome da sua conta (o que vem antes de `.activehosted.com`). Precisa ser administrador. [Ajuda](https://developers.activecampaign.com/page/connect-claude) |
| **Salesforce** | Sim, oficial | Abra [o conector do Salesforce](https://claude.ai/directory/3506a031-fdd4-4a4e-9b6a-0af77a15efb2) e clique em **Conectar**. |
| **Zoho CRM** | Sim, oficial | Abra [o conector do Zoho CRM](https://claude.ai/directory/6931befd-bf61-4bf3-92e1-f96c8d2904ac) e clique em **Conectar**. |
| **RD Station CRM** | Sim, já vem no assistente | Gere a chave em **seu nome (canto superior direito) > Perfil > Token da instância** e siga o Passo 4. |
| **Kommo** | Sim, já vem no assistente | Um administrador gera a chave em **Configurações > Marketplace de integrações > Criar integração > Privada > Chaves e escopos > Gerar token de longa duração**, com validade de 60 a 90 dias. O subdomínio é só a parte antes de `.kommo.com`. Siga o Passo 4. |
| **Clint** | Sim, já vem no assistente (plano Elite) | Um administrador copia a chave em **Conta (canto superior direito) > API**. Siga o Passo 4. |
| **Datacrazy** | Sim, já vem no assistente | Crie a chave em **Configurações > Chaves de API > Criar nova chave**. Siga o Passo 4. |
| **Ploomes, Agendor, PipeRun, Moskit, Nectar** ou outro | Não tem conector | Você passa a estrutura na primeira conversa (abaixo). |

> Conectou um conector oficial no site do Claude? Ele aparece sozinho no aplicativo, na mesma conta. Nos sistemas com chave, gere a chave com um usuário **administrador** (esses sistemas não têm chave só de leitura): o assistente só lê. **Apague a chave depois da virada.**

**Sem conexão:** na primeira conversa você passa a estrutura do sistema (pipelines, etapas de cada pipeline, campos, etiquetas, quem do time usa e motivos de perda), copiando da tela de configurações ou descrevendo. Não exporte contatos nem oportunidades (negócios) agora: o assistente pede isso só na etapa 5, depois do desenho aprovado. Se você já tem um export pronto, salve em `1_sistema_antigo`, sem editar; ele usa só a estrutura.

## As 3 regras de ouro de segurança

1. **Nunca cole senha ou chave na conversa.** Se colar sem querer, apague essa chave no sistema antigo e gere outra.
2. **No sistema antigo, o assistente só lê.** A chave é de administrador porque esses sistemas não têm chave só de leitura; apague a chave depois da virada.
3. **Depois da virada, desconecte o que foi temporário.**

## Na call com o especialista WorkSales

Antes da call, faça os Passos 1 a 5. Na call, o especialista acompanha você na mesma pasta. As aprovações são suas, escritas no chat.

## Problemas comuns

| O que aconteceu                                        | O que fazer                                                                     |
| ------------------------------------------------------ | ------------------------------------------------------------------------------- |
| Não acho a aba Code                                    | Atualize o Claude Desktop. Se ainda não aparecer, use o Cowork.                 |
| O comando `/plugin` não funciona                       | Confira se está na aba **Code** ou no **Cowork**, não numa conversa comum.      |
| Conta da empresa (Team ou Enterprise) bloqueia plugins | Peça ao administrador do Claude para liberar.                                   |
| O teste deu vermelho na WorkSales                      | Confira a WorkSales em claude.ai › Configurações › Conectores, ou escreva `/mcp`, escolha **worksales** e entre de novo, na conta certa (a confirmar com o time WorkSales). |
| O teste deu amarelo no Front                           | A chave está errada ou vencida. Gere outra no Front, repita o Passo 4 e abra uma conversa nova. |
| O campo da chave aparece vazio depois de salvar        | É normal. Abra uma conversa nova e mande `/worksales-migracao:comecar`: o teste diz se a chave está ativa. |
| Kommo deu erro de conta ou endereço                    | Use só a parte antes de `.kommo.com` no subdomínio.                             |
| O Claude não lembra onde paramos                       | Abra uma conversa na pasta `migracao_worksales`, em Documentos, e mande `/worksales-migracao:onde-paramos`. |
| Colei uma chave no chat                                | Apague a chave no sistema antigo, gere outra e coloque no campo do plugin (Passo 4). |

Dúvidas: fale com o seu especialista WorkSales.
