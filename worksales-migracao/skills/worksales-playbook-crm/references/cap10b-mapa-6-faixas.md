## Mapa de arquitetura de pipeline (framework em 6 faixas)

**Status: Proposta + contorno hoje**. É um desenho de referência para planejar a pipeline. Etapas, tarefas, campos, tags e automações existem hoje; evento registrado como histórico e ciclo de vida no contato seguem os contornos dos capítulos 6 e 7.

Um único desenho para ver, coluna a coluna, onde cada objeto mora. As **etapas do pipeline** são as colunas. As **6 faixas horizontais** mostram, em cada etapa, a jornada do contato, o critério de saída, os eventos, as tarefas, os campos e as tags com automações. Lendo de cima para baixo, fica claro que jornada não é etapa, evento não é etapa e tarefa não é etapa.

> **Na prática:** antes de montar uma pipeline, preencha este mapa. Cada coluna recebe o ciclo de vida resultante, o critério de saída do card, os eventos que podem acontecer ali, a próxima tarefa com dono e prazo, os campos que precisam estar preenchidos e as tags e automações que disparam. Se um item da faixa de eventos, tarefas, campos ou tags estiver virando coluna, o desenho está errado.

1 · Jornada do Contato · 2 · Etapa do Pipeline · 3 · Eventos · 4 · Tarefas · 5 · Campos · 6 · Tags & Automações

### Blueprint 1 · High Ticket (aplicação + call)

Pipeline de vendas. O card aqui representa uma negociação. O desfecho da call (compareceu, no-show, reagendou) aparece como evento, campo e tarefa, nunca como coluna (capítulo 4).

| Camada | Aplicação recebida | Em triagem | Call agendada | Proposta / Negociação | Ganho / Perdido |
| --- | --- | --- | --- | --- | --- |
| 1 · Jornada do Contato (ciclo de vida: nível da pessoa, só avança) | MQL, se a aplicação aprova no score; senão Lead | MQL | SQL: vendas aceitou e qualificou (aqui, com a call marcada com o closer) | Oportunidade: negociação comercial ativa | Ganho: Cliente. Perdido: mantém o estágio já atingido |
| 2 · Etapa do Pipeline (onde o Card anda + critério de saída) | Card criado pelo formulário. **Sai quando:** a triagem é concluída (aprovado ou desqualificado) | Aplicação em análise ou pré-qualificação. **Sai quando:** aprovado para a call ou desqualificado com motivo | Call marcada com o closer, data e hora confirmadas. **Sai quando:** a call é realizada ou as remarcações se esgotam. No-show não tira o card daqui | Preço e condições apresentados. **Sai quando:** aceite final, recusa ou perda com motivo | Desfecho do card. **Ganho:** pago. **Perdido:** recusou, desqualificado ou faltas sem remarcação, sempre com motivo de perda |
| 3 · Eventos (o que já aconteceu, com data) | `form_enviado`, `whatsapp_aberto` | `triagem_concluida`, `call_agendada` | `call_no_show`, `call_reagendada`, `call_realizada` | `proposta_enviada`, `link_pagamento_gerado` | `pagamento_aprovado` ou `perda_registrada` |
| 4 · Tarefas (próximo passo com dono e prazo) | SDR: analisar a aplicação em até 4h úteis | SDR: contato de qualificação se faltar dado; agendar a call | Closer: confirmar na véspera. Se houver no-show: tarefa de remarcação | Closer: follow-up da proposta em 24h e 48h | Ganho: handoff para o onboarding. Perdido: entrada na nutrição |
| 5 · Campos atualizados (Contato vs Card) | **Contato:** cargo, empresa, origem inicial. **Card:** score e respostas desta aplicação | **Contato:** perfil de decisor. **Card:** critérios de fit, produto de interesse | **Card:** `data_call`, `resultado_ultima_call`, `qtd_no_shows` | **Card:** valor proposto, condições, data prevista de fechamento, objeção principal | **Card:** valor fechado ou `motivo_perda` |
| 6 · Tags & Automações ativas (agrupamento e reações automáticas) | Origem gravada nos campos nativos de origem do card (sem tag `origem_*`). Automação: cria o card e a tarefa de triagem | Tag `score_a/b/c`. Automação: distribui por score e envia o link de agenda | Automação: lembretes 24h e 1h antes; tarefa automática quando houver `call_no_show` | Tag `proposta_ativa`. Automação: alerta o closer se ficar 48h sem resposta | Ganho: tags `cliente_prd` e `goal_prd_comprou` e criação automática do card no pipeline de Onboarding |

