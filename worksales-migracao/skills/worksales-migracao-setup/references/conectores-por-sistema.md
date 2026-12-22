# Acesso ao sistema de origem, por sistema

Regra: conector oficial com login substitui a chave de API. Na migração, a origem é sempre tratada como somente leitura, mesmo que o conector permita escrever. Pesquisa de conectores feita em dezembro de 2026; antes de afirmar que um conector existe no host do cliente, confirme que as ferramentas dele aparecem na sessão.

| Sistema | Caminho A · Conector com login | Caminho B · Chave no plugin (só leitura) | Caminho C · Planilha |
| --- | --- | --- | --- |
| Front CRM, Kommo, Clint, Datacrazy | Já vem no plugin: o cliente põe a chave no campo do plugin. Ver `origem-por-chave.md` | Mesma chave, no campo do plugin | Export de contatos e negócios |
| HubSpot | Oficial no diretório do Claude (https://claude.ai/directory/875dee50-9b3f-452b-af8c-fbc839966273) e do ChatGPT (https://chatgpt.com/plugins/hubspot), OAuth. MCP `https://mcp.hubspot.com` | Private App com escopos só de leitura | Export CSV de contatos, empresas e negócios |
| Pipedrive | Oficial no diretório do Claude (https://claude.ai/directory/pipedrive-mcp) e do ChatGPT, OAuth. MCP `https://mcp.pipedrive.ai/mcp`. Ajuda: https://support.pipedrive.com/article/mcp-claude. Alternativa: o conector do plugin, com o token (ver `origem-por-chave.md`) | Token de API de um usuário | Export de negócios e pessoas |
| ActiveCampaign | Oficial no diretório do Claude (https://claude.ai/directory/adf5273a-9e9f-414c-a213-2b64a4aa36ae) e do ChatGPT; login da conta, só admin. Ajuda: https://developers.activecampaign.com/page/connect-claude | URL da conta + API Key de um usuário só para a migração | Export de contatos |
| Salesforce | Oficial no diretório do Claude (https://claude.ai/directory/3506a031-fdd4-4a4e-9b6a-0af77a15efb2) e no ChatGPT | Não vem no plugin: use a planilha | Relatórios exportados |
| Zoho CRM | Oficial no diretório do Claude (https://claude.ai/directory/6931befd-bf61-4bf3-92e1-f96c8d2904ac); no ChatGPT, só como app personalizado | Não vem no plugin: use a planilha | Export por módulo |
| RD Station (CRM, Marketing, Conversas) | CRM: já vem no plugin, com o Token da instância (ver `origem-por-chave.md`). Também há MCP oficial sem botão no diretório: conector personalizado pelo passo a passo da RD (Claude: https://www.rdstation.com/inteligencia-artificial/claude/ · ChatGPT: https://www.rdstation.com/inteligencia-artificial/chatgpt/). Marketing só nos planos Pro e Advanced | Se o MCP não expuser o dado necessário | Export CSV |
| Bitrix24 | MCP oficial `https://mcp.bitrix24.com/mcp/` só como app personalizado, planos "Vibe+" | Não vem no plugin: use a planilha | Export de negócios e contatos |
| Ploomes, Agendor, PipeRun, Moskit, Nectar | Sem conector oficial (só terceiros, não recomendados: dão acesso total com chave) | Não vem no plugin: use a planilha | Export de contatos, negócios, etapas, campos e tags |
| Typeform | MCP oficial | Recurso não coberto pelo MCP | Export das respostas em CSV |
| Tally | MCP oficial (beta), `https://api.tally.so/mcp`, OAuth | API key quando o host não suportar OAuth | Export das respostas |
| Meta / WhatsApp | WhatsApp Business Tools MCP, `https://mcp.facebook.com/whatsapp_business_tools`, OAuth | Token de System User com permissão mínima | Export do catálogo de templates |
| Outro CRM ou planilha | Verificar se há conector no diretório do Claude | Não vem no plugin: use a planilha | Export de contatos, negócios, etapas, campos e tags |

Para o cliente, mostre só o link do conector do sistema dele (ou da planilha), nunca a tabela inteira. Conector adicionado em claude.ai aparece também no Claude Desktop e no Claude Code da mesma conta.

## Exports mínimos pedidos no Caminho C
**Agora: só a estrutura** (etapas 1 a 4): lista de pipelines e etapas, lista de campos personalizados (dizendo se é do contato ou do negócio), lista de tags com quantos usam, lista de usuários e de motivos de perda. Pode ser copiada da tela de configurações ou descrita pelo cliente.

**Só na etapa 5, depois do de/para assinado:** contatos (com telefone, e-mail, dono e data de criação), negócios/cards (com pipeline, etapa, valor, dono e status), conversas (se for levar o histórico) e a lista de quem pediu para não receber mensagens. Guardar sem editar em `1_sistema_antigo/`, com a data no nome do arquivo.
