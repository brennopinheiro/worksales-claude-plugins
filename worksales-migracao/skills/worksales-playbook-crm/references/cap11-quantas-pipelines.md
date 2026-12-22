> **Neste arquivo:** 1 · Onde mora cada coisa que costuma virar pipeline por engano · 2 · O teste das 6 coisas: quando uma pipeline nova se justifica · 3 · O caso guiado: reativação de base é campanha, não pipeline · 4 · Isso é pipeline nova ou não? (18 casos) · 5 · Arquitetura de referência: 4 a 6 pipelines costumam bastar · Sinais de pipeline demais · Governança das pipelines · 6 · Anti-padrões de multiplicação de pipelines (o que não fazer e a boa prática) · Passagens de bastão (Handoffs): SDR → Closer e Closer → CS / Onboarding

## 11 · Quantas pipelines? Uma por produto, por campanha ou por processo?

**Status: Existe hoje**. Múltiplas pipelines, filtros por responsável e campos de produto/campanha existem hoje na WorkSales.

Resposta direta à pergunta “não seria ideal apenas 1 pipeline comercial por produto?”: **quase, a unidade certa não é o produto, é o processo comercial** (o que o mercado chama de *motion*). Uma pipeline por **processo de venda**: mesma sequência de etapas, mesmo time/dono, mesmo ritmo e prazo (SLA), mesma definição de ganho e mesma métrica de conversão. Produto, campanha, vendedor, origem e mês são outra coisa, e cada um tem o seu lugar.

> **Em resumo:** Pipeline nova só quando o **processo** é outro. Produto é campo, campanha é segmento + tag/campo de campanha + eventos, vendedor é responsável, origem é campo e mês é data. Reativação de base é campanha: quem demonstra interesse entra na pipeline comercial normal.

> **A tese do capítulo:** pipeline nova só quando o **processo** é outro. Se só muda o nome, outro produto com o mesmo caminho, outra campanha, outro vendedor, outra origem, outro mês, isso é **campo, tag, segmento ou responsável** dentro da pipeline que já existe. Cada pipeline a mais fragmenta o relatório, esconde o funil real e cria uma pipeline que ninguém revisa.

### 1 · Onde mora cada coisa que costuma virar pipeline por engano

| Isso aqui… | Mora onde | Exemplo |
| --- | --- | --- |
| Produto / oferta | Campo do card (`produto_oferta`) + tag | Curso X e curso Y vendidos do mesmo jeito dividem a pipeline; o relatório filtra pelo campo produto |
| Campanha | Segmento (quem entra) + campo/tag de campanha + eventos | `campaign_prd_reativacao_2027_01`, `campaign_prd_blackfriday_2026`, quem demonstra interesse ganha card na pipeline normal |
| Vendedor / time de atendimento | Campo de responsável + filtro por pessoa | “Pipeline do João” vira filtro “responsável = João” na pipeline do processo |
| Origem | Campos nativos de origem do Card (sem tag de origem) | Meta Ads, Google e indicação seguem o mesmo processo; a origem é um campo |
| Mês / turma / lançamento | Data + campo/tag de campanha ou turma | Lançamento de janeiro é campanha com janela, nunca uma pipeline por edição; a turma é um campo do card |
| Forma de pagamento, urgência, região | Campo do card | Pix × boleto, prioridade e UF são campos, nunca pipelines separadas |

### 2 · O teste das 6 coisas: quando uma pipeline nova se justifica

Antes de criar qualquer pipeline, responda: **quantas destas 6 coisas mudam** em relação à pipeline que já existe?

1. **Colunas e portões (gates):** a sequência de etapas é outra, ex.: tem aplicação e seleção, ou tem jurídico aprovando.
2. **Time e dono:** quem trabalha e quem responde pela pipeline é outra equipe.
3. **Prazo e ciclo (SLA):** o ritmo é outro, minutos no checkout, semanas na mentoria.
4. **Campos obrigatórios:** os campos obrigatórios de cada etapa são outros.
5. **Definição de ganho e forecast:** “ganhou” significa outra coisa, ou a probabilidade se calibra de outro jeito.
6. **Permissão e visibilidade:** quem pode ver esses cards é outro grupo.

