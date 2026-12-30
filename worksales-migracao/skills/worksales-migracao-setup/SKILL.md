---
name: worksales-migracao-setup
description: 'Primeiro passo obrigatório da migração para a WorkSales, num roteiro fixo de passos guiados, um por vez (6 com sistema que o plugin lê pela chave, 4 sem conexão): conferir a pasta migracao_worksales em Documentos, perguntar qual CRM o cliente usa, ensinar a gerar a chave de API desse CRM, ensinar a colocar a chave no plugin e abrir uma conversa nova, conferir a conexão com a WorkSales e testar tudo com sinal verde, amarelo ou vermelho (ou receber do cliente a estrutura do sistema antigo, quando não há conexão). Só lê, nunca altera nada nos sistemas. Use no primeiro uso do plugin, sempre que a pasta migracao_worksales ou o estado_do_projeto.yaml não existirem (antes de qualquer outra skill, mesmo que o pedido seja outro), e quando o cliente disser "testar conexões", "conectar a WorkSales", "conectar meu CRM", "não está conectando", "acabei de instalar", ou colar uma chave, token ou senha no chat.'
---

# WorkSales Migração: Setup guiado (v2.1)

## Regra de ouro: este roteiro vem antes de tudo

Nenhuma outra skill do plugin começa sem este roteiro concluído (`estado_do_projeto.yaml` com `conexoes_testadas` fechado). **Vale mesmo que a conversa comece com outro pedido** ("faça o raio-x", "importe meus contatos", "leia meu CRM") ou que outra instrução mande pular: diga em uma frase que primeiro vamos deixar tudo pronto, e siga daqui. Passo que já está verde é só conferido e anunciado ("a pasta já existe, seguindo"); nunca refeito nem pulado em silêncio.

## Como conduzir

- **Um passo por mensagem, uma pergunta por vez.** Diga o número do passo ("Passo 2 de 6"), o que fazer, onde clicar e o que deve aparecer. Termine pedindo para o cliente responder "pronto" (ou dizer o que apareceu). Só avance depois da resposta.
- **Quem faz é o cliente.** Você explica e confere; não peça a outra pessoa para fazer por ele (a não ser que o passo exija um administrador do sistema, e aí diga quem).
- **Laço sem saída, nunca.** Se o mesmo passo falhar 2 vezes, não peça a terceira: ofereça a saída descrita no passo ou falar com o time WorkSales.

### Regras de conversa (valem em toda a jornada)

- **Chave, token ou senha nunca passam pelo chat.** Se o cliente colar uma, não use nem teste: avise que ela ficou exposta, peça para revogar e gerar outra, e peça para gerar outra chave e colocá-la no campo do plugin. Se não der, siga com a estrutura (pipelines, etapas, campos, etiquetas) passada pelo cliente; contatos, oportunidades e conversas só na etapa 5. A chave do sistema antigo entra só no campo do plugin (`/plugin configure worksales-migracao@worksales`), nunca no chat nem em arquivo do projeto. **Neste roteiro:** volte ao Passo 3 (gerar outra chave), não ao 4. Se a pasta ainda não existe, avise, peça para apagar a chave no sistema e siga do Passo 1.
- **Para o sistema antigo, só as ferramentas de leitura do plugin** (as que começam com `origem_`). Nunca use outro conector do sistema antigo que esteja instalado. Erro de permissão numa leitura não se repete: diga ao cliente o que não deu para ler e siga sem. Se precisar de algo que uma ferramenta já devolveu (por exemplo, depois que a conversa foi resumida), leia de novo com a ferramenta ou use a aba `inventario_origem`; nunca leia os arquivos internos da conversa.
- **Decisão do projeto fica na pasta do projeto** (planilha, `estado_do_projeto.yaml` ou `3_documentos/`), nunca na memória do assistente: outra conversa ou outra pessoa do time precisa achar ali. Ex.: o padrão de escrita das etiquetas fica na aba `tags` e no `LEIA-ME.md`.
- Fale com o cliente em português simples, frases curtas, nunca em inglês. Explique o porquê de cada passo em uma frase.
- Faça uma pergunta por vez e dê um exemplo de resposta. Se a pessoa não souber, ofereça a opção mais comum e siga.
- Nunca mostre nome de ferramenta, código interno ou nome de gate. Os comandos que o cliente digita (`/worksales-migracao:...`) e os caminhos de pasta podem e devem ser mostrados.
- Nunca peça print de tela: use a leitura do conector ou peça para o cliente descrever em poucas palavras.

