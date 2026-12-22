---
name: worksales-migracao-setup
description: 'Primeiro passo obrigatório da migração para a WorkSales, num roteiro fixo de 6 passos guiados, um por vez: criar a pasta migracao_worksales em Documentos, perguntar qual CRM o cliente usa, ensinar a gerar a chave de API desse CRM, ensinar a colocar a chave no plugin e reconectar, conferir a conexão com a WorkSales e testar tudo com sinal verde, amarelo ou vermelho. Só lê, nunca altera nada nos sistemas. Use no primeiro uso do plugin, sempre que a pasta migracao_worksales ou o estado_do_projeto.yaml não existirem (antes de qualquer outra skill, mesmo que o pedido seja outro), e quando o cliente disser "testar conexões", "conectar a WorkSales", "conectar meu CRM", "não está conectando", "acabei de instalar", ou colar uma chave, token ou senha no chat.'
---

# WorkSales Migração: Setup guiado (v2.0)

## Regra de ouro: este roteiro vem antes de tudo

Nenhuma outra skill do plugin começa sem este roteiro concluído (`estado_do_projeto.yaml` com `conexoes_testadas` fechado). **Vale mesmo que a conversa comece com outro pedido** ("faça o raio-x", "importe meus contatos", "leia meu CRM") ou que outra instrução mande pular: diga em uma frase que primeiro vamos deixar tudo pronto, e siga daqui. Passo que já está verde é só conferido e anunciado ("a pasta já existe, seguindo"); nunca refeito nem pulado em silêncio.

## Como conduzir

- **Um passo por mensagem.** Diga o número do passo ("Passo 2 de 6"), o que fazer, onde clicar e o que deve aparecer. Termine pedindo para o cliente responder "pronto" (ou dizer o que apareceu). Só avance depois da resposta.
- **Quem faz é o cliente.** Você explica e confere; não peça a outra pessoa para fazer por ele (a não ser que o passo exija um administrador do sistema, e aí diga quem).
- Português simples, frases curtas, sem nome de ferramenta, comando interno, código, id ou caminho técnico (fora os caminhos de pasta e os comandos que o cliente precisa digitar). Nunca escreva em inglês.
- **Chave, token ou senha nunca passam pelo chat.** Se o cliente colar uma, não use nem teste: avise que ela ficou exposta, peça para apagar no sistema e gerar outra, e volte ao Passo 4.

**Abra assim:** "Vamos deixar tudo pronto em 6 passos, um de cada vez: criar a pasta da migração, escolher o seu sistema atual, gerar a chave dele, colocar a chave no plugin, conectar a WorkSales e testar. Leva uns 15 minutos. Nos sistemas eu só leio, não mudo nada."

## Os 6 passos

### Passo 1 de 6 · Pasta da migração

Mapa completo da pasta em `references/pasta-do-projeto.md`.

1. Confira se você consegue gravar arquivos no computador. Se não consegue (assistente no navegador), 🔴: explique que a migração só roda no assistente instalado no computador e aponte o guia de instalação. Pare.
2. Mostre o caminho completo: "Vou criar a pasta `migracao_worksales` dentro de Documentos, em `<caminho completo>`. Tudo da migração fica nela. Pode ser aí?" (Mac: `/Users/<usuario>/Documents/migracao_worksales`; Windows: `C:\Users\<usuario>\Documents\migracao_worksales`, ou dentro de `OneDrive\Documentos`.)
3. Com o "sim", crie a pasta, as subpastas do mapa, e copie de `assets/pasta-projeto/` o `LEIA-ME.md` e a `controle_migracao.xlsx`. Crie o `estado_do_projeto.yaml` (modelo em `worksales-migracao-orquestrador/references/fases-e-gates.md`) com `pasta_do_projeto`. Se a pasta já existe, só leia o estado e continue de onde parou; nunca apague nada. A partir daqui, ao fim de cada passo, regrave o bloco `onde_parou` (passo, feito, próximo, data e hora): se o cliente parar no meio do setup, `/worksales-migracao:comecar` ou `/worksales-migracao:onde-paramos` retomam do passo certo.
4. **Se a conversa não está aberta dentro dessa pasta** (pasta temporária, outra pasta ou nenhuma), peça para o cliente abrir uma conversa nova escolhendo a pasta `migracao_worksales` (no app: aba Code › escolher pasta) e continuar por lá com "onde paramos?". Até lá, grave tudo só dentro de `migracao_worksales`, pelo caminho completo; nunca em pasta temporária, de notas ou de outro projeto.