> **Regra prática: separar só se pelo menos 3 das 6 coisas mudarem, e houver volume para gerir.** Mudou 1 ou 2? É campo, tag, segmento ou responsável dentro da pipeline atual. Mudou 3 ou mais, mas são 5 cards por mês? Continue junto e filtre: pipeline sem volume acaba abandonada. E o contrário também vale: se duas pipelines têm as mesmas etapas, o mesmo dono e o mesmo ritmo, elas são uma só com dois nomes, junte.

#### Quando um produto ganha pipeline própria

Quando o **processo dele é realmente outro**: etapas e portões diferentes, time diferente, ciclo e prazo diferentes, campos obrigatórios diferentes, definição de ganho diferente, **e** volume suficiente para ter dono, reunião de revisão e métrica própria. Repare: o motivo nunca é “é outro produto”; é “é outro caminho”.

#### Quando vários produtos dividem a mesma pipeline

Quando o processo é o mesmo e muda só produto e preço. O campo de produto (`produto_oferta`) resolve: o relatório filtra por produto, a conversão por etapa continua comparável e o vendedor trabalha numa pipeline só. Três cursos low ticket vendidos no checkout são **uma** pipeline, não três.

#### Quando um mesmo produto tem duas pipelines

Quando há **dois processos reais** para o mesmo produto. Ex.: o low ticket vendido sozinho no checkout automático (automação, minutos) e o mesmo low ticket vendido por vendedor no WhatsApp (humano, conversa, objeção). Ou a mentoria vendida por aplicação para gente de fora e por ascensão para quem já é cliente. Mesmo produto, pipelines diferentes, porque o processo é outro.

#### Quando vários produtos dividem a mesma pipeline: exemplo High Ticket com o mesmo time vendendo 3 produtos

Três mentorias ou ofertas high ticket operadas pelo mesmo time de closers, com as mesmas etapas (Aplicação → Qualificação → Call de diagnóstico → Proposta → Ganho/Perdido), rodam em **uma única pipeline de High Ticket**, diferenciadas pelo campo nativo de **Produto** no Card. É o mesmo caso de “quando vários produtos dividem a mesma pipeline”.

> **Vantagem crítica de analytics e operação (troca de produto / downsell na call):** no high ticket é muito comum o lead aplicar para o Produto A (ex.: R$ 15 mil) e, na call de diagnóstico, o closer perceber que o fit real é para o Produto B (R$ 30 mil) ou fazer downsell para o Produto C (R$ 5 mil). Na mesma pipeline, o closer apenas troca o Produto e o valor **no mesmo Card**, preservando origem, SLA e histórico, sem precisar fechar como perdido numa pipeline e abrir em outra, o que sujaria a taxa de perda.

**Benchmark de mercado:** está alinhado à prática oficial da HubSpot (Line Items / Products no Deal), da Salesforce (Opportunity Products) e do Pipedrive (Products no Deal): pipeline representa o processo de venda, e o produto entra como item ou campo vinculado ao Card. Na WorkSales, o relatório já agrupa nativamente por `product` (capítulo 13), então dá para ver o consolidado do time e comparar conversão, ticket e ciclo por produto na mesma pipeline.

#### Downsell na call: como registrar no mesmo Card

Quando o produto de downsell ainda faz parte do mesmo processo comercial do closer, a regra é **não fechar o Card como perdido para abrir outro**. Isso infla a taxa de perda de uma call que, na prática, gerou receita. O closer mantém o mesmo Card, troca o **Produto** nativo e o valor para o produto que fechou, e marca **Ganho**. Para não perder a leitura de marketing, dois campos do Card completam o registro:

| Campo do Card | Como funciona | O que permite medir |
| --- | --- | --- |
| `produto_aplicacao` (travado na entrada) | Nasce preenchido pelo formulário ou pela origem, e o closer não altera. | Comparar a demanda inicial com o fechamento real: quantos leads aplicaram para o Produto A e acabaram fechando no Produto B ou C. |
| **Produto** nativo do Card | Guarda o produto que realmente fechou. É o que o closer troca no upsell ou downsell. | Receita, conversão e ticket por produto vendido. |
| `tipo_fechamento` (lista fechada) | Valores: `venda_direta`, `upsell` ou `downsell`. | No BI, quanto da receita veio da oferta principal e quanto foi salvo em downsell. |

> **A exceção: quando fecha Perdido e nasce outro Card.** Só fecha o Card 1 como Perdido, com motivo claro, e deixa nascer um Card 2 quando o downsell **muda completamente de processo**. Ex.: o lead recusou a mentoria de R$ 30 mil na call e foi encaminhado para comprar um curso barato sozinho, no checkout automático, em outra pipeline. Aqui vale a regra do capítulo 3: processo novo, Card novo.

### 3 · O caso guiado: reativação de base é campanha, não pipeline

Reativar quem já comprou (ou quem esfriou) é o exemplo mais comum de pipeline criada por engano. **Campanha** é outra coisa: tem **público** definido, **oferta**, **janela de tempo**, uma **sequência** de mensagens e tarefas, e **medição** própria. Nada disso exige uma pipeline nova, exige segmento, tag, eventos e a pipeline comercial normal. Veja como operar:

1. **O segmento define quem entra:** ex.: comprou o curso X há 90 dias ou mais, sem compra recente, com permissão de contato (opt-in) válida. Quem pediu para sair (opt-out) fica fora, sem exceção.
2. **A tag e o campo marcam de onde veio:** `campaign_prd_reativacao_2027_01` no contato e o campo de campanha/origem preenchido no card quando ele nascer. É isso que permite medir a campanha depois.
3. **O histórico de eventos registra cada passo:** “mensagem de reativação enviada”, “respondeu”, “clicou na oferta”, evento por evento, com data. É o histórico de eventos que separa quem ignorou de quem esquentou.
4. **Quem demonstra interesse entra no processo normal:** entra na pipeline comercial do produto/processo, **já na etapa certa**: respondeu e quer conversar? *Em atendimento*. Gerou boleto? *Pagamento pendente*. Não nasce uma pipeline “Reativação” com etapas próprias que duplicam as da venda normal.
  - **Regra padrão (90% dos casos), criar NOVO card:** sempre que a oportunidade anterior foi marcada como *Perdida* há mais de 15–30 dias, veio de outra campanha/oferta ou teve mudança de timing/orçamento. Isso preserva a taxa de conversão histórica, o ciclo médio real e a atribuição correta da campanha de reativação.
  - **Exceção controlada, REABRIR oportunidade existente:** apenas quando a perda foi recente (ex.: até 7–15 dias) por erro operacional ou o cliente retomou exatamente a mesma proposta ainda válida, sem troca de oferta nem de campanha. Nunca reabra card antigo de outra campanha.
5. **Quem não responde não vira card:** fica só com tag e eventos, e sai do segmento quando a janela da campanha fecha. Card sem intenção polui a pipeline.
6. **A medição da campanha é um filtro, não uma pipeline:** conversão dos cards com aquela campanha dentro da pipeline normal (quantos entraram, em que etapa estão, quantos ganharam), sem quebrar o histórico de etapas nem a conversão histórica da pipeline.

> **A exceção rara:** uma operação de win-back **permanente**: time próprio, processo e prazos próprios, volume contínuo o ano inteiro, já não é campanha: é processo, e pode ter pipeline própria pelo teste das 6 coisas. O teste para decidir é uma pergunta só: **“se a campanha acabar mês que vem, essa pipeline continua existindo?”** Se a resposta é não, era campanha, e pipeline de campanha nasce para ser abandonada.

### 4 · Isso é pipeline nova ou não? (18 casos)