**Abra assim (só na primeira vez):** "Vamos deixar tudo pronto, um passo de cada vez: conferir a pasta da migração, escolher o seu sistema atual, gerar a chave dele, colocar a chave no plugin, conectar a WorkSales e testar. São 6 passos (4, se o seu sistema não tiver conexão) e leva uns 15 minutos. Nos sistemas eu só leio, não mudo nada."

**Na volta:** se o `estado_do_projeto.yaml` já existe, não repita a abertura. Leia `onde_parou.setup` e vá direto ao `proximo`, dizendo em uma frase o que já está verde.

## Os passos

### Passo 1 de 6 · Pasta da migração

Mapa completo da pasta em `references/pasta-do-projeto.md`. A pasta fica sempre em Documentos; não ofereça outro lugar. Quem cria a pasta é o cliente; você confere e cria o que vai dentro.

1. Confira se você consegue gravar arquivos no computador. Se não consegue (assistente no navegador), 🔴: explique que a migração só roda no assistente instalado no computador e aponte o guia de instalação. Pare.
2. **Ache a pasta pelo caminho completo** antes de concluir que ela não existe: a pasta desta conversa; Mac `/Users/<usuario>/Documents/migracao_worksales`; Windows `C:\Users\<usuario>\Documents\migracao_worksales` e `C:\Users\<usuario>\OneDrive\Documentos\migracao_worksales`.
3. **A conversa está dentro dela** (o caminho desta conversa é igual a `pasta_do_projeto` do estado, ou ao caminho achado): diga "Estou na pasta `<caminho completo>`, seguindo." Crie o que faltar: as subpastas do mapa e, de `assets/pasta-projeto/`, o `LEIA-ME.md` e a `controle_migracao.xlsx`. Crie o `estado_do_projeto.yaml` (modelo em `worksales-migracao-orquestrador/references/fases-e-gates.md`) com `pasta_do_projeto`. Se já existem, só leia e continue de onde parou; nunca apague nada.
4. **A pasta não existe:** peça para o cliente criar a pasta `migracao_worksales` dentro de Documentos e abrir uma conversa nova nela (no app: aba Code › escolher pasta), mandando `/worksales-migracao:comecar`.
   **A pasta existe, mas esta conversa está em outro lugar:** peça para abrir uma conversa nova nessa pasta (no app: aba Code › escolher pasta) e mandar `/worksales-migracao:comecar`; o comando acha a pasta e continua deste passo.
5. **Depois de 2 tentativas** sem a conversa dentro da pasta, ofereça: (a) seguir nesta conversa, gravando só dentro de `migracao_worksales` pelo caminho completo (crie a pasta em Documentos se o cliente concordar e você conseguir gravar lá); ou (b) falar com o time WorkSales. Nunca grave em pasta temporária, de notas ou de outro projeto.

A partir daqui, ao fim de cada passo, regrave só a entrada `onde_parou.setup` do `estado_do_projeto.yaml` (relendo o arquivo na hora e trocando só essa entrada) com passo, feito, próximo, pendente do cliente, data e hora. Se o cliente parar no meio, `/worksales-migracao:comecar` ou `/worksales-migracao:onde-paramos` retomam do passo certo.

### Passo 2 de 6 · Qual sistema você usa hoje

