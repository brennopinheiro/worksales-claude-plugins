# Guia de instalação · WorkSales Migração no Claude Code e no Codex

O assistente de migração da WorkSales existe para o Claude Code e para o Codex (ChatGPT), sempre no computador. Os dois têm o mesmo método, o mesmo Playbook de CRM e a mesma conexão com a WorkSales. Use o que você já tem.

## Qual usar?

|                         | Claude                                                                                                                   | ChatGPT                                                                                                                |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------- |
| Onde usar               | **Claude Code**: Claude Desktop, aba Code, ou terminal | **Codex**: app do Codex ou terminal |
| Não use                 | claude.ai no navegador | chatgpt.com no navegador |
| Endereço do plugin      | `brennopinheiro/worksales-claude-plugins`                                                                                       | `brennopinheiro/worksales-chatgpt-plugins`                                                                             |
| Conexão com a WorkSales | Botão Conectar, com o seu login                                                                                          | Botão Conectar, com o seu login                                                                                        |
| Lê Front, Kommo, Clint, Datacrazy, RD e Pipedrive direto | Sim, com a chave no plugin | Sim, com a chave numa variável de ambiente |
| Manual passo a passo    | [Manual · Claude](https://github.com/brennopinheiro/worksales-claude-plugins/blob/main/worksales-migracao/MANUAL-DO-CLIENTE.md) | [Manual · Codex](https://github.com/brennopinheiro/worksales-chatgpt-plugins/blob/main/MANUAL-DO-CLIENTE.md) |

**Por que no computador e não no navegador?** O assistente cria e organiza a pasta `migracao_worksales`, em Documentos: guarda ali onde vocês pararam, a planilha de controle (que você compartilha com o time WorkSales no Google Drive), os arquivos que você baixar do sistema antigo e as planilhas prontas para subir na WorkSales. Pelo navegador ele não consegue gravar arquivos no seu computador.

**Não tem nenhum dos dois?** Fale com o seu especialista WorkSales antes de assinar um plano.

## Instalar no Claude (resumo)

1. Crie a pasta `migracao_worksales` dentro de Documentos.
2. Abra o **Claude Desktop** ([baixar](https://claude.ai/download)), aba **Code**, e escolha essa pasta.
3. No menu **Plugins**, clique em **Adicionar › Adicionar marketplace**, digite `brennopinheiro/worksales-claude-plugins` e instale o **worksales-migracao**. Na janela do conector `origem`, cole a chave do seu CRM em **Chave de API** (fora do Front, cabeçalho extra `x-origem-crm` com o nome do sistema).
4. No terminal (Claude Code): `/plugin marketplace add brennopinheiro/worksales-claude-plugins` e depois `/plugin install worksales-migracao@worksales`.
5. Escreva `/mcp`, escolha **worksales** e entre com o seu login da WorkSales.
6. Escreva **testar conexões**.

## Instalar no Codex (resumo)

1. Abra o Codex na pasta `migracao_worksales`, em Documentos.
2. Rode `codex plugin marketplace add brennopinheiro/worksales-chatgpt-plugins` e instale o **worksales-migracao** em Plugins.
3. Clique em **Conectar** e entre com o seu login da WorkSales.
4. Escreva **testar conexões**.

> Conta de empresa (Team, Business ou Enterprise): o administrador precisa liberar o plugin.

## Usar os dois

Dá para ter os dois: a conta WorkSales e a pasta `migracao_worksales` são as mesmas. Use um de cada vez. Para trocar no meio, abra o outro na mesma pasta e escreva **onde paramos?**.

## As 3 regras de ouro de segurança

1. **Nunca cole senha ou chave na conversa.** Se colar sem querer, apague essa chave no sistema antigo e gere outra.
2. **No sistema antigo, só permissão de leitura.**
3. **Nada muda na WorkSales sem uma prévia e o seu "sim".**

Dúvidas: fale com o seu especialista WorkSales.