| Caso | Pipeline nova? | Onde mora / por quê |
| --- | --- | --- |
| Reativação de base | **[Não, campanha]** | Segmento + tag/campo de campanha + eventos; card na pipeline comercial normal (exceção: win-back permanente com time próprio) |
| Lançamento de janeiro | **[Não, campanha]** | Janela de tempo + tag `campaign_prd_lancamento_2027_01`; a venda segue o processo de sempre. O funil do lançamento roda no Contato (modelo híbrido, capítulo 19). Só se houver recuperação humana na janela de carrinho, use a pipeline única e opcional [Vendas] Recuperação de Carrinho de Lançamentos (Opcional) (capítulo 19), com cada edição marcada por `campaign_prd_*` e pelo campo `campanha_ativa`. |
| Black Friday | **[Não, campanha]** | Oferta e prazo mudam; a sequência de etapas, não. Campo/tag de campanha mede o resultado |
| Pipeline por vendedor (“do João”, “da Ana”) | **[Não]** | Campo de responsável + filtro por pessoa. Pipeline por vendedor esconde o funil da empresa |
| Por origem (Meta Ads × Google × indicação) | **[Não]** | Campos nativos de origem do Card (sem tag de origem) |
| Por produto, com o mesmo processo | **[Não]** | Campo `produto_oferta`; relatório filtra por produto dentro da mesma pipeline |
| Por forma de pagamento (Pix × boleto × cartão) | **[Não]** | Campo de forma de pagamento; a etapa é *Pagamento pendente* para todos |
| Por urgência / prioridade | **[Não]** | Campo de prioridade, para ordenar a fila dentro da mesma pipeline |
| Por região, com o mesmo processo | **[Não]** | Campo de região/UF + responsável regional. Só vira pipeline se time, etapas e prazos forem outros |
| Webinar da semana | **[Não, campanha/evento]** | Tag `evento_webinar-AAAA-MM-DD` + eventos (inscreveu, assistiu, clicou); card na pipeline normal |
| Recuperação de carrinho no low ticket | **[Em geral, não]** | É etapa/processo que já existe no modelo low ticket (*Em recuperação*). Pipeline própria só se houver time e processo realmente outros |
| Onboarding / entrega | **[Sim]** | Processo não comercial separado: outro dono (CS), outro ritmo, ganho = ativação. O ganho da venda cria o card lá |
| Suporte | **[Sim]** | Processo próprio (triagem, resolução, prazo de resposta), não é venda e não deve poluir a conversão comercial |
| Renovação com time e ciclo próprios | **[Pode ser]** | Se há equipe de renovação/CS, calendário próprio e definição de ganho própria, passa no teste das 6 coisas |
| High ticket com aplicação × low ticket no checkout | **[Sim]** | Processos opostos: seleção e call com closer × automação e minutos. São os modelos 1 e 3 do capítulo 10 |
| Backend / ascensão da base | **[Sim]** | Público é cliente, elegibilidade é segmento, conversa é outra, modelo 4 do capítulo 10 |
| Parceria / afiliado com aprovação própria | **[Pode ser]** | Se há portão de aprovação, dono de parcerias e ciclo próprio, é processo; se é só origem da venda, é campo de origem |
| Enterprise (jurídico/compras) × SMB | **[Pode ser]** | Jurídico, compras e ciclo longo mudam etapas, prazos e campos, costuma passar no teste das 6 coisas |

### 5 · Arquitetura de referência: 4 a 6 pipelines costumam bastar

Para uma operação de negócios digitais, este desenho cobre quase tudo (é referência, não regra rígida, o teste das 6 coisas manda):

**1 · Low ticket** (checkout e recuperação) → **2 · Inside sales WhatsApp** (low/mid com vendedor) → **3 · High ticket** (aplicação + call (mentoria entra aqui se o processo for o mesmo)) → **4 · Backend / ascensão** (venda para a base) → **5 · Onboarding / entrega** (ativação, não venda) → **6 · Renovação / CS** (opcional, se houver time e ciclo próprios)