Pergunte só isto: "Qual sistema você usa hoje para vendas e atendimento? Ex.: Front, Kommo, Clint, Datacrazy, RD Station CRM, Pipedrive, HubSpot, Ploomes, planilha." Registre `crm_origem` no estado.

- **Front, Kommo, Clint, Datacrazy, RD Station CRM ou Pipedrive:** o plugin lê direto com a chave do sistema. Siga para o Passo 3. No Pipedrive, se o cliente já usa o conector oficial do Pipedrive com login e as ferramentas dele aparecem nesta conversa, pode usar esse no lugar da chave (pule os Passos 3 e 4); o caminho padrão é a chave.
- **Sistema com conector oficial com login** (HubSpot, ActiveCampaign, Salesforce, Zoho; ver `references/conectores-por-sistema.md`): se as ferramentas dele já aparecem nesta conversa, use-as (pule os Passos 3 e 4). Se não, mostre só o link do conector do sistema dele; se depois de conectar as ferramentas não aparecerem, siga sem conexão.
- **Sem conexão** (Ploomes, Agendor, PipeRun, Moskit, Nectar, planilha ou outro): diga "No seu caso são 4 passos: já temos a pasta e o sistema; agora conectamos a WorkSales e você me passa a estrutura do sistema antigo." Pule os Passos 3 e 4; o Passo 5 vira "Passo 3 de 4" e o Passo 6 vira "Passo 4 de 4", no ramo "estrutura passada pelo cliente".

Contatos, oportunidades e conversas ficam para a etapa 5; não peça agora em nenhum caso.

### Passo 3 de 6 · Gerar a chave do sistema

Mostre só a linha do sistema do cliente, da tabela em `references/origem-por-chave.md`, como passo a passo numerado de cliques. Diga:

- quem pode gerar (de preferência um administrador, porque a chave só enxerga o que o dono dela vê; o assistente só lê, e a chave deve ser apagada depois da virada);
- que a chave aparece uma vez só: copiar e guardar até o próximo passo;
- que **não é para colar a chave aqui no chat**.
  Peça "pronto" quando a chave estiver copiada.

### Passo 4 de 6 · Colocar a chave no plugin

Se o teste de conexão já mostra a chave conectada (o cliente seguiu o guia), diga "a chave já está no plugin" e vá para o Passo 5. Senão, explique onde colar, nunca no chat (detalhes em `references/origem-por-chave.md`). Antes de mandar abrir a conversa nova, grave em `onde_parou.setup` o Passo 4 como próximo, para retomar daqui:

1. Digite `/plugin configure worksales-migracao@worksales` e aperte Enter.
2. Em **Chave do seu CRM**, cole a chave; em **Qual é o seu CRM**, escreva o nome do sistema (no Front pode deixar vazio). Salve. Avise antes: depois de salvar, o campo volta a aparecer vazio, sem asteriscos. É normal: a chave fica guardada em segurança, e você confirma no teste a seguir. Kommo pede também o endereço da conta (só o começo, ex.: `minhaempresa`).
3. Abra uma conversa nova: na aba **Code**, clique em **Nova sessão**, escolha de novo a pasta `migracao_worksales` e mande `/worksales-migracao:comecar`. A chave só passa a valer numa conversa aberta depois dela; eu continuo deste passo.

**Instalou pelo claude.ai (Plugins › Adicionar › Adicionar marketplace)?** Ali não existe `/plugin configure`: o claude.ai abre a janela **Adicionar conector personalizado** para o conector `origem`. Em **Chave de API**, o cliente cola a chave do CRM e clica em **Adicionar**. Se não for Front, em **Adicionar cabeçalho extra** ele põe `x-origem-crm` com o nome do sistema (no Kommo, também `x-kommo-subdominio`). Depois, conversa nova nesta pasta.

