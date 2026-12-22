# Como ler os modelos de mensagem antigos (v1.1)

Guarde o catálogo antigo **antes** de mexer no número: depois de trocar de empresa ou de conta, ele pode sumir. Tente nesta ordem e pare no primeiro que trouxer a lista completa. Nenhum caminho pede token no chat.

| Caminho | Situação |
|---|---|
| 1. Sistema antigo | Funciona no Front (testado: 37 modelos lidos), Kommo e Clint. RD Station, Pipedrive e Datacrazy não entregam modelos pela API. |
| 2. Conector oficial da Meta | Tem a função de listar e abrir modelos, mas pode não funcionar para o cliente (veja abaixo). Não testado com conta de cliente. |
| 3. Prints do cliente | Sempre funciona. |
| WorkSales | Só para conferir depois de conectar o número. Não é fonte do catálogo antigo. |

## 1. Pelo sistema antigo
Se a chave do sistema antigo está no plugin, leia com `origem_templates`. Traz nome, texto e canal de cada modelo. Respostas rápidas sem canal não são modelos da Meta: separe na triagem. Se o sistema não trouxer categoria, idioma ou status, complete pelo caminho 2 ou 3.

## 2. Pelo conector oficial da Meta ("WhatsApp Business Tools")
- Endereço: `https://mcp.facebook.com/whatsapp_business_tools`. Entra com a conta do Facebook, sem chave. Adicionar no Claude: Configurações > Conectores > Adicionar conector personalizado, colar o endereço e clicar em Conectar. No Claude Code: `claude mcp add --transport http whatsapp-meta https://mcp.facebook.com/whatsapp_business_tools` e depois `/mcp`. Guia oficial: https://developers.facebook.com/documentation/mcp/connect-an-mcp-client
- **O que ele lê:** a lista de modelos de uma conta e o conteúdo de cada um. **Não lê conversas nem histórico de mensagens**: não existe ferramenta para isso, só para enviar.
- **Por que pode não funcionar:** a Meta diz que a maioria das funções exige ser administrador do Meta Business **e** de um app da Meta com WhatsApp. Quem conectou o WhatsApp por um CRM normalmente não tem esse app; o app é do CRM. Além disso, o conector ainda está em teste e é liberado aos poucos.
- Teste antes de prometer: peça a lista de empresas e de contas de WhatsApp. Se a lista de modelos vier com erro de permissão ou vazia, vá para o caminho 3 sem insistir.
- Use só para **ler**. Ele também cria, apaga e envia mensagens: nunca use essas ações na migração.

## 3. Pelo próprio cliente
Peça para abrir o Gerenciador do WhatsApp (business.facebook.com > WhatsApp > Modelos de mensagem) e mandar prints, ou copiar o texto de cada modelo que ainda usa. Para a triagem bastam nome, categoria, idioma, texto, variáveis e botões. Se quem tem acesso é o CRM antigo, peça ao suporte dele a lista de modelos.

## Conferir na WorkSales depois de conectar o número
Os modelos ficam guardados na conta de WhatsApp da Meta, não no número. **Não assuma que eles aparecem na WorkSales**: isso só acontece quando a WorkSales é ligada à mesma conta de WhatsApp em que os modelos foram criados, e nem sempre é o caso (por exemplo, quando a conta antiga pertence ao CRM ou o número muda de conta na migração). Depois de conectar, leia com `whatsapp_template_catalog_read` e compare com o catálogo guardado: o que faltar é recriado como rascunho.

## Cenário B (copiar entre contas da mesma empresa)
A cópia em lote da Meta (`migrate_message_templates`) exige acesso técnico à conta. Faça só com o time técnico da WorkSales e com o ok do cliente. Sem isso, trate como Cenário C: recrie como rascunho na WorkSales o que vale a pena manter.
