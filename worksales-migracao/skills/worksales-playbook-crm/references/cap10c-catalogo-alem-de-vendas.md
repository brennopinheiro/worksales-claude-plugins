> **Neste arquivo:** 1 · [CS] Jornada de Mentoria / Entrega · 2 · [CS] Onboarding / Implantação · 3 · [Suporte] Atendimento / Tickets · 4 · [CS] Renovação & Upsell (Expansão) · 5 · [Financeiro] Recuperação / Inadimplência · 6 · [Marketing] Eventos / Imersões / Masterminds · 7 · [Parcerias] Parcerias & Indicações · 8 · [Marketing] Produção de Conteúdo · 9 · [RH] Recrutamento Comercial (SDR/Closer)

## Catálogo de Templates de Pipeline da Worksales (além de Vendas)

**Status: Proposta + contorno hoje**. Especificação pronta para virar template nativo. Pipelines, colunas, campos, tags, tarefas e automações existem hoje; evento como histórico segue o contorno do capítulo 6. Nada foi criado na plataforma.

A Worksales é uma plataforma de inteligência de vendas, mas o **Card** serve para qualquer processo. Este catálogo traz **9 pipelines holísticos** prontos para usar como template: cada um diz o que o card representa, as etapas com critério de saída, os campos do card, as tags e as automações-chave. A ideia é encurtar o setup e evitar que o cliente monte o processo torto logo na entrada.

> **Na prática:** escolha o template do processo, copie as etapas e os campos, e ajuste nomes e prazos. Em todos eles, as colunas são marcos verificáveis; tempo, responsável, risco e prioridade ficam em campo, tag ou tarefa.

| # | Template | O que o Card representa | Etapas |
| --- | --- | --- | --- |
| 1 | **[CS] Jornada de Mentoria / Entrega** | A matrícula do aluno naquela turma | Diagnóstico & Plano → Em Execução → 1º Resultado Validado → Consolidação → Pronto p/ Renovação |
| 2 | **[CS] Onboarding / Implantação** | A implantação de um cliente | Boas-vindas → Setup & Acesso → 1º Valor Entregue → Acompanhamento → Concluído / Risco |
| 3 | **[Suporte] Atendimento / Tickets** | Um chamado de atendimento | Novo → Em atendimento → Aguardando cliente / área → Resolvido → Encerrado |
| 4 | **[CS] Renovação & Upsell (Expansão)** | Um ciclo de renovação ou expansão de um cliente | Mapeado → QBR / Revisão de Valor → Proposta de Expansão → Negociação → Renovado / Churn |
| 5 | **[Financeiro] Recuperação / Inadimplência** | Uma fatura ou parcela em atraso | Vencido D+1 → Contato Ativo → Acordo / Novo Link → Regularizado / Cancelado |
| 6 | **[Marketing] Eventos / Imersões / Masterminds** | A participação do contato em uma edição do evento | Inscrito → Confirmado → Check-in Feito → Pós-evento / Oferta → Concluído |
| 7 | **[Parcerias] Parcerias & Indicações** | Um parceiro ou uma indicação ativa | Mapeado → Conversa Inicial → Acordo / Link Ativo → 1ª Indicação → Recorrente |
| 8 | **[Marketing] Produção de Conteúdo** | Uma peça de conteúdo | Pauta → Produção → Revisão / Aprovação → Agendado → Publicado |
| 9 | **[RH] Recrutamento Comercial (SDR/Closer)** | A candidatura de uma pessoa a uma vaga | Aplicou → Triagem → Entrevista → Roleplay → Proposta / Contratado |

### 1 · [CS] Jornada de Mentoria / Entrega

**O que o Card representa:** A matrícula do aluno naquela turma.

| Etapa | Critério de entrada | Critério de saída |
| --- | --- | --- |
| 1 · Diagnóstico & Plano | Card criado ao concluir o onboarding | Diagnóstico feito e plano de evolução acordado |
| 2 · Em Execução | Plano acordado e aluno executando | Primeiro resultado apresentado e validado pelo mentor |
| 3 · 1º Resultado Validado | Primeiro resultado validado pelo mentor | Método aplicado de forma recorrente, com resultados repetidos |
| 4 · Consolidação | Resultados consistentes | Objetivos do ciclo atingidos e conversa de continuidade preparada |
| 5 · Pronto p/ Renovação | Fim do ciclo se aproximando | Renovação decidida (renovado abre card em Renovação & Upsell; não renovado com motivo) |

- **Campos do card:** turma, mentor, data_termino_ciclo, objetivo_aluno, marco_atual, health_score, data_ultimo_checkin, intencao_renovacao
- **Tags:** goal_prd_primeiro_resultado (marco cumulativo). Turma vai em campo do card; risco de churn fica no health score e no campo status_cliente
- **Automações-chave:** Cria o card ao concluir o onboarding; lembrete de check-in; alerta quando o health score cai + tarefa de resgate; abre card de renovação perto do fim do ciclo
- **Cuidado:** Nunca usar “Mês 1, Mês 2, Mês 3” como colunas: tempo não é progresso.

### 2 · [CS] Onboarding / Implantação