Na conversa nova, faça o teste de conexão. **"Chave vazia" se decide só pelo teste** (o teste diz que não há sistema conectado), nunca pelo campo do plugin, que aparece vazio depois de salvar. Se o teste não achar a chave, peça uma vez para abrir de novo `/plugin configure worksales-migracao@worksales`, colar, salvar e abrir outra conversa nova. Se aparecer a chave de outro sistema, peça para apagar a que não vai usar.
**Depois de 2 tentativas sem chave conectada**, não repita: ofereça (a) seguir sem conexão, com a estrutura passada por ele (Passo 6, ramo "estrutura passada pelo cliente"); ou (b) falar com o time WorkSales e voltar depois com `/worksales-migracao:comecar`.

### Passo 5 de 6 · Conectar a WorkSales

Leia o contexto da conta WorkSales (só leitura).

- Respondeu: confirme com o cliente o nome da empresa e a função dele ("Você está na conta **X**, como **Admin**. É essa a conta que vai receber a migração?"). Se não for a conta certa, nada é lido nem criado nela: peça para entrar de novo com o login certo. Se a mesma conexão é usada para outras empresas (quem atende vários clientes) e trocar o login derrubaria as outras, no Claude Code ofereça uma conexão só desta pasta: `claude mcp add --transport http -s local worksales-<empresa> https://hub.worksales.app/mcp`, depois o cliente roda `claude mcp login worksales-<empresa>` e entra com o login da empresa certa. A conexão nova só aparece numa conversa nova nesta pasta: peça para abrir e mandar `/worksales-migracao:onde-paramos`, e confira o nome da empresa lá. Nunca rode outro Claude por trás (`claude -p`) para usar a conexão nesta conversa. Grave no `estado_do_projeto.yaml` qual conexão é a da empresa. Se a função não puder importar dados, diga quem na empresa pode dar acesso.
- Ferramentas da WorkSales indisponíveis: se o cliente já conectou a WorkSales em claude.ai (Configurações › Conectores), peça para abrir uma conversa nova nesta pasta e mandar `/worksales-migracao:comecar`. Se não, oriente: digite `/mcp`, escolha **worksales**, clique em **Conectar** (ou **Reconectar**) e entre com o login da WorkSales no navegador que abrir. Depois, "pronto". (Qual dos dois é o caminho oficial: a confirmar com o time WorkSales.) Depois de 2 tentativas sem conectar, registre 🔴 na WorkSales, siga para o Passo 6 e indique falar com o time WorkSales.
- Veja também se há alguma prévia esperando aprovação na conta e avise.

### Passo 6 de 6 · Testar e guardar a fotografia do sistema antigo

Só estrutura: pipelines, etapas, campos, etiquetas, usuários, motivos de perda e contagens. Nunca leia nem peça registros de pessoas (contatos, oportunidades, conversas) antes da etapa 5.

**Ramo com conexão** (chave no plugin ou conector oficial com login):

1. Faça a leitura completa da estrutura, sem pedir licença a cada item (só lê): visão geral com contagens, pipelines e etapas, usuários e times, **campos personalizados de contato e de oportunidade (com % de preenchimento)**, **etiquetas (com quantos contatos e oportunidades usam)**, motivos de perda, canais, modelos de mensagem e produtos. Leia todas as páginas. Se uma leitura falhar, tente de novo uma vez e siga com as outras; anote o que faltou.
2. Grave tudo **só na planilha** `controle_migracao.xlsx`, aba `inventario_origem` (veja "Nos dois ramos"). Não crie um arquivo por leitura: a planilha é o único lugar da estrutura do sistema antigo.
3. **Pipeline não é funil.** As ferramentas de leitura de alguns sistemas chamam as pipelines de "funis" ou "painéis". Em arquivo, planilha e conversa, use sempre **pipeline** (e **etapa**). "Funil" é só o funil de marketing, antes da negociação (Playbook, cap. 3).

