# Manual do cliente · Migração para a WorkSales com o Claude

Este manual mostra, passo a passo, como instalar o assistente de migração da WorkSales no Claude. Leva uns 15 minutos. Faça um passo de cada vez.

> Usa o ChatGPT? Veja o [Guia de instalação](https://github.com/brennopinheiro/worksales-claude-plugins/blob/main/GUIA-DE-INSTALACAO.md).

## O que o assistente faz

Ele leva a sua operação comercial para a WorkSales com você, do começo ao fim, em português simples e uma pergunta por vez:

1. **Entende a sua operação atual.** Conecta no CRM que você usa hoje e lê funis, etapas, campos, etiquetas, usuários, produtos, origens dos leads e motivos de perda. Registra tudo em documentos e planilhas numa pasta do seu computador.
2. **Desenha como fica a sua operação na WorkSales.** Você escolhe: levar do jeito que está ou melhorar com as boas práticas do Playbook de CRM. Ele entrega o de/para (para onde vai cada coisa), os funis e as etapas, o plano de campos, o plano de etiquetas, os motivos de perda, os times e a distribuição de leads.
3. **Faz o setup da sua operação na WorkSales:** cria funis, etapas, campos, etiquetas, motivos de perda e times, e cadastra o que a WorkSales precisa saber da empresa (produtos com preço, público, tom de voz e regras de atendimento). Sempre com uma prévia e o seu "sim".
4. **Prepara as planilhas de carga para a importação:** contatos, negócios (cards), etiquetas, campos e histórico de conversas, já limpos. Você sobe aos poucos e ele confere cada lote.
5. **Cuida do resto:** WhatsApp e canais, modelos de mensagem do WhatsApp, formulários, automações e robôs (ManyChat, n8n, Make) e agentes de IA, com base de conhecimento e instruções prontas para testar.
6. **Vira a chave com você** e acompanha as primeiras semanas.
7. **Tira dúvidas de CRM** a qualquer hora.

**Onde ficam os seus dados:** o sistema antigo é lido pelo conector do plugin, com a chave do próprio sistema; o conector só repassa a informação, não guarda a chave nem os dados e nunca altera nada lá. Documentos e planilhas ficam no seu computador. A WorkSales só recebe o que você aprovar.

Na primeira conversa, ele mesmo explica tudo isso. Para ver de novo, escreva **o que você faz?**.

## Use no computador, não no navegador

A migração roda no **Claude Code**, no aplicativo Claude Desktop (aba **Code**) ou no terminal. Ele cria e organiza a pasta da migração no seu computador e prepara as planilhas de importação ali.

**Não use o Claude pelo navegador (claude.ai) para a migração.** Pelo navegador o assistente não consegue gravar arquivos no seu computador.

## Antes de começar

- [ ] O aplicativo **Claude Desktop** instalado no computador ([baixar aqui](https://claude.ai/download)).
- [ ] O seu login da WorkSales, de preferência de administrador.
- [ ] O nome do sistema que você usa hoje (Front, HubSpot, RD Station, Pipedrive, Kommo, planilha...).
- [ ] A pasta `migracao_worksales` dentro de **Documentos** (Mac: `Documentos/migracao_worksales`; Windows: `C:\Users\<seu usuário>\Documents\migracao_worksales`). Tudo minúsculo, sem acento, com `_`.

## Passo 1 · Abrir a pasta no Claude

1. Abra o **Claude Desktop**.
2. Clique na aba **Code**.
3. Escolha a pasta `migracao_worksales`, em Documentos.

> Use sempre essa mesma pasta. É nela que o Claude guarda onde vocês pararam. No primeiro uso ele cria dentro dela:
> - `controle_migracao.xlsx`: a planilha do projeto, que você compartilha com o time WorkSales no Google Drive;
> - `1_sistema_antigo`: onde você salva o que baixar do sistema antigo;
> - `2_importacao_worksales`: as planilhas prontas para subir na WorkSales, em **Contatos › Importações**, na ordem dos números;
> - `3_documentos` e `4_registros`: textos do projeto e anotações do assistente.
>
> Prefere o **Cowork**? Funciona também: crie um projeto com **Usar pasta existente** e escolha a mesma pasta.

## Passo 2 · Instalar o assistente

Na caixa de mensagem, escreva estas duas linhas, uma de cada vez, apertando Enter depois de cada uma:

```
/plugin marketplace add brennopinheiro/worksales-claude-plugins
```

```
/plugin install worksales-migracao@worksales
```

Pronto quando aparecer que o plugin foi instalado.

> No Cowork: **Plugins > Adicionar > Adicionar marketplace**, digite `brennopinheiro/worksales-claude-plugins` e instale o **worksales-migracao**.

## Passo 3 · Conectar a WorkSales

1. Escreva `/mcp` e aperte Enter.
2. Escolha **worksales** na lista.
3. Clique para entrar. O navegador abre: faça login na WorkSales e autorize.
4. Pronto quando aparecer **Conectado**. Você não copia nenhuma chave.

> No Cowork: abra o plugin, seção **Conectores**, e clique em **Conectar** no **worksales**.

## Passo 4 · Conectar o seu sistema antigo

Veja na tabela da seção **"Como conectar o seu sistema antigo"**, mais abaixo, qual é o caminho do seu sistema.

**Vem do Front, Kommo, Clint, Datacrazy ou RD Station CRM?** O conector já vem no assistente. Só falta a sua chave:

1. Gere a chave no seu sistema (o caminho de cada um está na tabela mais abaixo).
2. No Claude, escreva `/plugin configure worksales-migracao@worksales` e aperte Enter.
3. Cole a chave no campo do **seu** sistema e salve. No Kommo, preencha também o endereço da conta (só o começo, ex.: `minhaempresa`).
4. Escreva `/mcp`, escolha **origem** e clique em reconectar.

> **Nunca cole a chave na conversa.** Só no campo do passo 3.

## Passo 5 · Testar

Escreva **testar conexões**. O Claude responde com um sinal para cada item:

- 🟢 **Verde:** tudo certo.
- 🟡 **Amarelo:** falta um detalhe. Ele diz qual.
- 🔴 **Vermelho:** não conectou. Ele mostra o caminho mais simples.

O teste só lê. Nada muda na WorkSales nem no seu sistema antigo.

## Passo 6 · Começar

Escreva **quero começar minha migração para a WorkSales**.

| Você escreve                       | O que acontece                                                                              |
| ---------------------------------- | ------------------------------------------------------------------------------------------- |
| "onde paramos?"                    | Retoma de onde parou e diz o próximo passo.                                                 |
| "quero importar do jeito que está" | Caminho rápido: leva a sua operação como ela é hoje e prepara as planilhas para você subir. |
| "cadastrar minha empresa" | Preenche na WorkSales os dados da empresa, os produtos com preço, o público e as regras. Ele junta quase tudo sozinho (do que já sabe, do seu site e do sistema antigo) e só pergunta o que faltar. |
| "por que isso é campo e não tag?"  | Explica a regra com um exemplo do seu negócio.                                              |
| "me mostra a prévia de novo"       | Mostra de novo o que vai ser criado antes do seu "sim".                                     |

## Como conectar o seu sistema antigo

Primeiro, ache o seu sistema na tabela. Depois siga a coluna **O que fazer**.

| Seu sistema | Tem conector? | O que fazer |
| --- | --- | --- |
| **Front** (wts.chat, Helena) | Sim, já vem no assistente | Gere a chave em **Ajustes > Integrações > Integração via API > Novo** e siga o Passo 4. |
| **HubSpot** | Sim, oficial | Abra [o conector do HubSpot](https://claude.ai/directory/875dee50-9b3f-452b-af8c-fbc839966273), clique em **Conectar** e entre com a sua conta HubSpot. [Ajuda do HubSpot](https://www.hubspot.com/claude/connector) |
| **Pipedrive** | Sim, oficial | Abra [o conector do Pipedrive](https://claude.ai/directory/pipedrive-mcp), clique em **Conectar** e autorize. [Ajuda do Pipedrive](https://support.pipedrive.com/article/mcp-claude) |
| **ActiveCampaign** | Sim, oficial | Abra [o conector do ActiveCampaign](https://claude.ai/directory/adf5273a-9e9f-414c-a213-2b64a4aa36ae), clique em **Conectar** e digite o nome da sua conta (o que vem antes de `.activehosted.com`). Precisa ser administrador. [Ajuda](https://developers.activecampaign.com/page/connect-claude) |
| **Salesforce** | Sim, oficial | Abra [o conector do Salesforce](https://claude.ai/directory/3506a031-fdd4-4a4e-9b6a-0af77a15efb2) e clique em **Conectar**. |
| **Zoho CRM** | Sim, oficial | Abra [o conector do Zoho CRM](https://claude.ai/directory/6931befd-bf61-4bf3-92e1-f96c8d2904ac) e clique em **Conectar**. |
| **RD Station CRM** | Sim, já vem no assistente | Gere a chave em **seu nome (canto superior direito) > Perfil > Token da instância** e siga o Passo 4. |
| **Kommo** | Sim, já vem no assistente | Um administrador gera a chave em **Configurações > Marketplace de integrações > Criar integração > Privada > Chaves e escopos > Gerar token de longa duração**. Siga o Passo 4. |
| **Clint** | Sim, já vem no assistente (plano Elite) | Um administrador copia a chave em **Conta (canto superior direito) > API**. Siga o Passo 4. |
| **Datacrazy** | Sim, já vem no assistente | Crie a chave em **Configurações > Chaves de API > Criar nova chave**. Siga o Passo 4. |
| **Ploomes, Agendor, PipeRun, Moskit, Nectar** ou outro | Não tem conector | Use a **planilha** (abaixo). |

> Conectou no site do Claude? Ele aparece sozinho no aplicativo, na mesma conta. Use sempre um usuário que **só lê**, se o seu sistema permitir.

**Planilha (serve para qualquer sistema):** exporte do seu sistema os contatos, os negócios (com etapa, valor e dono), os funis e etapas, os campos personalizados, as etiquetas e a lista de quem não quer receber mensagens. Coloque os arquivos na pasta da migração, sem editar. O assistente cuida do resto.

## As 3 regras de ouro de segurança

1. **Nunca cole senha ou chave na conversa.** Se colar sem querer, apague essa chave no sistema antigo e gere outra.
2. **No sistema antigo, só permissão de leitura.** A migração só precisa ler.
3. **Depois da virada, desconecte o que foi temporário.**

## Na call com o especialista WorkSales

Antes da call, faça os Passos 1 a 5. Na call, o especialista acompanha você na mesma pasta. As aprovações são suas, escritas no chat.

## Problemas comuns

| O que aconteceu                                        | O que fazer                                                                     |
| ------------------------------------------------------ | ------------------------------------------------------------------------------- |
| Não acho a aba Code                                    | Atualize o Claude Desktop. Se ainda não aparecer, use o Cowork.                 |
| O comando `/plugin` não funciona                       | Confira se está na aba **Code** ou no **Cowork**, não numa conversa comum.      |
| Conta da empresa (Team ou Enterprise) bloqueia plugins | Peça ao administrador do Claude para liberar.                                   |
| O teste deu vermelho na WorkSales                      | Escreva `/mcp`, escolha **worksales** e entre de novo, na conta certa.          |
| O teste deu amarelo no Front                           | A chave está errada ou vencida. Gere outra no Front e repita o Passo 4.         |
| O Claude não lembra onde paramos                       | Abra a mesma pasta da migração e escreva "onde paramos?".                       |
| Colei uma chave no chat                                | Apague a chave no sistema antigo, gere outra e use o campo certo ou a planilha. |

Dúvidas: fale com o seu especialista WorkSales.
