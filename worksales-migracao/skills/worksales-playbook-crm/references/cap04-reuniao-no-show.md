## 04 · O caso fatídico: reunião, no-show e reagendamento

**Status: Existe diferente hoje**. Tarefas, notas e campos de card existem hoje. O evento call_no_show usa o contorno do cap. 6 (atividade padronizada + campo resultado_ultima_call + contador qtd_no_shows).

No-show e reagendamento **podem se repetir** e **não avançam** a oportunidade. Logo, não são progresso, e o que não é progresso não é coluna. São eventos, com campo de resultado e tarefa de recuperação.

> **Em resumo:** Faltar à reunião não faz o card avançar nem voltar. O no-show é um **evento**, gera uma **tarefa** de remarcação e soma 1 no contador de faltas. O card só avança de etapa quando a pessoa comparece e é qualificada.

### **[Errado]** Desfecho da reunião como coluna

| Reunião agendada | No-show | Reagendou | Compareceu |

| --- | --- | --- | --- |

| Maria (call amanhã 10h) | João (faltou 2×… e agora?) | Maria (voltou pra trás?) | Ana (e depois? qualificada?) |

Problemas: o card anda para frente e para trás, a “conversão entre colunas” vira ficção, quem falta duas vezes não tem lugar, e “compareceu” não diz se a pessoa qualificou, que é o que importa comercialmente.

### **[Certo]** Uma coluna de marco + atividade + campo + tarefa

| Em triagem | Call agendada | Qualificado / Proposta | Negociação |

| --- | --- | --- | --- |

| Pedro (aplicação recebida) | Maria (resultado: reagendou · no-shows: 1)<br>João (resultado: no-show · no-shows: 2) | Ana (compareceu e qualificou) | Lucas (proposta em análise) |

| Elemento | Onde mora | Como funciona |
| --- | --- | --- |
| A reunião em si | Atividade agendada no card | Data, hora, responsável, link. Remarcou? Nova atividade, o histórico fica. |
| Desfecho da última call | Campo do card (lista fechada) | `resultado_ultima_call`: compareceu / no-show / reagendou / cancelou |
| Repetição de faltas | Campo numérico do card | `qtd_no_shows`, permite regra: 2 faltas → perda ou nutrição, com motivo |
| Recuperação | Tarefa automática | No-show dispara tarefa de remarcação em até X horas + mensagem |
| Compareceu e qualificou | Avança de coluna | Só agora há progresso comercial: vai para Qualificado/Proposta |
| Taxa de comparecimento | Métrica de atividades | Calls realizadas ÷ calls agendadas, nunca “conversão entre colunas” |

> **“Call agendada” pode ser coluna?** Pode, depende do funil:
>
> - **High ticket com closer:** sim, recomendado. Agendar a call é o marco de conversão do funil de aplicação; o card espera ali até a call acontecer.
> - **Venda consultiva longa / inside sales:** geralmente não. A coluna é o marco comercial (*Em qualificação/diagnóstico*) e a reunião é só uma atividade dentro dela.
> - **Critério de escolha:** se “agendou” muda a probabilidade de ganho e o dono do próximo passo, é coluna. Se é só um compromisso na agenda, é atividade.

<a id="whatsapp"></a>