### Blueprint 2 · Onboarding / CS

Pipeline fora de vendas. Aqui o **card** não é uma negociação: é a implantação de um cliente. Por isso o objeto se chama card, e não oportunidade. O ciclo de vida fica em Cliente do começo ao fim; o que muda é a etapa do card e o status do cliente.

| Camada | Boas-vindas | Setup & Acesso | 1º Valor Entregue | Acompanhamento | Concluído / Risco |
| --- | --- | --- | --- | --- | --- |
| 1 · Jornada do Contato (ciclo de vida comercial) | Cliente | Cliente | Cliente | Cliente | Cliente. Ativação, risco e churn são status do cliente (CS), não estágios novos do ciclo de vida |
| 2 · Etapa do Pipeline (onde o Card anda + critério de saída) | Card criado a partir do ganho da venda. **Sai quando:** acesso liberado e boas-vindas enviadas, com primeiro acesso ou kickoff feito | Cliente fazendo a configuração inicial. **Sai quando:** setup concluído e acesso em uso | Cliente usando a entrega. **Sai quando:** o primeiro marco de valor é atingido e registrado | CS acompanha uso e resultado. **Sai quando:** ciclo de onboarding encerrado, ou sinal de risco com plano de resgate | Desfecho do card. **Concluído:** onboarding encerrado com sucesso. **Risco:** card no processo de resgate, com dono próprio |
| 3 · Eventos (o que já aconteceu, com data) | `acesso_liberado`, `boas_vindas_enviada`, `primeiro_acesso` | `kickoff_realizado`, `setup_concluido` | `marco_valor_atingido` | `check_in_realizado`, `inatividade_detectada` | `onboarding_concluido`, `risco_sinalizado`, `risco_revertido` |
| 4 · Tarefas (próximo passo com dono e prazo) | CS: confirmar o primeiro acesso em até 48h; agendar o kickoff | CS/implantação: conduzir o kickoff em até 7 dias da compra | CS: revisar o checklist de ativação; acompanhamento semanal | CS: check-in periódico; se houver inatividade, tarefa de contato | Concluído: coletar depoimento/NPS. Risco: plano de resgate com prazo |
| 5 · Campos atualizados (Contato vs Card) | **Contato:** empresa, responsável pelo projeto. **Card:** plano contratado, pedido de origem, data do primeiro acesso | **Card:** data de kickoff, status do setup, objetivo do cliente | **Card:** marco entregue, data do marco | **Card:** status do cliente (ativo, em risco), data do último contato | **Card:** status final; motivo, se houver churn |
| 6 · Tags & Automações ativas (agrupamento e reações automáticas) | Automação: libera o acesso e envia as boas-vindas; lembrete se não acessar | Automação: lembrete de kickoff; tarefa do CS | Tag cumulativa `goal_prd_atingiu_primeiro_valor`. Automação: registra o marco e avisa o CS | Campo `status_cliente` = `em_risco` quando houver inatividade. Automação: alerta de inatividade | Concluído: campo `status_cliente` = `ativo`, tag cumulativa `goal_prd_completou_onboarding` e entrada na rotina de CS/ascensão. Risco: tarefa de resgate |

### Blueprint 3 · Jornada de Mentoria / Sucesso do Aluno

Pipeline de acompanhamento depois de Vendas e Onboarding. Aqui o **card** é a matrícula do aluno naquela turma. As colunas são marcos de evolução do aluno, não períodos de tempo.