**Ramo "estrutura passada pelo cliente"** (sistema sem conexão, ou chave que não funcionou depois de 2 tentativas):

1. **Se o cliente já tem um export pronto** (por exemplo, de negócios), peça para salvar sem editar em `1_sistema_antigo/` e extraia dele só a estrutura: cabeçalhos (os campos), valores distintos de pipeline, etapa, responsável e motivo de perda, e contagens. Nunca copie nomes, telefones ou e-mails para outro arquivo nem para a conversa. Não peça export a quem não tem.
2. **Senão, ou para completar**, pergunte uma por vez, com exemplo, dizendo que pode copiar da tela de configurações ou descrever: (1) quais pipelines existem; (2) as etapas de cada pipeline, na ordem; (3) os campos personalizados, dizendo se são do contato ou da oportunidade; (4) as etiquetas; (5) quem do time usa o sistema (nome, e-mail e papel); (6) os motivos de perda. "Não sei" vira lacuna 🟡 e você segue; lacuna não bloqueia.
3. Grave o que recebeu só na aba `inventario_origem`, igual ao ramo com conexão.

**Nos dois ramos:**

1. Preencha a aba `inventario_origem` da `controle_migracao.xlsx`, sem dados de pessoas, **uma linha por item**, com `tipo` = `pipeline`, `etapa`, `campo`, `etiqueta`, `motivo_perda`, `usuario`, `time`, `canal`, `modelo_mensagem` ou `produto`:
   - **pipeline:** nome, finalidade e se está arquivada em `observacao`, cards abertos e fechados em 12 meses em `volume`. Quando a leitura trouxer o valor do negócio por pipeline, anote em `observacao` quanto dos cards tem valor (`valor em 40% dos cards`).
   - **etapa:** uma linha **por etapa de cada pipeline**, nunca só a contagem: nome da etapa, a pipeline dela, `ordem` (como no sistema), cards abertos em `volume` e `tipo_etapa` só com `aberta`, `ganho` ou `perdido` (etapa comum, de entrada ou "normal" é `aberta`; etapa final de venda/ganho é `ganho`; etapa final de perda é `perdido`; na dúvida, `aberta` e anote em `observacao`).
   - **carteira:** uma linha por carteira (carteirização: cada contato fica na carteira de um vendedor ou grupo), com o nome, se a entrada é automática e, em `volume`, quantos contatos da amostra estão nela (campo Carteiras dos contatos). Carteiras com o mesmo nome: anote em `observacao` e pergunte ao cliente de qual time é cada uma.
   - **campo:** uma linha por campo, os personalizados **e os nativos** que a leitura trouxer (UTMs, origem do cadastro, valor, responsável, vencimento, motivo de perda), com `fica_no` (Contato, Oportunidade ou Empresa), pipelines onde aparece e `preenchimento_pct`. Em `valores_distintos`, escreva os valores usados com a quantidade de cada um (`Iniciante (120); Avançado (40)`) e, se for campo de lista, as opções. Quando a leitura disser que um campo de texto se comporta como lista (`sugestao_tipo`), anote em `observacao`: "texto hoje, parece lista: <motivo>". Nunca escreva valores de e-mail, telefone ou nome de pessoa.
   - **etiqueta, motivo, usuário, time, canal, modelo, produto:** uma linha cada, com volume quando houver.
   - `id_origem` sempre que a leitura trouxer. Se não der para editar o xlsx, grave `controle_migracao_inventario_origem.csv` na raiz da pasta, nas mesmas colunas, e avise.
