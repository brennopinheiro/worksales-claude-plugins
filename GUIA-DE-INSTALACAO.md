# Guia de instalação · WorkSales Migração no Claude e no ChatGPT

O assistente de migração da WorkSales existe para o Claude e para o ChatGPT. Os dois têm o mesmo método, o mesmo Playbook de CRM e a mesma conexão com a WorkSales. Use o que você já tem.

## Qual usar?

|                         | Claude                                                                                                                   | ChatGPT                                                                                                                |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------- |
| Jeito recomendado       | **Claude Desktop, aba Code**, numa pasta do computador                                                                   | **Codex**, numa pasta do computador                                                                                    |
| Outro jeito             | Cowork, com a mesma pasta                                                                                                | ChatGPT no navegador, dentro de um projeto                                                                             |
| Endereço do plugin      | `brennopinheiro/worksales-claude-plugins`                                                                                       | `brennopinheiro/worksales-chatgpt-plugins`                                                                             |
| Conexão com a WorkSales | Botão Conectar, com o seu login                                                                                          | Botão Conectar, com o seu login                                                                                        |
| Lê Front, Kommo, Clint, Datacrazy e RD direto | Sim, com a chave no plugin | Só no Codex |
| Manual passo a passo    | [Manual · Claude](https://github.com/brennopinheiro/worksales-claude-plugins/blob/main/worksales-migracao/MANUAL-DO-CLIENTE.md) | [Manual · ChatGPT e Codex](https://github.com/brennopinheiro/worksales-chatgpt-plugins/blob/main/MANUAL-DO-CLIENTE.md) |

**Por que numa pasta?** O assistente guarda ali onde vocês pararam, o de/para e as planilhas prontas para subir. Nada se perde entre uma conversa e outra.

**Não tem nenhum dos dois?** Fale com o seu especialista WorkSales antes de assinar um plano.

## Instalar no Claude (resumo)

1. Crie uma pasta `Migração WorkSales` no computador.
2. Abra o **Claude Desktop** ([baixar](https://claude.ai/download)), aba **Code**, e escolha essa pasta.
3. Escreva `/plugin marketplace add brennopinheiro/worksales-claude-plugins` e aperte Enter.
4. Escreva `/plugin install worksales-migracao@worksales` e aperte Enter.
5. Escreva `/mcp`, escolha **worksales** e entre com o seu login da WorkSales.
6. Escreva **testar conexões**.

## Instalar no ChatGPT ou no Codex (resumo)

1. **Codex:** abra na pasta da migração e rode `codex plugin marketplace add brennopinheiro/worksales-chatgpt-plugins`. Depois instale o **worksales-migracao** em Plugins.
2. **ChatGPT:** abra **Plugins**, procure **WorkSales Migração** e instale. Crie um **projeto** só para a migração.
3. Clique em **Conectar** e entre com o seu login da WorkSales.
4. Escreva **testar conexões**.

> Conta de empresa (Team, Business ou Enterprise): o administrador precisa liberar o plugin.

## Usar os dois

Dá para ter os dois. A conta WorkSales é a mesma. Conduza a migração em um só (cada um guarda o andamento num lugar) e use o outro para tirar dúvidas. Para trocar no meio, leve o `00-estado.yaml` mais recente e escreva **onde paramos?**.

## As 3 regras de ouro de segurança

1. **Nunca cole senha ou chave na conversa.** Se colar sem querer, apague essa chave no sistema antigo e gere outra.
2. **No sistema antigo, só permissão de leitura.**
3. **Nada muda na WorkSales sem uma prévia e o seu "sim".**

Dúvidas: fale com o seu especialista WorkSales.