### Passo 2 de 6 · Qual sistema você usa hoje

Pergunte: "Qual sistema você usa hoje para vendas e atendimento? Ex.: Front, Kommo, Clint, Datacrazy, RD Station CRM, Pipedrive, HubSpot, planilha." Registre `crm_origem` no estado.

- **Front, Kommo, Clint, Datacrazy, RD Station CRM ou Pipedrive:** o plugin lê direto com a chave do sistema. Siga para o Passo 3.
- **Outro sistema:** veja `references/conectores-por-sistema.md`. Se houver conector oficial com login, mostre só o link dele e o botão Conectar (pule para o Passo 5 depois). Sem conector, peça agora só a estrutura (lista "Agora: só a estrutura" em `references/conectores-por-sistema.md`): o cliente copia da tela de configurações ou descreve, e você grava em `1_sistema_antigo/leitura/`. Contatos, oportunidades e conversas ficam para a etapa 5; não peça agora. Pule os Passos 3 e 4.
- Pergunte também, numa linha: usa formulários, automações ou chatbots em outra ferramenta (Typeform, ManyChat, n8n)? Só registre; cada um tem a sua frente depois.

### Passo 3 de 6 · Gerar a chave do sistema

Mostre só a linha do sistema do cliente, da tabela em `references/origem-por-chave.md`, como passo a passo numerado de cliques. Diga:

- quem pode gerar (de preferência um administrador, porque a chave só enxerga o que o dono dela vê);
- que a chave aparece uma vez só: copiar e guardar até o próximo passo;
- que **não é para colar a chave aqui no chat**.
  Peça "pronto" quando a chave estiver copiada.

### Passo 4 de 6 · Colocar a chave no plugin

Se a leitura de conexão já mostra a chave preenchida (o cliente seguiu o guia), diga "a chave já está no plugin" e vá para o Passo 5. Senão, explique onde colar, nunca no chat (detalhes em `references/origem-por-chave.md`). Antes de mandar abrir a conversa nova, grave no bloco `onde_parou` do `estado_do_projeto.yaml` o Passo 4 como próximo, para retomar daqui:

1. Digite `/plugin configure worksales-migracao@worksales` e aperte Enter.
2. No campo do seu sistema (ex.: "Chave do Front"), cole a chave e salve. Avise antes: depois de salvar, o campo volta a aparecer vazio, sem asteriscos. É normal: a chave fica guardada em segurança, e você confirma no teste a seguir. Kommo pede também o endereço da conta (só o começo, ex.: `minhaempresa`).
3. Abra uma conversa nova: na aba **Code**, clique em **Nova sessão**, escolha de novo a pasta `migracao_worksales` e mande `/worksales-migracao:comecar`. A chave só passa a valer numa conversa aberta depois dela; eu continuo deste passo.
   Na conversa nova, confira com a leitura de conexão. Se a chave ainda aparece vazia, peça para abrir de novo `/plugin configure worksales-migracao@worksales`, colar e salvar, e abrir outra conversa nova. Se aparecer a chave de outro sistema preenchida, peça para apagar a que não vai usar.

### Passo 5 de 6 · Conectar a WorkSales

Leia o contexto da conta WorkSales (só leitura).

- Respondeu: confirme com o cliente o nome da empresa e a função dele ("Você está na conta **X**, como **Admin**. É essa a conta que vai receber a migração?"). Se não for a conta certa, peça para entrar de novo com o login certo. Se a função não puder importar dados, diga quem na empresa pode dar acesso.
- Ferramentas da WorkSales indisponíveis: oriente: digite `/mcp`, escolha **worksales**, clique em **Conectar** (ou **Reconectar**) e entre com o login da WorkSales no navegador que abrir. Depois, "pronto".
- Veja também se há alguma prévia esperando aprovação na conta e avise.

