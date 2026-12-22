> **Neste arquivo:** **[Contato]** É da pessoa · **[Card]** É desta instância do processo · Campo de card não é só dado de venda · Teste da segunda aplicação (formulários de qualificação) · Fit (Contato) × Temperatura / Intenção (Card) · Exemplo: formulário de aplicação / qualificação, pergunta a pergunta · Erros clássicos (e o estrago que fazem) · Tipo de campo certo para cada uso

## 08 · Campo de contato × campo de card

**Status: Existe hoje**. [FATO] verificado no MCP v1.5.0: a WorkSales já tem nativamente campos personalizados de Contato e de Card, inclusive no MCP (`crm_custom_field_create` aceita `entity_type: "contact"` e `"deal"`, com 10 tipos e pastas). Uma conta pode ter só campos de card criados: isso é o retrato daquela conta, não uma limitação do produto.

O erro mais caro de análise de dados: criar o campo na entidade errada. No Pipedrive, todo campo personalizado pertence a uma entidade (deal, pessoa, organização, atividade…); no HubSpot, propriedades de contato e de deal são objetos separados. A regra é a mesma em qualquer CRM:

> **Na prática:** Pergunte: “se essa pessoa comprar outro produto amanhã, essa resposta continua a mesma?” Se sim, é **campo do contato**. Se não, é **campo do card**. Guardar no lugar errado faz uma oportunidade sobrescrever a outra.

> **Teste decisivo:** “Se esta pessoa comprar outro produto amanhã, este valor continua o mesmo?” **Sim** → campo de **contato** (é da pessoa, reutilizável). **Não** → campo de **card** (é desta instância do processo: esta negociação, este chamado, esta implantação, esta peça). Se é da empresa/negócio dela, é campo de **empresa**, quando existir.

### **[Contato]** É da pessoa

- Nome, telefone, e-mail, cidade/UF
- CPF/CNPJ
- Empresa
- Profissão/cargo, nicho, Instagram
- Faturamento atual/faixa *(com data de atualização)*
- Tamanho da equipe
- Origem original / primeiro toque
- Consentimento / opt-in
- Cliente desde, LTV total (calculado)
- Ciclo de vida (`ciclo_vida`) + datas de entrada por estágio, derivados de marcos (capítulo 7)
- Produtos já comprados (derivado de pedidos/tags)
- Perfil / nível de consciência

### **[Card]** É desta instância do processo

- Produto/oferta desta negociação
- Valor proposto, valor fechado, desconto
- Forma de pagamento pretendida
- Origem/campanha deste card (UTMs da entrada)
- Data prevista de fechamento, etapa, responsável
- Motivo de perda, objeção principal desta negociação
- Resultado e data da call
- Respostas e score da aplicação *desta* aplicação
- Link de checkout gerado, ID da transação/pedido
- Status do pagamento *desta* compra

### Campo de card não é só dado de venda

O **Card** é um objeto universal: representa **uma instância do processo daquele pipeline**. Por isso, o campo de card guarda o que vale para aquela instância, seja ela uma negociação, um chamado, uma implantação ou uma peça de conteúdo. O **campo de contato** continua sendo tudo o que pertence à pessoa e acompanha ela em todos os pipelines: cargo, empresa, CPF/CNPJ, origem inicial, perfil.

| Contexto do pipeline | O que o card representa | Exemplos de campo de card | Continua no contato |
| --- | --- | --- | --- |
| **Vendas** (negociação) | Uma negociação | Valor, produto de interesse, resultado da última call, motivo de perda | Cargo, empresa, CPF/CNPJ, origem inicial, perfil |
| **Atendimento / Suporte** (ticket, chamado) | Um chamado | Categoria do problema, urgência, número do pedido, motivo de encerramento | Cargo, empresa, CPF/CNPJ, origem inicial, perfil |
| **Onboarding / CS** (implantação, ciclo) | Uma implantação | Data de kickoff, plano contratado, marco entregue, status do setup | Cargo, empresa, CPF/CNPJ, origem inicial, perfil |
| **Produção / Conteúdo** (entrega, peça) | Uma peça | Formato, canal, prazo de publicação, link do rascunho, responsável pela aprovação | Cargo, empresa, CPF/CNPJ, origem inicial, perfil |

O teste continua o mesmo em qualquer contexto: “se esta pessoa abrir outro card em outro pipeline amanhã, este valor continua o mesmo?” Se sim, é campo do contato. Se não, é campo do card.

### Teste da segunda aplicação (formulários de qualificação)

> **Um formulário de qualificação bem modelado alimenta os dois objetos ao mesmo tempo.** Ele não grava tudo só no card. A pergunta certa é: “se esta pessoa aplicar de novo amanhã, em outro funil, esta resposta deveria continuar valendo?”
>
> **Teste da segunda aplicação:** se a resposta continua valendo e serve para segmentar a base inteira, grava ou atualiza o **Contato**. Se a resposta é daquela tentativa e pode mudar na próxima aplicação, grava no **Card** daquela aplicação.