> **Anti-padrão clássico:** nunca usar “Mês 1, Mês 2, Mês 3” como colunas. Tempo não é progresso: o aluno pode estar no mês 3 e ainda não ter tido o primeiro resultado. As colunas são marcos de evolução. Queda de engajamento e risco de churn entram por **campo de health score + campo de status do cliente + tarefa de resgate**, para o CS agir antes da renovação, sem criar coluna de risco.

| Camada | Diagnóstico & Plano | Em Execução | 1º Resultado Validado | Consolidação | Pronto p/ Renovação |
| --- | --- | --- | --- | --- | --- |
| 1 · Jornada do Contato (ciclo de vida comercial) | Cliente | Cliente | Cliente | Cliente | Cliente. Evolução, engajamento e risco são da jornada do aluno, não novos estágios do ciclo de vida |
| 2 · Etapa do Pipeline (onde o Card anda + critério de saída) | Card da matrícula criado após o onboarding. **Sai quando:** diagnóstico feito e plano de evolução acordado com o mentor | Aluno executando o plano. **Sai quando:** o primeiro resultado é apresentado e validado pelo mentor | Primeiro resultado validado. **Sai quando:** o aluno aplica o método de forma recorrente, com resultados repetidos | Resultados consistentes. **Sai quando:** objetivos do ciclo atingidos e conversa de continuidade preparada | Fim do ciclo se aproximando. **Sai quando:** renovação decidida; se renovar, abre card em Renovação & Upsell. Risco de churn não é coluna |
| 3 · Eventos (o que já aconteceu, com data) | `diagnostico_realizado`, `plano_definido` | `sessao_realizada`, `entrega_enviada`, `check_in_realizado` | `primeiro_resultado_validado` | `marco_consolidado`, `depoimento_coletado` | `conversa_renovacao_realizada`, `engajamento_caiu` |
| 4 · Tarefas (próximo passo com dono e prazo) | Mentor: conduzir o diagnóstico e montar o plano na primeira semana | Mentor: check-in periódico; revisar entregas do aluno | Mentor: validar o resultado e registrar o marco | CS: coletar depoimento; preparar a proposta de continuidade | CS: conversa de renovação antes do fim do ciclo; se health score cair, tarefa de resgate |
| 5 · Campos atualizados (Contato vs Card) | **Contato:** empresa, nicho, perfil. **Card:** turma, mentor, data de término do ciclo, objetivo do aluno | **Card:** marco atual, health score, data do último check-in | **Card:** resultado validado, data do resultado | **Card:** health score, marcos consolidados, depoimento (sim/não) | **Card:** data de término, intenção de renovação, health score |
| 6 · Tags & Automações ativas (agrupamento e reações automáticas) | Campo `turma` do card. Automação: cria o card da jornada ao concluir o onboarding | Automação: lembrete de check-in; alerta se passar do prazo sem check-in | Tag cumulativa `goal_prd_primeiro_resultado`. Automação: pede depoimento | Automação: atualiza o health score a partir dos check-ins | Campo `status_cliente` = `em_risco` quando o health score cai. Automação: alerta o CS e cria tarefa de resgate; abre card de renovação |

> **Como ler o mapa:** a faixa 1 é da pessoa e muda pouco; a faixa 2 é do card e muda a cada avanço verificável; as faixas 3 a 6 acontecem dentro da etapa, sem criar coluna nova. O mesmo formato serve para atendimento, suporte e produção de conteúdo: trocam as etapas e os campos do card, a estrutura das 6 faixas continua igual. E o mapa é desenhado por **processo**: campanha, origem, closer ou canal não ganham mapa nem pipeline próprios, ficam marcados no card (veja os anti-padrões de multiplicação de pipelines no [capítulo 11](#quantas)).

Na passagem do closer para o CS, a venda fecha o Card comercial em Ganho e um novo Card nasce na pipeline de Onboarding / CS (Blueprint de Onboarding / CS acima). Detalhe em [Passagens de bastão no capítulo 11](#handoffs).

<a id="catalogo"></a>