Produtos e campanhas entram **dentro** dessas pipelines como campo e tag: dez produtos low ticket continuam sendo a pipeline 1; doze campanhas no ano continuam sendo tags e segmentos, não doze pipelines. Se a sua operação tem 15 pipelines, provavelmente 9 delas são campanhas, produtos e vendedores tratados como pipeline.

### Sinais de pipeline demais

- Pipeline **sem dono** e sem reunião de revisão
- **Poucos cards por mês**: não dá nem para calcular conversão
- Etapas **iguais às da pipeline vizinha**
- Card precisando **“pular” de pipeline** para continuar a mesma venda
- Relatório daquela pipeline que **ninguém abre**
- Vendedor **sem saber onde criar o card**: e criando no lugar errado
- Pipeline que só existiu durante uma campanha e ficou esquecida com cards dentro

### Governança das pipelines

- Toda pipeline tem **dono, objetivo e critério de entrada** escritos.
- **Volume mínimo para existir:** abaixo dele, vira filtro/campo na pipeline do processo.
- **Revisão trimestral:** pipeline sem dono, sem volume ou com etapas duplicadas é fundida ou arquivada (arquivar, não deletar, o histórico fica).
- Criar pipeline nova exige **passar no teste das 6 coisas** (pelo menos 3 mudam) e **aprovação do dono da estrutura**: não é decisão de cada vendedor ou de cada campanha.
- Nome no padrão `[Área] Processo`, ex.: *Vendas | High ticket, Aplicação + call*, *CS | Onboarding*. Recorte (produto, campanha, vendedor) só entra no nome se o recorte **for** o processo.

### 6 · Anti-padrões de multiplicação de pipelines (o que não fazer e a boa prática)

> **Regra de ouro:** só crie uma pipeline nova quando muda o **processo**, ou seja, as etapas reais e os critérios de passagem. Nunca crie pipeline nova só porque mudou a **campanha**, a **origem**, o **vendedor/closer** ou o **canal**. Criar várias pipelines de vendas para o mesmo produto deixa difícil ter um bom modelo de dados e analisar a performance do funil.

| Erro comum | Por que quebra dados e relatórios | Boa prática na WorkSales |
| --- | --- | --- |
| **Erro 1:** pipeline separada de “Reativação de Base” | A mesma venda passa a ser contada em funis diferentes. A conversão entre etapas e o ciclo de vendas ficam divididos, e não dá para comparar quem voltou pela reativação com quem entrou por outros caminhos. | Reativação é uma **campanha no Flow Builder** (sequência de WhatsApp, e-mail etc.). Só quando o lead responde ou levanta a mão o fluxo cria um **novo Card na pipeline comercial principal**, com campo de origem/campanha e UTM marcando “Reativação de Base”. O card antigo, perdido, fica preservado como histórico. |
| **Erro 2:** uma pipeline por campanha ou lançamento para o mesmo produto | Fragmenta o funil e impede comparar, no mesmo relatório, taxa de conversão, ticket médio e motivos de perda entre campanhas. Cada campanha vira uma pipeline que nasce para ser abandonada. | Mesma pipeline comercial, com diferenciação por **origem / campanha / UTM do Card**, e tags de campanha quando ajudar a filtrar ou disparar automação. |
| **Erro 3:** uma pipeline por closer ou vendedor (ex.: “Pipeline do João” ou “Campanha X do Closer Y”) | Destrói a visão gerencial consolidada: o gestor precisa somar relatórios na mão, e a comparação entre closers fica injusta porque cada um opera num desenho separado. | Todos os closers operam na **mesma pipeline**, com o **Responsável (owner)** no Card. Uma regra de roteamento no Flow Builder atribui aquela campanha ao closer específico, e o Kanban e os relatórios são filtrados por responsável. |

Nos três casos, a campanha pode até ser separada para um closer específico, mas ela continua sendo campanha: entra no Flow Builder, gera cards na pipeline comercial e fica marcada no card por campanha e responsável. O resultado sai filtrando, não somando pipelines.