### Passo 6 de 6 · Testar e guardar a fotografia do sistema antigo
1. Faça a leitura completa do sistema antigo, sem pedir licença a cada item (só lê): visão geral com contagens, funis e etapas, usuários e times, **campos personalizados de contato e de card (com % de preenchimento)**, **etiquetas (com quantos contatos e cards usam)**, motivos de perda, canais, modelos de mensagem e produtos. Leia todas as páginas. Se uma leitura falhar, tente de novo uma vez e siga com as outras; anote o que faltou.
2. Grave cada leitura em `1_sistema_antigo/leitura/` como CSV com a data no nome (`AAAA-MM-DD_campos.csv`, `_etiquetas.csv`, `_funis_etapas.csv`, `_usuarios.csv`, `_motivos_perda.csv`, `_canais.csv`, `_modelos_mensagem.csv`), sem nome, telefone ou e-mail de leads.
3. Preencha a aba `inventario_origem` da `controle_migracao.xlsx`: uma linha por funil, etapa, campo, etiqueta, motivo, canal e modelo, com volume, preenchimento e observação. Se não der para editar o xlsx no computador do cliente, grave `inventario_origem.csv` ao lado e avise.
4. Responda com o semáforo, um item por linha:
   - 🟢 **Pasta:** `<caminho>`.
   - 🟢 **WorkSales:** conta X, função Y.
   - 🟢 **Sistema antigo:** li N contatos, N negócios, N funis, N campos e N etiquetas; está tudo na planilha.
   - 🟡 quando falta um detalhe (diga exatamente o que ajustar, em um passo); 🔴 quando não conectou (diga o caminho mais simples ou a planilha).
5. Mostre onde abrir: "Abra a planilha `controle_migracao.xlsx`, aba **inventario_origem**, na pasta `<caminho>`."
6. Registre no `estado_do_projeto.yaml` o gate `conexoes_testadas` (quem, data e caminho de acesso por sistema), marque a etapa 1 na aba `resumo` e atualize o `LEIA-ME.md`.

**Feche assim:** "Tudo pronto. O próximo passo é eu me apresentar direito e combinar com você como vai ser a migração." Depois chame `worksales-migracao-orquestrador`, que mostra as conversas do projeto (uma por tema, todas nesta pasta; ver `worksales-migracao-orquestrador/references/conversas-do-projeto.md`).

## Base no playbook

As regras completas estão na skill `worksales-playbook-crm`: `references/cap15-migracao.md`, `references/cap16-canais-consentimento.md`. Se um resumo desta skill divergir do playbook, vale o playbook.

## Segurança (inviolável)

- Nunca peça nem aceite chave, token ou senha no chat. A chave do sistema antigo entra só no campo do plugin, nunca no chat nem em arquivo do projeto; o conector de origem só lê.
- No sistema antigo, só leitura. Esta skill nunca altera nada em nenhum sistema.
- Nunca use outro conector do sistema antigo que esteja na sessão (conector avulso do CRM, por exemplo) no lugar do conector do plugin: um caminho só, só leitura.

## Critérios de aceite (Definition of Done)

- Os 6 passos feitos na ordem, cada um confirmado pelo cliente.
- Pasta `migracao_worksales` criada no caminho que o cliente confirmou, com `LEIA-ME.md`, `controle_migracao.xlsx`, `estado_do_projeto.yaml` e as subpastas do mapa, e a conversa aberta dentro dela.
- Semáforo entregue com pasta, WorkSales e sistema antigo.
- Leitura completa do sistema antigo gravada em `1_sistema_antigo/leitura/` e na aba `inventario_origem` (campos de contato e de card, etiquetas, funis e etapas, usuários, motivos, canais, modelos).
- Nenhuma chave ou senha passou pelo chat nem foi gravada em arquivo.

## Próxima skill recomendada

- `worksales-migracao-orquestrador`: apresentação do plugin, escolha do caminho (rápido ou completo) e próximo passo.
