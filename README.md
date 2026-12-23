# Plugins WorkSales para o Claude

Marketplace com o plugin **worksales-migracao**: guia o cliente, passo a passo e em português simples, na migração do CRM antigo para a WorkSales. Traz 17 skills (jornada de migração, cadastro do contexto da empresa, caminho "manter como está" "importar como está" e o Playbook de CRM WorkSales v6, de Brenno Pinheiro) e dois conectores:

| Conector                     | Endereço                              | Como entra                                                                    |
| ---------------------------- | ------------------------------------- | ----------------------------------------------------------------------------- |
| WorkSales                    | `https://hub.worksales.app/mcp`       | Login da WorkSales (OAuth), botão Conectar                                    |
| Origem (Front, Kommo, Clint, Datacrazy, RD Station CRM, Pipedrive) | `https://mcp-origem.worksales.app/mcp` | Chave do sistema antigo no campo do plugin. Opcional, só leitura |

## Instalar

Passo a passo para leigos: [Manual do cliente](worksales-migracao/MANUAL-DO-CLIENTE.md). Claude Code e Codex lado a lado: [Guia de instalação](GUIA-DE-INSTALACAO.md).

**Claude Code** (Claude Desktop, aba Code, ou terminal), aberto na pasta `migracao_worksales`, em Documentos:

```
/plugin marketplace add brennopinheiro/worksales-claude-plugins
/plugin install worksales-migracao@worksales
```

No app Claude ou em claude.ai: **Plugins › Adicionar › Adicionar marketplace** com `brennopinheiro/worksales-claude-plugins`. Depois: `/mcp` para entrar na WorkSales e, se vier de Front, Kommo, Clint, Datacrazy, RD Station CRM ou Pipedrive, `/plugin configure worksales-migracao@worksales` para colar a chave em **Chave do seu CRM**.

**Cowork** (no Claude Desktop, com a pasta `migracao_worksales` liberada): Plugins > Adicionar > Adicionar marketplace > `brennopinheiro/worksales-claude-plugins`, instale o **worksales-migracao** e conecte a WorkSales na seção Conectores do plugin.

**Não use o claude.ai no navegador para a migração:** ele não grava arquivos no computador.

**Pelo arquivo:** baixe `worksales-migracao.zip` em [Releases](https://github.com/brennopinheiro/worksales-claude-plugins/releases) e envie em Plugins > Adicionar > Upload plugin.

## Licença

Todos os direitos reservados. Veja `LICENSE`.
