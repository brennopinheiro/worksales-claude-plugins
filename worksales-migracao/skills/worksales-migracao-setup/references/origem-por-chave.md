# Origem lida pelo plugin, com a chave do cliente

O plugin traz o conector `origem` (`https://mcp-origem.worksales.app/mcp`). Ele **só lê** e serve para **Front (wts.chat, Helena, FlwChat), Kommo, Clint, Datacrazy, RD Station CRM e Pipedrive**. Lê o sistema cuja chave o cliente colocou no campo do plugin. Sem chave, ele só tem `origem_conexao`.

## Como o cliente coloca a chave (nunca no chat)
1. Gerar a chave no sistema dele (tabela abaixo). Peça a de um administrador: a chave enxerga só o que o dono dela vê.
2. **Claude (aba Code ou Claude Code):** digitar `/plugin configure worksales-migracao@worksales`, colar a chave no campo do sistema dele e salvar. Kommo também pede o endereço da conta (só o começo, ex.: `minhaempresa`). Depois, digitar `/mcp` e reconectar `origem`.
3. **Codex:** o cliente guarda a chave na variável de ambiente do sistema (`FRONT_API_TOKEN`, `KOMMO_API_TOKEN` + `KOMMO_SUBDOMINIO`, `CLINT_API_TOKEN`, `DATACRAZY_API_TOKEN`, `RDSTATION_API_TOKEN` ou `PIPEDRIVE_API_TOKEN`; a da Meta em `META_API_TOKEN`) antes de abrir o Codex.
4. ChatGPT no navegador e Cowork sem o campo: usar a exportação em planilha (Caminho C).

| Sistema | Onde gera a chave |
| --- | --- |
| Front | Ajustes › Integrações › Integração via API (Configurar) › Novo. Começa com `pn_`. |
| Kommo | Só administrador: Configurações › Marketplace de integrações › Criar integração › Privada › Chaves e escopos › Gerar token de longa duração (validade de 7 a 30 dias basta). |
| Clint | Só no plano Elite. Administrador: Conta (canto superior direito) › API › Copiar. |
| Datacrazy | Configurações › Chaves de API › Criar nova chave, com data de expiração (aparece uma vez só). |
| RD Station CRM | Nome no canto superior direito › Perfil › Token da instância › Gerar Token › copiar. |
| Pipedrive | Preferências pessoais › API › copiar o token. Prefira o conector oficial do Pipedrive (botão Conectar). |

**Chave da Meta (modelos do WhatsApp):** campo próprio, **Chave da Meta**, que vale junto com a do CRM. Quem cria é o gestor de tráfego ou de automações do cliente; passo a passo em `worksales-migracao-templates-whatsapp/references/chave-da-meta.md`. Com ela, `origem_conexao` mostra `meta_conectada: true` e aparecem `meta_contas`, `meta_modelos` e `meta_modelos_copiar`.

Nenhum desses sistemas tem chave só de leitura: o conector só faz leitura, mas a chave em si pode tudo. Peça ao cliente para apagar a chave depois da virada.

Se o cliente colar a chave no chat, siga a regra geral: não use, peça para apagar e gerar outra.

## Teste de conexão (Etapa 1)
Chame `origem_conexao`. `conectado` preenchido: chame `origem_resumo` (leitura pequena). Leu: 🟢. Erro `chave_invalida`: 🟡, a chave está errada, vencida ou ficou no campo de outro sistema. `sem_permissao`: 🟡, plano ou função sem acesso à API (Clint fora do Elite, por exemplo). `conectado` vazio: o cliente ainda não pôs a chave; sem ferramentas `origem_*`: 🔴, plugin desatualizado ou conector desligado. Se `aviso` disser que há mais de uma chave, peça para deixar só a do sistema que está migrando.

## O que ler
As ferramentas têm o mesmo nome e o mesmo formato em todos os sistemas (envelope com `disponivel`, `dados`, `proxima_pagina`, `avisos`; todo item com `id_origem`; datas em Brasília; valores em reais como texto).

| O que | Ferramenta |
| --- | --- |
| Visão geral, contagens e o que o sistema tem ou não | `origem_resumo` |
| Usuários e times | `origem_usuarios`, `origem_times` |
| Funis com etapas, volumes e etapas paradas | `origem_pipelines` |
| Campos personalizados, com preenchimento | `origem_campos` |
| Etiquetas | `origem_tags` |
| Motivos de perda | `origem_motivos_perda` |
| Produtos e ofertas | `origem_produtos`, `origem_ofertas` |
| Canais, modelos de mensagem, tipos de tarefa, entradas | `origem_canais`, `origem_templates`, `origem_tipos_tarefa`, `origem_entradas` |
| Exemplos de registros reais | `origem_amostra` |

`disponivel: false` quer dizer que o sistema não tem aquilo pela API (diga o motivo ao cliente, sem tom de erro). Lista vazia quer dizer que tem, mas a conta não usa.

## Regras
- Leia paginado. Respeite `proxima_pagina` e os avisos de limite.
- Front: contato não tem dono (o dono vem da carteira); não há produto nem empresa; funis `MANAGEMENT` são de atendimento.
- **Front: painéis "Minhas tarefas" ficam fora.** São listas pessoais, uma por usuário, não funis. Não entram no de/para, nas planilhas nem no total de funis mostrado ao cliente; diga só quantos ficaram de fora.
- Kommo: as etapas 142 (ganho) e 143 (perdido) existem em todo funil; não as conte como etapas de trabalho.
- Salve o que leu em `clientes/<slug>/02-origem/` como CSV datado, igual a um export, para o de/para e as planilhas de importação.
- Kommo e Datacrazy também têm conector oficial próprio (Kommo: Automações e IA › Conexões de IA, que não pode ser desativado depois; Datacrazy: Configurações › Servidor MCP). Para a migração, prefira o conector do plugin: um caminho só e só leitura.
