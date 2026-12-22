## 01 · Os sete objetos, e a pergunta que cada um responde

**Status: Existe diferente hoje**. Coluna, card, contato, campo de card, tag, tarefa e automação existem hoje. Evento (registro histórico) é proposta (cap. 6) e ciclo de vida hoje é journey_stage preso à coluna (cap. 7).

HubSpot, Salesforce e Pipedrive organizam o CRM do mesmo jeito por baixo: estágio, propriedade/campo, label/tag, atividade/evento e ciclo de vida são coisas diferentes. A Salesforce resume numa frase oficial: *“A stage is a business milestone. A task is a step you take to achieve the milestone”*, estágio é marco do negócio; tarefa é o passo que você dá para chegar nele (ex.: a call de descoberta é o marco; agendar é a tarefa).

> **Em resumo:** Cada informação do CRM tem um objeto próprio: a **etapa** mostra onde o card está; a **tag** indica a que grupos o contato ou o card pertence; o **campo** guarda o valor atual de um atributo; a **tarefa** define a próxima ação com dono e prazo; o **evento** registra o que já aconteceu; e o **ciclo de vida** indica o maior marco da pessoa com a empresa. São objetos diferentes, e misturá-los é o que bagunça o pipeline.

**[Coluna / estágio]**

“Em que ponto do processo este card está?”

Estado **único**, mutuamente exclusivo e ordenado. O card está em uma coluna só, nunca em duas.

- Critério de entrada e saída verificável
- Idealmente um marco/compromisso do comprador ou do processo, não esforço do vendedor
- Carrega probabilidade (em pipeline comercial) e SLA/rotting
- Ex.: *Qualificado · Proposta apresentada · Pagamento pendente*

**[Tag / label]**

“A que grupo ou segmento isto pertence?”

**Várias ao mesmo tempo**, sem ordem. Serve para segmentar, filtrar e disparar automação.

- Não representa progresso, ninguém “avança” de tag
- Ex.: `cliente_wpc`, `campaign_wpc_blackfriday_2026_inscrito`, `goal_mnt_agendou_call`
- No Pipedrive, label de contato descreve a relação geral com a pessoa; label de deal descreve aquela oportunidade

**[Campo personalizado]**

“Qual é o valor deste atributo?”

Dado **estruturado e tipado** para filtrar, somar, segmentar e obrigar preenchimento.

- Lista fechada, número/moeda, data, sim/não, multi-select
- Pertence a uma entidade: contato *ou* card (capítulo 8)
- Ex.: valor proposto, motivo de perda, faturamento, score da aplicação

**[Tarefa / atividade]**

“Qual é a próxima ação, de quem, para quando?”

**Verbo + responsável + prazo.** É o motor do pipeline (o Pipedrive chama de activity-based selling).

- Todo card aberto precisa de uma próxima tarefa, sem exceção
- Ex.: *Ligar para remarcar a call, Ana, hoje 16h*
- Tarefa vencida ou ausente = card apodrecendo (rotting)

**[Evento / histórico]**

“O que aconteceu, e quando?”

Timeline do que já ocorreu. **Registra-se, não vira coluna.**

- Entrou no funil, foi contatado, abriu sessão no WhatsApp
- No-show, reagendou, clicou no checkout, gerou boleto
- Cada ocorrência fica registrada, campo guarda só o resumo atual (capítulo 6)

**[Ciclo de vida / jornada]**

“Qual é o maior marco que esta pessoa já atingiu na relação com a empresa?”

Campo **ordenado do contato**: Lead → MQL → SQL → Oportunidade → Cliente. Não é coluna, não é tag.

- Derivado de marcos das pipelines: várias colunas apontam para o mesmo estágio
- Só avança; perder um card não faz o contato regredir
- É a base de segmentação e priorização da base inteira (capítulo 7)

**[Segmento & automação]**

“Quem atende a estes critérios?” / “O que acontece então?”

Segmento é uma **consulta salva** sobre tags, campos e estágio. Automação **reage** a mudanças.

- Segmento não guarda dado novo, ele lê os outros objetos
- Automação: mudou de coluna / ganhou tag / campo mudou → cria tarefa, tag ou mensagem

> **Um card = uma instância do processo daquele pipeline.** Em vendas, essa instância é uma negociação; em atendimento é um chamado; em onboarding é a implantação de um cliente; em produção de conteúdo é uma peça. A mesma pessoa pode ter vários cards ao mesmo tempo, um por processo, produto ou ciclo. É exatamente por isso que campo de card não pode morar no contato: o segundo card sobrescreve o primeiro. (Pipedrive e HubSpot modelam assim: contato é a pessoa; deal é a negociação.)

> **Card × Oportunidade na WorkSales:** o objeto genérico que anda no pipeline se chama **Card**, não “Oportunidade”, porque a WorkSales opera pipelines holísticos: vendas, atendimento, CS, onboarding e até produção de conteúdo. **Oportunidade** fica reservado ao estágio comercial do **ciclo de vida do contato**, quando existe negociação ativa (capítulo 7). **[FATO]** No MCP, ainda aparecem nomes legados como `crm_opportunity_*` e `entity_type: "deal"`, herança da fase inicial da software house, quando a plataforma era focada só em vendas. No guia, o objeto é sempre card.

<a id="teste"></a>
