# Origem lida pelo plugin, com a chave do cliente

O plugin traz o conector `origem` (`https://mcp-origem.worksales.app/mcp`). Ele **só lê** e é o caminho padrão para **Front, Kommo, Clint, Datacrazy, RD Station CRM e Pipedrive**. Lê o sistema cuja chave o cliente colocou no campo do plugin. Sem chave, ele só tem `origem_conexao`.

## Como o cliente coloca a chave (nunca no chat)
1. Gerar a chave no sistema dele (tabela abaixo). Peça a de um administrador: a chave enxerga só o que o dono dela vê.
2. **Claude (aba Code ou Claude Code):** digitar `/plugin configure worksales-migracao@worksales`, colar a chave em **Chave do seu CRM**, escrever o nome do sistema em **Qual é o seu CRM** (no Front pode deixar vazio) e salvar. Instalou pelo claude.ai (Plugins › Adicionar marketplace)? A chave vai na janela **Adicionar conector personalizado** do conector `origem`, campo **Chave de API**; fora do Front, acrescentar o cabeçalho extra `x-origem-crm` com o nome do sistema. Kommo também pede o subdomínio da conta: só a parte antes de `.kommo.com` (em `minhaempresa.kommo.com`, é `minhaempresa`). Depois de salvar, o campo aparece vazio (é normal). A chave só vale numa **conversa nova**, aberta depois de salvar, na mesma pasta: é o único jeito de ativar.
3. **Codex:** o cliente nunca cria nem procura o arquivo. Na hora da chave, o assistente cria `~/.codex/.env` (Mac: `/Users/<usuario>/.codex/.env`; Windows: `C:\Users\<usuario>\.codex\.env`) ou, se ele já existir, só acrescenta no fim a linha do sistema, sem apagar nem mudar nenhuma linha (ex.: `FRONT_API_TOKEN=`). Se a linha já existe, não duplique: só abra o arquivo. Depois abre o arquivo no editor de texto padrão (Mac: `open -t ~/.codex/.env`; Windows: `notepad %USERPROFILE%\.codex\.env`). O cliente cola a chave depois do `=`, salva, fecha o editor, fecha o Codex por completo e abre de novo na mesma pasta. O assistente nunca pede a chave na conversa e nunca lê nem mostra o valor do arquivo: confere só pelo teste de conexão. Se o editor não abrir, o cliente escreve "abre o arquivo da chave" e o assistente mostra o caminho e abre de novo. Nomes das linhas: `FRONT_API_TOKEN`, `KOMMO_API_TOKEN` + `KOMMO_SUBDOMINIO`, `CLINT_API_TOKEN`, `DATACRAZY_API_TOKEN`, `RDSTATION_API_TOKEN` ou `PIPEDRIVE_API_TOKEN`; a da Meta em `META_API_TOKEN`.
4. Se não der para configurar a chave depois de 2 tentativas: seguir sem conexão, com a estrutura passada pelo cliente (Caminho C; Passo 6 do setup, ramo "estrutura passada pelo cliente").

| Sistema | Onde gera a chave |
| --- | --- |
| Front | Ajustes › Integrações › Integração via API (Configurar) › Novo. Começa com `pn_`. |
| Kommo | Só administrador: Configurações › Marketplace de integrações › Criar integração › Privada › Chaves e escopos › Gerar token de longa duração, com validade de 60 a 90 dias (cobre a migração toda). O subdomínio é só a parte antes de `.kommo.com`. |
| Clint | Só no plano Elite. Administrador: Conta (canto superior direito) › API › Copiar. |
| Datacrazy | Configurações › Chaves de API › Criar nova chave, com data de expiração (aparece uma vez só). |
| RD Station CRM | Nome no canto superior direito › Perfil › Token da instância › Gerar Token › copiar. |
| Pipedrive | Preferências pessoais › API › copiar o token. Se o cliente já usa o conector oficial do Pipedrive com login, pode seguir com ele (só leitura de estrutura); o padrão é o token no plugin. |

