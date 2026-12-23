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
- Front: contato não tem dono (o dono vem da carteira; leia as carteiras com a ferramenta de carteiras e conte os contatos pelo campo Carteiras dos campos de contato); não há produto nem empresa; pipelines `MANAGEMENT` são de atendimento.
- **Front: painéis "Minhas tarefas" ficam fora.** São listas pessoais, uma por usuário, não pipelines. Não entram no de/para, nas planilhas nem no total de pipelines mostrado ao cliente; diga só quantos ficaram de fora.
- **Front: a exportação de contatos não traz UTMs, link do anúncio nem Click ID.** Não peça essas colunas ao cliente. Se ele quiser esse histórico, diga que só viria numa extração à parte, cruzada pelo código ou telefone, e anote como pendência; não trave a migração por isso.
- Kommo: as etapas 142 (ganho) e 143 (perdido) existem em todo pipeline; não as conte como etapas de trabalho.
- Grave o que leu só na aba `inventario_origem` da `controle_migracao.xlsx`, uma linha por item (cada etapa em linha própria), para o de/para e as planilhas de importação. Não crie um CSV por leitura.
- Kommo e Datacrazy também têm conector oficial próprio (Kommo: Automações e IA › Conexões de IA, que não pode ser desativado depois; Datacrazy: Configurações › Servidor MCP). Para a migração, use o conector do plugin: um caminho só e só leitura.


**Termos:** a leitura de alguns sistemas devolve as pipelines como "funis" ou "painéis". Ao gravar e ao falar com o cliente, é sempre **pipeline**, com as etapas em linhas próprias (uma por etapa).
