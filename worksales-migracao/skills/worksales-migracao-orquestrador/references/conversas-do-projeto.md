# Conversas do projeto: uma por tema, todas na mesma pasta

O assistente **não abre conversas sozinho**. Quem abre é o cliente. O assistente diz quando abrir uma conversa nova e qual comando mandar nela. Todas as conversas ficam na mesma pasta `migracao_worksales` e leem o mesmo `estado_do_projeto.yaml` e a mesma `controle_migracao.xlsx`, então qualquer uma sabe o que as outras já fizeram.

## Por que separar
Uma conversa longa fica lenta e mistura assuntos. Com uma conversa por tema, o cliente acha cada assunto fácil e pode tocar as frentes paralelas ao mesmo tempo que o trabalho com os dados.

## As conversas

| Conversa | Comando para abrir (Claude) | Frase para abrir (Codex) | Quando |
| --- | --- | --- | --- |
| 1. Setup | `/worksales-migracao:comecar` | começar migração WorkSales | primeira |
| 2. Empresa, operação e times | `/worksales-migracao:empresa`, depois `/worksales-migracao:processo` | cadastrar a empresa / desenhar a operação | depois do setup |
| 3. Raio-x e de/para | `/worksales-migracao:raio-x` | raio-x do sistema antigo | com a estrutura nova aprovada |
| 4. Montar e importar | `/worksales-migracao:montar`, depois `planilhas` e `importar` | montar a WorkSales / preparar as planilhas | com o de/para assinado |
| 5. Virada | `/worksales-migracao:virada` | virar a chave | com a importação conferida |
| Canais e WhatsApp | `/worksales-migracao:canais` | canais e WhatsApp | em paralelo, a partir do setup |
| Modelos de mensagem do WhatsApp | `/worksales-migracao:modelos-whatsapp` | modelos do WhatsApp | em paralelo |
| Formulários | `/worksales-migracao:formularios` | formulários | em paralelo |
| Automações e chatbots | `/worksales-migracao:automacoes` | automações e chatbots | em paralelo |
| Agentes de IA | `/worksales-migracao:base-conhecimento`, depois `/worksales-migracao:agente-ia` | agente de IA | em paralelo, depois da conversa 2 |

No caminho rápido, as conversas 2 e 3 viram uma só: `/worksales-migracao:importacao-rapida`.

## Como orientar o cliente
- **No fim do setup**, mostre a lista acima em poucas linhas e diga qual é a próxima conversa. Ofereça abrir as frentes paralelas quando ele quiser.
- **No fim de cada etapa**, diga: "Esta parte acabou. Abra uma conversa nova nesta mesma pasta e mande `<comando>`." No Claude: aba **Code** › **Nova sessão** › pasta `migracao_worksales`. No Codex: nova conversa no projeto `migracao_worksales`.
- Se o cliente pedir, na conversa errada, algo de outro tema, responda dúvidas rápidas ali mesmo. Para trabalho de verdade, indique a conversa certa e o comando.
- Nunca diga que abriu ou vai abrir uma conversa: só o cliente consegue.

## Onde cada conversa parou
O bloco `onde_parou` do `estado_do_projeto.yaml` tem uma entrada por conversa (`principal`, `canais`, `modelos_whatsapp`, `formularios`, `automacoes`, `agentes_ia`). Cada conversa atualiza só a sua entrada. "Onde paramos?" mostra todas, em uma linha cada.

## Duas conversas ao mesmo tempo
Cada conversa grava só na sua aba da `controle_migracao.xlsx` (canais em `canais`, formulários em `formularios` e assim por diante). Antes de gravar, abra o arquivo de novo, na hora, e grave só a sua aba; nunca salve a partir de uma cópia lida antes. Se o arquivo estiver aberto no Excel do cliente e não der para gravar, grave `controle_migracao_<aba>.csv` ao lado e avise.
