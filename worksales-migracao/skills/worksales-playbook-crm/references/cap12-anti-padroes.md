## 12 · Anti-padrões: errado → certo

**Status: Conceito universal · aplica hoje**. Todos os 18 anti-padrões podem ser auditados e corrigidos hoje na conta.

Os dezoito erros que mais aparecem em operação de negócios digitais, e onde cada um deveria morar.

> **Na prática:** Os erros mais comuns aparecem aqui, um por um: o jeito errado (quase sempre uma etapa a mais) e o objeto certo para guardar aquela informação. Se a sua pipeline tem alguma dessas etapas, você achou o problema.

| # | Errado (coluna) | Certo |
| --- | --- | --- |
| 1 | **✗ Errado:** Reunião agendada / No-show / Reagendou / Compareceu | **✓ Certo:** Uma coluna de marco (Call agendada ou Em qualificação) + atividade + campo resultado_ultima_call + contador de no-shows + tarefa de remarcação |
| 2 | **✗ Errado:** Sessão WhatsApp aberta / fechada | **✓ Certo:** Evento + campo sessao_expira_em / ultima_interacao + automação dentro da janela |
| 3 | **✗ Errado:** Contatado / Tentativa 1, 2, 3 | **✓ Certo:** Atividade por tentativa + contador tentativas_contato + tarefa da próxima tentativa |
| 4 | **✗ Errado:** Aguardando cliente | **✓ Certo:** Tarefa de follow-up com prazo + SLA da coluna atual (rotting) |
| 5 | **✗ Errado:** Follow-up / Ligar / Mandar proposta | **✓ Certo:** Tarefa com responsável e prazo, verbo nunca é coluna |
| 6 | **✗ Errado:** Meta Ads / Orgânico / Indicação | **✓ Certo:** Campos nativos de origem (primeiro toque no contato; origem do card), sem duplicar em tag |
| 7 | **✗ Errado:** Nome do vendedor / time | **✓ Certo:** Campo de responsável + filtro por responsável |
| 8 | **✗ Errado:** Urgente / Prioridade alta | **✓ Certo:** Campo de prioridade |
| 9 | **✗ Errado:** Perdido – preço / Perdido – sem resposta | **✓ Certo:** Coluna Perdido + campo motivo_perda (lista fechada + detalhe) |
| 10 | **✗ Errado:** Comprou produto X (na pipeline de vendas) | **✓ Certo:** Desfecho Ganho + tag comprou_ vinda do gateway + card de onboarding |
| 11 | **✗ Errado:** VIP | **✓ Certo:** Campo de perfil do contato (ex.: nivel_cliente = vip) + segmento |
| 12 | **✗ Errado:** Proposta enviada (sem critério) | **✓ Certo:** Coluna com critério verificável: proposta apresentada e confirmada + valor e data prevista obrigatórios |
| 13 | **✗ Errado:** Coluna “MQL” / “SQL” na pipeline de vendas | **✓ Certo:** Ciclo de vida é campo do contato derivado de marcos (capítulo 7); a coluna mostra o processo daquele card |
| 14 | **✗ Errado:** Ciclo de vida regredindo ao entrar em funil novo (Cliente volta a Lead) | **✓ Certo:** Lifecycle global guarda o maior marco e só avança; jornada do produto novo vive no card ou em campo jornada_ |
| 15 | **✗ Errado:** “Em pagamento” como estágio de ciclo de vida | **✓ Certo:** Pagamento pendente é coluna do card; contato vira Cliente só com pagamento confirmado |
| 16 | **✗ Errado:** Campo sobrescrito a cada ocorrência (ex.: data do boleto, resultado da call sem histórico) | **✓ Certo:** Evento append-only por ocorrência + campo-resumo derivado (último valor, contador, data da última vez) |
| 17 | **✗ Errado:** Pipeline por campanha (Reativação, Lançamento de janeiro, Black Friday) | **✓ Certo:** Campanha = segmento + tag/campo de campanha + eventos; quem demonstra interesse ganha card na pipeline comercial normal, já na etapa certa. Pipeline nova só para processo permanente (ex.: win-back com time próprio), capítulo 11. Nunca uma pipeline por lançamento; o funil do lançamento roda no Contato; só com recuperação humana, uma pipeline única e opcional para todos os lançamentos (capítulo 19), com cada edição em campaign_prd_* e campanha_ativa |
| 18 | **✗ Errado:** Pipeline por produto com processo idêntico (Curso X, Curso Y, Curso Z, todos no checkout) | **✓ Certo:** Uma pipeline por processo + campo produto_oferta no card; o relatório filtra por produto. Produto só ganha pipeline própria quando o caminho dele é outro (teste das 6 coisas, capítulo 11) |

<a id="metricas"></a>
