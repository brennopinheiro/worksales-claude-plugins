# Acesso ao sistema de origem, por sistema

Regra: Front, Kommo, Clint, Datacrazy, RD Station CRM e Pipedrive vão pela chave no plugin (Caminho B, padrão). Conector oficial com login (Caminho A) vale para os sistemas que o plugin não lê e, no Pipedrive, só se o cliente já usa. Na migração, a origem é sempre tratada como somente leitura, mesmo que o conector permita escrever. Pesquisa de conectores feita em dezembro de 2026; antes de afirmar que um conector existe no host do cliente, confirme que as ferramentas dele aparecem na sessão.

| Sistema | Caminho A · Conector com login | Caminho B · Chave no plugin (só leitura) | Caminho C · Sem conexão: etapas 1–4: estrutura; etapa 5: contatos e oportunidades |
| --- | --- | --- | --- |
| Front CRM, Kommo, Clint, Datacrazy, RD Station CRM | Não use na migração (Kommo, Datacrazy e RD têm conector próprio; ver `origem-por-chave.md`) | **Padrão.** Já vem no plugin: o cliente põe a chave no campo do plugin. Ver `origem-por-chave.md` | Estrutura passada pelo cliente |
| HubSpot | Oficial no diretório do Claude (https://claude.ai/directory/875dee50-9b3f-452b-af8c-fbc839966273) e do ChatGPT (https://chatgpt.com/plugins/hubspot), OAuth. MCP `https://mcp.hubspot.com` | Não vem no plugin | Estrutura passada pelo cliente |
| Pipedrive | Só se o cliente já usa o oficial (diretório do Claude: https://claude.ai/directory/pipedrive-mcp; ChatGPT; OAuth; MCP `https://mcp.pipedrive.ai/mcp`). Mesmo com ele, só leitura de estrutura | **Padrão.** Token de API de um administrador, no campo do plugin (ver `origem-por-chave.md`) | Estrutura passada pelo cliente |
| ActiveCampaign | Oficial no diretório do Claude (https://claude.ai/directory/adf5273a-9e9f-414c-a213-2b64a4aa36ae) e do ChatGPT; login da conta, só admin. Ajuda: https://developers.activecampaign.com/page/connect-claude | Não vem no plugin | Estrutura passada pelo cliente |
| Salesforce | Oficial no diretório do Claude (https://claude.ai/directory/3506a031-fdd4-4a4e-9b6a-0af77a15efb2) e no ChatGPT | Não vem no plugin | Estrutura passada pelo cliente |
| Zoho CRM | Oficial no diretório do Claude (https://claude.ai/directory/6931befd-bf61-4bf3-92e1-f96c8d2904ac); no ChatGPT, só como app personalizado | Não vem no plugin | Estrutura passada pelo cliente |
| RD Station Marketing e Conversas | MCP oficial sem botão no diretório: conector personalizado pelo passo a passo da RD (Claude: https://www.rdstation.com/inteligencia-artificial/claude/ · ChatGPT: https://www.rdstation.com/inteligencia-artificial/chatgpt/). Marketing só nos planos Pro e Advanced. O RD Station CRM vai pela chave (linha de cima) | Não vem no plugin | Estrutura passada pelo cliente |
| Bitrix24 | MCP oficial `https://mcp.bitrix24.com/mcp/` só como app personalizado, planos "Vibe+" | Não vem no plugin | Estrutura passada pelo cliente |
| Ploomes, Agendor, PipeRun, Moskit, Nectar | Sem conector oficial (só terceiros, não recomendados: dão acesso total com chave) | Não vem no plugin | Estrutura passada pelo cliente |
| Typeform | MCP oficial | Recurso não coberto pelo MCP | Export das respostas em CSV |
| Tally | MCP oficial (beta), `https://api.tally.so/mcp`, OAuth | API key quando o host não suportar OAuth | Export das respostas |
| Meta / WhatsApp | WhatsApp Business Tools MCP, `https://mcp.facebook.com/whatsapp_business_tools`, OAuth | Token de System User com permissão mínima | Export do catálogo de templates |
| Outro CRM ou planilha | Verificar se há conector no diretório do Claude | Não vem no plugin | Estrutura passada pelo cliente |

Para o cliente, mostre só o link do conector do sistema dele (ou o roteiro da estrutura, sem conexão), nunca a tabela inteira. Conector adicionado em claude.ai aparece também no Claude Desktop e no Claude Code da mesma conta.

## Caminho C · Sem conexão
**Agora (etapas 1 a 4): só a estrutura**, passada pelo cliente, uma pergunta por vez (roteiro no Passo 6 do setup): pipelines; etapas de cada pipeline; campos personalizados (dizendo se é do contato ou da oportunidade); etiquetas; quem do time usa o sistema; motivos de perda. Pode ser copiada da tela de configurações ou descrita. O que o cliente não souber vira lacuna 🟡, sem bloquear. Contagens de contatos e oportunidades ficam para a etapa 5.

**Se o cliente já tem um export pronto** (por exemplo, de negócios): guardar sem editar em `1_sistema_antigo/` e extrair dele só a estrutura: cabeçalhos, valores distintos de pipeline, etapa, responsável e motivo de perda, e contagens. Nunca copiar nomes, telefones ou e-mails para outro arquivo nem para a conversa.

**Só na etapa 5, depois do de/para assinado** (pedido pela skill `worksales-higienizacao-carga`): contatos (com telefone, e-mail, dono e data de criação), oportunidades (com pipeline, etapa, valor, dono e status), conversas (se for levar o histórico). Guardar sem editar em `1_sistema_antigo/`, com a data no nome do arquivo.