**Chave da Meta (modelos do WhatsApp):** campo próprio, **Chave da Meta**, que vale junto com a do CRM. Quem cria é o gestor de tráfego ou de automações do cliente; passo a passo em `worksales-migracao-templates-whatsapp/references/chave-da-meta.md`. Com ela, `origem_conexao` mostra `meta_conectada: true` e aparecem `meta_contas`, `meta_modelos` e `meta_modelos_copiar`.

Nenhum desses sistemas tem chave só de leitura: use a chave de um administrador; o assistente só lê, mas a chave em si pode tudo. Peça ao cliente para apagar a chave depois da virada.

Se o cliente colar a chave no chat, siga a regra geral: não use, peça para apagar e gerar outra, e volte ao Passo 3 do setup (gerar a chave). Se a pasta ainda não existe, avise, peça para apagar e siga do Passo 1.

## Teste de conexão (Etapa 1)
Chame `origem_conexao`. `conectado` preenchido: chame `origem_resumo` (leitura pequena). Leu: 🟢. Se `aviso` disser que há mais de uma chave, peça para deixar só a do sistema que está migrando.

| Resultado do teste | Sinal | O que dizer e fazer |
| --- | --- | --- |
| `chave_invalida` | 🟡 | A chave está errada, vencida ou ficou no campo de outro sistema. Gerar outra (Passo 3 do setup). |
| `sem_permissao` | 🟡 | Plano ou função sem acesso à API (Clint fora do Elite, por exemplo). Pedir a chave a um administrador ou seguir sem conexão. |
| Kommo: conta ou endereço não encontrado | 🟡 | Subdomínio errado. Usar só a parte antes de `.kommo.com` (em `minhaempresa.kommo.com`, é `minhaempresa`), sem `https://`. |
| `conectado` vazio | 🟡 | A chave não está ativa: não foi salva, ou a conversa foi aberta antes de salvar. Só este resultado conta como "chave vazia"; o campo do plugin aparecer vazio depois de salvar é normal. Depois de 2 tentativas, seguir o setup sem conexão. |
| Sem ferramentas `origem_*` | 🔴 | Plugin desatualizado ou conector desligado. Seguir sem conexão e avisar o time WorkSales. |

## O que ler
As ferramentas têm o mesmo nome e o mesmo formato em todos os sistemas (envelope com `disponivel`, `dados`, `proxima_pagina`, `avisos`; todo item com `id_origem`; datas em Brasília; valores em reais como texto).

| O que | Ferramenta |
| --- | --- |
| Visão geral, contagens e o que o sistema tem ou não | `origem_resumo` |
| Usuários e times | `origem_usuarios`, `origem_times` |
| Pipelines com etapas, volumes e etapas paradas | `origem_pipelines` |
| Campos personalizados, com preenchimento | `origem_campos` |
| Etiquetas | `origem_tags` |
| Motivos de perda | `origem_motivos_perda` |
| Produtos e ofertas | `origem_produtos`, `origem_ofertas` |
| Canais, modelos de mensagem, tipos de tarefa, entradas | `origem_canais`, `origem_templates`, `origem_tipos_tarefa`, `origem_entradas` |
| Exemplos de registros reais (só na etapa 5, nunca antes) | `origem_amostra` |

`disponivel: false` quer dizer que o sistema não tem aquilo pela API (diga o motivo ao cliente, sem tom de erro). Lista vazia quer dizer que tem, mas a conta não usa.

