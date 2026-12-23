# Conversas do projeto: uma por tema, todas na mesma pasta

O assistente **não abre conversas sozinho**. Quem abre é o cliente. O assistente diz quando abrir uma conversa nova e qual comando mandar nela. Todas as conversas ficam na mesma pasta `migracao_worksales` e leem o mesmo `estado_do_projeto.yaml`, o mesmo `LEIA-ME.md` e a mesma `controle_migracao.xlsx`, então qualquer uma sabe o que as outras já fizeram.

## Por que separar

Uma conversa longa fica lenta e mistura assuntos. Com uma conversa por tema, o cliente acha cada assunto fácil e pode tocar as frentes paralelas ao mesmo tempo que o trabalho com os dados.

## As conversas

Entre parênteses, a chave da conversa no bloco `onde_parou`. Tabelas geradas por `12-gerar_comandos.py` (mesmas frases do Codex da apresentação); edite lá, não aqui.

<!-- conversas:inicio -->
**Caminho "reorganizar (de/para)"**

| Conversa | No Claude | No Codex, escreva | Quando |
| --- | --- | --- | --- |
| 1. Setup (`setup`) | `/worksales-migracao:comecar` | "começar migração WorkSales" | primeira |
| 2. Empresa, operação e times (`empresa_operacao`) | `/worksales-migracao:empresa`, depois `/worksales-migracao:processo` | "cadastrar minha empresa", depois "desenhar minha operação" | depois do setup |
| 3. Raio-x e de/para (`raio_x_depara`) | `/worksales-migracao:raio-x` | "fazer o raio-x do meu CRM" | com a estrutura nova aprovada |
| 4. Montar e importar (`montar_importar`) | `/worksales-migracao:montar`, depois `/worksales-migracao:planilhas`, depois `/worksales-migracao:importar` | "montar minha conta WorkSales", depois "preparar as planilhas de importação", depois "acompanhar a importação" | com o de/para assinado |
| 5. Virada (`virada`) | `/worksales-migracao:virada` | "conferir e virar a chave" | com a importação conferida |
| A. Canais e WhatsApp (`canais`) | `/worksales-migracao:canais` | "planejar meus canais" | em paralelo, desde o setup |
| B. Modelos de mensagem do WhatsApp (`modelos_whatsapp`) | `/worksales-migracao:modelos-whatsapp` | "migrar meus modelos do WhatsApp" | em paralelo, desde o setup |
| C. Formulários (`formularios`) | `/worksales-migracao:formularios` | "migrar meus formulários" | em paralelo; rascunho depois da estrutura criada |
| D. Automações e chatbots (`automacoes`) | `/worksales-migracao:automacoes` | "migrar minhas automações" | em paralelo; rascunho depois da estrutura criada |
| E. Agentes de IA (`agentes_ia`) | `/worksales-migracao:base-conhecimento`, depois `/worksales-migracao:agente-ia` | "preparar a base de conhecimento", depois "criar um agente de IA" | em paralelo, depois da conversa 2 |

**Caminho "manter como está"** (as frentes A a E são as mesmas)

| Conversa | No Claude | No Codex, escreva | Quando |
| --- | --- | --- | --- |
| 1. Setup (`setup`) | `/worksales-migracao:comecar` | "começar migração WorkSales" | primeira |
| 2. Empresa (`empresa_operacao`) | `/worksales-migracao:empresa` | "cadastrar minha empresa" | depois do setup |
| 3. Importação rápida (`montar_importar`) | `/worksales-migracao:importacao-rapida`, depois `/worksales-migracao:importar` | "quero importar do jeito que está", depois "acompanhar a importação" | depois da conversa 2 |
| 4. Virada (`virada`) | `/worksales-migracao:virada` | "conferir e virar a chave" | com a importação conferida |
<!-- conversas:fim -->

## Como orientar o cliente

- **No fim do setup**, mostre a lista do caminho escolhido em poucas linhas e peça para abrir a conversa 2. Ofereça abrir as frentes paralelas quando ele quiser.
- **No fim de cada etapa**, diga: "Esta parte acabou. Abra uma conversa nova nesta mesma pasta e mande `<comando>`." No Claude: aba **Code** › **Nova sessão** › pasta `migracao_worksales`. No Codex: nova conversa no projeto `migracao_worksales`.
- Se o cliente pedir, na conversa errada, algo de outro tema, responda dúvidas rápidas ali mesmo. Para trabalho de verdade, indique a conversa certa e o comando; não rode a skill daquele tema ali.
- Nunca diga que abriu ou vai abrir uma conversa: só o cliente consegue.
- Frente que depende da trilha principal confere o gate antes (`estrutura_criada`, `piloto_aprovado`, `go_nogo`); se estiver aberto, grava `pendente_do_cliente: "aguardando etapa N"` e para.

## Onde cada conversa parou

O bloco `onde_parou` do `estado_do_projeto.yaml` tem uma entrada por conversa: `setup`, `empresa_operacao`, `raio_x_depara`, `montar_importar`, `virada`, `canais`, `modelos_whatsapp`, `formularios`, `automacoes`, `agentes_ia`. Cada conversa grava só a sua entrada. "Onde paramos?" só lê e mostra todas as entradas não nulas, uma linha cada.

O `LEIA-ME.md` tem uma seção por conversa; cada conversa atualiza só a sua.

## Duas conversas ao mesmo tempo

- **Releia na hora.** Antes de gravar o `estado_do_projeto.yaml`, o `LEIA-ME.md` ou a `controle_migracao.xlsx`, abra o arquivo de novo e troque só a sua parte (a sua entrada, a sua seção, a sua aba); nunca salve a partir de uma cópia lida antes.
- **Cada conversa grava só a sua aba** da `controle_migracao.xlsx` (canais em `canais`, formulários em `formularios` e assim por diante). A aba `resumo` só a trilha principal escreve (conversas 1 a 5).
- **Plano B:** se o arquivo estiver aberto no Excel do cliente ou não der para gravar o xlsx, grave `controle_migracao_<aba>.csv` na raiz da pasta (nome único por aba; nunca sobrescreva o CSV de outra aba) e avise. A próxima conversa, de qualquer tema, que conseguir abrir a planilha junta esses CSVs, cada um na sua aba, e apaga os CSVs.