| Resposta do formulário | Onde grava | Por quê |
| --- | --- | --- |
| Cargo, empresa, nicho, tamanho do time | **Contato** (perfil / ICP) | Descreve a pessoa ou a empresa dela e continua valendo em outros funis |
| **Faturamento atual** | **Contato**, com data de atualização | Permite segmentar a base inteira (ex.: quem fatura acima de R$ 100 mil) e é herdado quando a pessoa entra num novo funil |
| Dor declarada agora, urgência | **Card** desta aplicação | É o contexto daquela tentativa e pode mudar na próxima |
| Produto de interesse, score da aplicação | **Card** desta aplicação | Cada aplicação tem seu interesse e sua nota; a nova não deve apagar a anterior |
| **Orçamento / capacidade de investimento para aquele projeto** | **Card** desta aplicação | É quanto a pessoa pode investir naquela compra específica, diferente do faturamento atual da empresa |

Resumo: **faturamento atual da empresa é campo do Contato; orçamento ou capacidade de investimento para aquela compra é campo do Card.** Se precisar preservar o faturamento que a pessoa tinha na data de uma aplicação antiga, o próprio registro da resposta do formulário (evento) guarda esse retrato do momento, sem alterar o valor atual do contato.

### Fit (Contato) × Temperatura / Intenção (Card)

**Regra prática:** a **temperatura de compra (Quente / Morno / Frio)** mora no **Card**, não no Contato. Ela mede a intenção da pessoa em relação a uma oferta específica, naquele momento. A mesma pessoa pode estar quente para uma oferta (ex.: imersão) e fria para outra (ex.: mentoria high ticket), ou esfriar em um card perdido e voltar quente meses depois, em um card novo.

No **Contato** mora o **Fit / perfil (ICP)**, ou seja, quem a pessoa é: cargo, nicho, faturamento atual, tamanho do time. Também fica no contato o **engajamento geral com a marca** (abre e-mails, participa de eventos, interage nas redes), que não depende de uma oferta específica.

| Sinal | Onde mora | Exemplo |
| --- | --- | --- |
| Fit / perfil (ICP) | **Contato** | Cargo, nicho, faturamento atual, tamanho do time |
| Engajamento geral com a marca | **Contato** | Abre e-mails, participa de eventos, interage nas redes |
| Temperatura / intenção de compra | **Card** | Quente para a imersão e fria para a mentoria ao mesmo tempo; fria no card perdido e quente no card novo meses depois |

### Exemplo: formulário de aplicação / qualificação, pergunta a pergunta

| Pergunta do formulário | Onde grava | Tipo de campo |
| --- | --- | --- |
| Nome, e-mail, WhatsApp, Instagram | **Contato** | Padrão |
| Cargo / papel na empresa, nicho, tamanho do time, faturamento mensal atual | **Contato** | Personalizado (perfil / ICP) |
| Principal dor hoje, urgência (“para quando quer resolver”), orçamento disponível para este projeto, temperatura / nível de intenção, score desta aplicação | **Card** | Personalizado (contexto desta negociação) |
| Origem / UTM inicial | **Contato** | Primeira origem, não sobrescrever |
| UTM da conversão | **Card** | Qual campanha gerou esta aplicação |

Sobre origem e tags: não duplique origem/UTM em tag, e não sobrescreva a origem que abriu o card quando a pessoa volta por outro canal. Veja o caso real de atribuição no [capítulo 9](#tags).

Assim, o mesmo envio do formulário atualiza o perfil da pessoa no contato e registra o contexto daquela aplicação no card, sem misturar fit com intenção.

Antes da pipeline, no pré-pipeline do Flow Builder, ainda não existe card: engajamento e checkpoint ficam no contato, e o card só nasce no gatilho de qualificação. Veja [Pré-Pipeline × Pipeline no capítulo 18](#automacoes).

### Erros clássicos (e o estrago que fazem)

| Erro | Estrago | Correção |
| --- | --- | --- |
| “Valor da proposta” no contato | A 2ª negociação sobrescreve a 1ª; histórico e forecast quebram | Valor é sempre campo do card |
| “Faturamento” só no card | Não segmenta a base nem alimenta ascensão/backend | Faturamento no contato (com data); snapshot no card se precisar da foto da época |
| UTM só no contato | Perde a atribuição por oportunidade | Primeiro toque no contato **e** toque da oportunidade no card |
| “Produto de interesse” único no contato | Interesse novo apaga o anterior | Um card por interesse, ou tag/campo multi-select |
| Motivo de perda em texto livre | Impossível agrupar: “caro”, “preço”, “sem grana”… | Lista fechada + campo de detalhe |

### Tipo de campo certo para cada uso

#### Lista fechada

Para tudo que vai ser **reportado ou agrupado**: motivo de perda, objeção, forma de pagamento, faixa de faturamento. Texto livre só para detalhe.

#### Número / moeda

Para **somar e tirar média**: valor proposto, score, qtd. de no-shows, tentativas de contato.

#### Data / sim-não / multi

Data para **SLA e vencimento**; sim/não para fato binário; multi-select quando há vários valores com governança de opções (melhor que tag solta).

> **Todo campo precisa de:** dono, definição escrita, quando preencher, em qual estágio vira obrigatório e em qual relatório entra. **Campo que ninguém usa em filtro, relatório ou automação não deve existir.** Campos obrigatórios por estágio (HubSpot: propriedades condicionais; Pipedrive: required fields que bloqueiam mover o deal) são a forma de garantir qualidade sem depender de boa vontade.

<a id="tags"></a>