**O que o Card representa:** A implantação de um cliente.

| Etapa | Critério de entrada | Critério de saída |
| --- | --- | --- |
| 1 · Boas-vindas | Pagamento confirmado; card criado a partir do ganho | Acesso liberado, boas-vindas enviadas e primeiro acesso ou kickoff feito |
| 2 · Setup & Acesso | Cliente fazendo a configuração inicial | Setup concluído e acesso em uso |
| 3 · 1º Valor Entregue | Cliente usando a entrega | Primeiro marco de valor atingido e registrado |
| 4 · Acompanhamento | CS acompanha uso e resultado | Ciclo de onboarding encerrado, ou sinal de risco com plano de resgate |
| 5 · Concluído / Risco | Desfecho do onboarding | Concluído: entra na rotina de CS ou na jornada de mentoria. Risco: resgate com dono e motivo |

- **Campos do card:** plano_contratado, pedido_origem, data_primeiro_acesso, data_kickoff, status_setup, marco_entregue, status_cliente
- **Tags:** goal_prd_atingiu_primeiro_valor, goal_prd_completou_onboarding (marcos cumulativos). Estado atual (ativo, em_risco) fica no campo status_cliente
- **Automações-chave:** Libera acesso e envia boas-vindas; lembrete se não acessar; alerta de inatividade; ao concluir, cria card na jornada de mentoria quando houver acompanhamento contínuo
- **Cuidado:** “Em risco” só vira coluna se houver processo de resgate com dono próprio.

### 3 · [Suporte] Atendimento / Tickets

**O que o Card representa:** Um chamado de atendimento.

| Etapa | Critério de entrada | Critério de saída |
| --- | --- | --- |
| 1 · Novo | Chamado aberto pelo cliente ou pela equipe | Chamado triado: categoria e urgência preenchidas |
| 2 · Em atendimento | Responsável assumiu o chamado | Solução enviada ao cliente ou dependência de outra área |
| 3 · Aguardando cliente / área | Solução depende de resposta do cliente ou de outra área | Resposta recebida (volta para Em atendimento) ou prazo esgotado |
| 4 · Resolvido | Solução entregue | Cliente confirma, ou prazo de confirmação termina |
| 5 · Encerrado | Chamado fechado | Motivo de encerramento preenchido |

- **Campos do card:** categoria_problema, urgencia, numero_pedido, canal_origem, motivo_encerramento, sla_primeira_resposta
- **Tags:** suporte_*, reaberto, sla_estourado
- **Automações-chave:** Distribui por categoria; alerta quando o SLA de primeira resposta estoura; pesquisa de satisfação ao encerrar; reabre o card se o cliente responder depois de resolvido
- **Cuidado:** “Aguardando cliente” pode ser tarefa com prazo em vez de coluna se o volume for baixo (capítulo 12).

### 4 · [CS] Renovação & Upsell (Expansão)

**O que o Card representa:** Um ciclo de renovação de um contrato.

| Etapa | Critério de entrada | Critério de saída |
| --- | --- | --- |
| 1 · Mapeado | Faltam 60 a 90 dias para o vencimento, ou o cliente atingiu um sinal de expansão; card criado | Revisão de valor agendada |
| 2 · QBR / Revisão de Valor | Reunião de revisão de valor realizada | Proposta de renovação ou expansão apresentada |
| 3 · Proposta de Expansão | Proposta apresentada | Cliente responde: aceite, objeção ou pedido de ajuste |
| 4 · Negociação | Ajustes de valor, prazo ou escopo em curso | Aceite final ou recusa |
| 5 · Renovado / Churn | Desfecho do ciclo | Renovado: novo ciclo registrado. Churn: motivo obrigatório |

- **Campos do card:** contrato_atual, data_vencimento, valor_atual, valor_proposto, tipo_renovacao (renovacao/upsell), motivo_churn
- **Tags:** goal_prd_renovou (marco cumulativo). Oferta de renovação/upsell vai no campo produto_oferta; risco de churn fica no health score
- **Automações-chave:** Cria o card 60 a 90 dias antes do vencimento; tarefa de preparar a revisão de valor; alerta se o health score estiver baixo
- **Cuidado:** Um card por ciclo de renovação, para manter o histórico de cada ciclo.

### 5 · [Financeiro] Recuperação / Inadimplência

**O que o Card representa:** Uma fatura ou parcela em atraso.

| Etapa | Critério de entrada | Critério de saída |
| --- | --- | --- |
| 1 · Vencido D+1 | Fatura venceu sem pagamento | Primeiro contato de cobrança feito |
| 2 · Contato Ativo | Cobrança em andamento | Cliente responde com pagamento, proposta de acordo ou recusa |
| 3 · Acordo / Novo Link | Acordo proposto ou novo link enviado | Pagamento confirmado, ou acordo descumprido |
| 4 · Regularizado / Cancelado | Desfecho da cobrança | Regularizado: pagamento confirmado. Cancelado: motivo registrado |