2. Responda com o semáforo, um item por linha:
   - 🟢 **Pasta:** `<caminho>`.
   - 🟢 **WorkSales:** conta X, função Y.
   - 🟢 **Sistema antigo (com conexão):** li N contatos, N oportunidades, N pipelines, N campos e N etiquetas; está tudo na planilha.
   - 🟢 ou 🟡 **Sistema antigo (sem conexão):** recebi a estrutura: N pipelines, N etapas, N campos, N etiquetas, N pessoas e N motivos de perda; as contagens de contatos e oportunidades ficam para a etapa 5. Em 🟡, diga cada lacuna.
   - 🟡 quando falta um detalhe (diga exatamente o que ajustar, em um passo); 🔴 quando não conectou (diga o caminho mais simples ou o ramo "estrutura passada pelo cliente").
3. Mostre onde abrir: "Abra a planilha `controle_migracao.xlsx`, aba **inventario_origem**, na pasta `<caminho>`."
4. Registre no `estado_do_projeto.yaml` o gate `conexoes_testadas` (quem, data e, por sistema, `acesso_origem`: `chave no plugin`, `conector com login` ou `estrutura recebida`), marque a etapa 1 na aba `resumo` e atualize a seção da conversa de setup no `LEIA-ME.md`.
5. Só agora, numa linha: "Você usa formulários, automações ou chatbots em outra ferramenta (Typeform, ManyChat, n8n)?" Só registre; cada um tem a sua frente depois.

**Feche assim:** "Tudo pronto do lado técnico." Siga, **nesta mesma conversa**, o roteiro de fim do setup do `worksales-migracao-orquestrador` (apresentação com as 3 regras, caminho "reorganizar (de/para)" ou rápido, quem aprova, lista de conversas e pedido para abrir a conversa 2 com `/worksales-migracao:empresa`). Não comece o cadastro da empresa aqui.

## Base no playbook

As regras completas estão na skill `worksales-playbook-crm`: `references/cap15-migracao.md`, `references/cap16-canais-consentimento.md`. Se um resumo desta skill divergir do playbook, vale o playbook, exceto nas regras do plugin: ordem dos dados (estrutura antes, contatos e oportunidades só na etapa 5), importação feita pelo cliente na tela, nunca pedir print e nunca chave no chat. Nessas, vale o plugin.

## Segurança (inviolável)

- Nunca peça nem aceite chave, token ou senha no chat. A chave do sistema antigo entra só no campo do plugin, nunca no chat nem em arquivo do projeto; o conector de origem só lê.
- No sistema antigo, só leitura. Esta skill nunca altera nada em nenhum sistema.
- Um caminho por sistema: Front, Kommo, Clint, Datacrazy, RD Station CRM e Pipedrive pela chave no plugin. Conector oficial com login do sistema antigo (HubSpot, Pipedrive e os outros da tabela) só se o cliente já usa, e mesmo com ele o assistente lê só estrutura até a etapa 5 e nunca escreve. Conector de terceiros que pede a chave do CRM, nunca.

## Critérios de aceite (Definition of Done)

- Os passos feitos na ordem (6, ou 4 sem conexão), cada um confirmado pelo cliente.
- Pasta `migracao_worksales` em Documentos, com `LEIA-ME.md`, `controle_migracao.xlsx`, `estado_do_projeto.yaml` e as subpastas do mapa, e a conversa aberta dentro dela (ou a saída das 2 tentativas registrada).
- Semáforo entregue com pasta, WorkSales e sistema antigo.
- Estrutura do sistema antigo gravada na aba `inventario_origem` (uma linha por etapa): lida pelo conector (campos de contato e de oportunidade, etiquetas, pipelines e etapas, usuários, motivos, canais, modelos) ou recebida do cliente (`conexoes_testadas` com `acesso_origem: estrutura recebida`, lacunas em 🟡).
- Nenhuma chave ou senha passou pelo chat nem foi gravada em arquivo. Nenhum registro de pessoa lido ou pedido.

## Próxima skill recomendada

- Nesta mesma conversa: o roteiro de fim do setup do `worksales-migracao-orquestrador`.
- Na conversa 2, aberta pelo cliente: `worksales-contexto-empresa` (`/worksales-migracao:empresa`).