> **Resumo para colar na parede:** pipeline é processo, não campanha. Uma por processo de venda; produto é campo, campanha é segmento + tag + eventos, vendedor é responsável, origem é campo, mês é data. Pipeline nova só quando o processo é outro, pelo menos 3 das 6 coisas mudando, com volume para gerir.

Pipeline comercial também não deve receber lead frio ainda em aquecimento: no pré-pipeline só existe contato, e o card nasce no gatilho de qualificação (veja [capítulo 18](#automacoes)). E coluna não é lifecycle: várias colunas podem ficar no mesmo `journey_stage` (veja [capítulo 7](#ciclo)).

<a id="handoffs"></a>

### Passagens de bastão (Handoffs): SDR → Closer e Closer → CS / Onboarding

As duas passagens parecem iguais, mas seguem regras opostas. **SDR → Closer acontece dentro da mesma pipeline comercial. Closer → CS / Onboarding acontece entre duas pipelines separadas.**

| Passagem | Onde acontece | Errado | Certo |
| --- | --- | --- | --- |
| **1 · SDR → Closer** | Dentro da **mesma pipeline comercial** | Criar uma “Pipeline de SDR” separada da “Pipeline de Closer”, o que quebra a medição de conversão ponta a ponta e fragmenta o ciclo comercial. Ou passar o lead sem o contexto preenchido. | Mesma pipeline: o Card segue andando e só muda o responsável, de pré-venda para vendas, com os campos obrigatórios de qualificação e contexto preenchidos antes de entregar ao closer. |
| **2 · Closer → CS / Onboarding** | Entre **duas pipelines separadas** | Colocar colunas de “Onboarding”, “Implantação” ou “CS” dentro da pipeline comercial de vendas. Vira um bolo doido: infla o ciclo de vendas, mistura comissão e forecast de vendas com entrega de pós-venda e atrasa o marco de Ganho. | A venda encerra o Card comercial em **Ganho** na pipeline de Vendas, e uma automação cria um **novo Card** na pipeline separada de Onboarding / CS. |

#### Passagem 1 · SDR → Closer (dentro da mesma pipeline)

- **[FATO] Passagem nativa na WorkSales, pelo MCP:** `crm_distribution_pipeline_save` define o time que recebe os leads novos e a passagem para outro time: `none` (o time da entrada atende do começo ao fim), `meeting` (passa ao agendar uma reunião) ou `stage` (passa ao chegar na etapa de passagem). O time que recebe pode ser o mesmo da entrada, quando o mesmo time tem pré-venda e vendas. Os papéis do time são `pre_sales` e `sales`, então a passagem transfere a responsabilidade da pré-venda para vendas.
- **Contexto obrigatório:** antes de entregar o Card ao closer, os campos de qualificação e contexto (fit, dor, orçamento, decisor, resumo da conversa) precisam estar preenchidos. Card passado sem contexto volta para o SDR.
- **Dono na reentrada:** se o lead já tem dono e volta por novo formulário ou campanha, vale a regra definida antes da virada (capítulo 15, ponto cego 4).

#### Passagem 2 · Closer → CS / Onboarding (entre pipelines separadas)

- A venda encerra o Card comercial em **Ganho** na pipeline de Vendas, travando data de fechamento, valor, comissão e ciclo comercial.
- Uma automação cria automaticamente um **novo Card** na **pipeline separada de Onboarding / CS**, atribuído ao time de pós-venda.
- O novo Card leva o Contato, o produto comprado e o resumo do que foi prometido na call.
- É o mesmo princípio do capítulo 3, “Não arraste o card para outra pipeline”: processo novo, Card novo. O desenho de referência está no Blueprint 2 · Onboarding / CS do [Mapa de arquitetura](#mapa).
- **[FATO]** Na distribuição da WorkSales, `crm_distribution_pipeline_save` aceita um time de pós-venda opcional por pipeline (`post_sale_team_name`).

<a id="antipadroes"></a>