- **Campos do card:** valor_em_aberto, dias_atraso, forma_pagamento, link_renegociacao, data_vencimento, numero_parcela
- **Tags:** marcos cumulativos de evento, se quiser marcar o histórico (ex.: evento de inadimplência registrado). O estado atual não vai em tag.
- **Automações-chave:** Cria o card quando o gateway informa atraso; régua de lembretes; ao regularizar, atualiza o campo `status_cliente_prd` de `inadimplente` para `ativo`. O evento de inadimplência e o de regularização ficam no histórico, sem remover tags cumulativas (regra do capítulo 9: estado atual = campo)
- **Cuidado:** Não misturar com a pipeline de vendas: aqui o card é a cobrança, não a negociação.

### 6 · [Marketing] Eventos / Imersões / Masterminds

**O que o Card representa:** A participação do contato em uma edição do evento.

| Etapa | Critério de entrada | Critério de saída |
| --- | --- | --- |
| 1 · Inscrito | Inscrição ou compra do ingresso | Presença confirmada |
| 2 · Confirmado | Participação confirmada | Check-in feito no evento |
| 3 · Check-in Feito | Participante presente | Evento encerrado e follow-up iniciado |
| 4 · Pós-evento / Oferta | Follow-up ou oferta enviada | Interesse em próximo passo registrado, ou sem resposta após a cadência |
| 5 · Concluído | Participação encerrada | Quem demonstrou interesse ganha card na pipeline comercial |

- **Campos do card:** edicao_evento, tipo_ingresso, checkin_feito, interesse_proximo_passo
- **Tags:** campaign_prd_evento_* (inscrito, compareceu), topic_prd_mentoria
- **Automações-chave:** Confirmação e lembretes antes do evento; follow-up pós-evento; cria card comercial para quem demonstra interesse
- **Cuidado:** Cada edição é um valor de campo, não uma pipeline nova.

### 7 · [Parcerias] Parcerias & Indicações

**O que o Card representa:** Um parceiro ou uma indicação ativa.

| Etapa | Critério de entrada | Critério de saída |
| --- | --- | --- |
| 1 · Mapeado | Parceiro identificado | Primeira conversa agendada |
| 2 · Conversa Inicial | Conversa realizada | Acordo fechado e link ou cupom ativo |
| 3 · Acordo / Link Ativo | Link ou cupom de indicação ativo | Primeira indicação recebida |
| 4 · 1ª Indicação | Primeira indicação recebida | Novas indicações recorrentes |
| 5 · Recorrente | Parceiro indicando com recorrência | Parceria encerrada, com motivo |

- **Campos do card:** tipo_parceria, comissao, indicacoes_geradas, valor_convertido
- **Tags:** parceiro_*, indicacao
- **Automações-chave:** Registra a origem indicação nos leads indicados; tarefa de acompanhamento mensal do parceiro
- **Cuidado:** O lead indicado segue na pipeline comercial normal, com origem = indicação.

### 8 · [Marketing] Produção de Conteúdo

**O que o Card representa:** Uma peça de conteúdo.

| Etapa | Critério de entrada | Critério de saída |
| --- | --- | --- |
| 1 · Pauta | Ideia aprovada para produção | Briefing pronto |
| 2 · Produção | Briefing pronto e responsável definido | Rascunho entregue para revisão |
| 3 · Revisão / Aprovação | Rascunho entregue | Peça aprovada ou devolvida com ajustes |
| 4 · Agendado | Peça aprovada e data definida | Peça publicada |
| 5 · Publicado | Peça no ar | Métricas iniciais registradas |

- **Campos do card:** formato, canal, prazo_publicacao, link_rascunho, responsavel_aprovacao
- **Tags:** lm_prd_*, topic_prd_*, campaign_prd_*
- **Automações-chave:** Tarefa para o responsável pela aprovação quando o rascunho é entregue; alerta quando o prazo de publicação está perto
- **Cuidado:** Não há contato obrigatório: o card representa a peça, e o responsável fica no campo de responsável.

### 9 · [RH] Recrutamento Comercial (SDR/Closer)

**O que o Card representa:** A candidatura de uma pessoa a uma vaga.

| Etapa | Critério de entrada | Critério de saída |
| --- | --- | --- |
| 1 · Aplicou | Candidatura recebida | Triagem concluída |
| 2 · Triagem | Currículo e respostas avaliados | Aprovado para entrevista ou reprovado com motivo |
| 3 · Entrevista | Entrevista realizada | Aprovado para roleplay ou reprovado com motivo |
| 4 · Roleplay | Simulação de venda realizada | Nota do roleplay registrada e decisão tomada |
| 5 · Proposta / Contratado | Proposta enviada | Proposta aceita, recusada ou candidatura encerrada com motivo |

- **Campos do card:** vaga, pretensao_salarial, nota_roleplay, disponibilidade, motivo_reprovacao
- **Tags:** vaga_*, banco_talentos
- **Automações-chave:** Confirmação de candidatura; agendamento de entrevista; mensagem de retorno para reprovados
- **Cuidado:** Aqui o contato é o candidato, não um lead comercial.

**Arquivo CSV:** Templates de pipelines além de vendas (`templates-pipelines-alem-de-vendas-worksales-v5.csv`). Conteúdo completo no Anexo A.

<a id="quantas"></a>