## Regras
- Leia paginado. Respeite `proxima_pagina` e os avisos de limite.
- Front: contato não tem dono (o dono vem da carteira; leia as carteiras com a ferramenta de carteiras e conte os contatos pelo campo Carteiras dos campos de contato); pipelines `MANAGEMENT` são de atendimento.
- **Front: o que a WorkSales tem e a Front não traz.** Siga estas regras sem perguntar de novo ao cliente, salvo onde diz que ele escolhe:
  - **Moeda:** o valor da Front é sempre em real. `currency` = `BRL`; não pergunte a moeda.
  - **Produto:** a Front não tem cadastro de produto, e o comum é um produto por pipeline. No mapeamento dos pipelines, defina com o cliente o produto de cada pipeline de vendas e escreva na coluna `produto` da aba `pipelines` (sugira pelo nome do pipeline e pelo Catálogo; o cliente confirma). Pipeline de atendimento fica sem produto. Na importação, o produto é automático, pelo pipeline: se o pipeline tem exatamente um produto, a oportunidade importada vai com ele; com mais de um ou nenhum, vai sem produto e o cliente ajusta depois na WorkSales. Não há mapeamento de produto por oportunidade nem coluna de produto na planilha.
  - **Empresa:** a Front não tem empresa. A coluna `company` vai vazia.
  - **Ciclo de vida:** contato com oportunidade ganha vira cliente; todos os outros ficam como lead. A planilha de contatos não tem coluna de estágio: como a importação marca o cliente está **a confirmar com o time WorkSales**. Até lá, não crie coluna nova.
  - **Não receber mensagens:** contato com status `BLOCKED` na Front vai com `opt_out` = `1` na planilha de contatos.
  - **Data de fechamento:** a Front não guarda. Para oportunidade ganha ou perdida, `closed_at` é a última alteração do card, como data aproximada; diga isso ao cliente em uma linha.
  - **Ganho e perda:** na Front são situações do card, não etapas. Na WorkSales viram as etapas de tipo ganho e perdido de cada pipeline.
  - **Probabilidade, SLA e momento da jornada por etapa:** a Front não tem. Vêm do desenho no caminho completo; no caminho "manter como está", ficam vazios.
  - **Obrigatório por etapa:** a Front só diz em que etapa o campo aparece, não se é obrigatório. Defina com o cliente; sem resposta, nenhum é obrigatório.
  - **Etiquetas de card:** a Front não tem pasta de etiquetas, e a WorkSales guarda etiqueta só no contato. Para cada etiqueta de card, o cliente escolhe: vira etiqueta do contato ou campo da oportunidade.
  - **Card com vários contatos:** o primeiro contato é o principal da oportunidade. Para os outros, o cliente escolhe: entram como contatos à parte (sem oportunidade) ou ficam numa nota da oportunidade.
- **Front: valor do negócio é recente.** Ele fica no campo nativo Valor do card (`monetaryAmount`) e vai para `amount` na planilha de oportunidades. Contas antigas não têm: quando a leitura das pipelines avisar que nenhum card tem valor, diga ao cliente em uma linha que as oportunidades vão sem valor e siga, sem perguntar nem travar. Pipeline com poucos cards com valor: leve o que existe e deixe o resto vazio, nunca invente valor.
- **Front: painéis "Minhas tarefas" ficam fora.** São listas pessoais, uma por usuário, não pipelines. Não entram no de/para, nas planilhas nem no total de pipelines mostrado ao cliente; diga só quantos ficaram de fora.
- **Front: UTMs e origem do lead.** Pela exportação do conector, os contatos vêm com `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`, `utm_headline`, `utm_link` (link do anúncio) e `utm_clid` (Click ID), além da origem do cadastro. Só a exportação manual pela tela da Front não traz essas colunas: nesse caso, não peça ao cliente e anote como pendência, sem travar. O modelo de contatos da WorkSales não tem coluna de UTM: no de/para, proponha campos de contato de origem (ex.: `utm_source`, `utm_campaign`), só os que têm valor na leitura, e o cliente decide se leva.
- Kommo: as etapas 142 (ganho) e 143 (perdido) existem em todo pipeline; não as conte como etapas de trabalho.
- Grave o que leu só na aba `inventario_origem` da `controle_migracao.xlsx`, uma linha por item (cada etapa em linha própria), para o de/para e as planilhas de importação. Não crie um CSV por leitura.
- Kommo e Datacrazy também têm conector oficial próprio (Kommo: Automações e IA › Conexões de IA, que não pode ser desativado depois; Datacrazy: Configurações › Servidor MCP). Para a migração, use o conector do plugin: um caminho só e só leitura.


**Termos:** a leitura de alguns sistemas devolve as pipelines como "funis" ou "painéis". Ao gravar e ao falar com o cliente, é sempre **pipeline**, com as etapas em linhas próprias (uma por etapa).
