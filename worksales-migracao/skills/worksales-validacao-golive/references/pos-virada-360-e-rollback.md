# Go/No-Go, Rollback e Pós-Virada 360 de Receita (v1.0)

## Rollback concreto obrigatório
1. Voltar a operar no CRM de origem (mantido acessível em leitura até a auditoria pós go-live).
2. Desfazer merges com a ação de desfazer do painel.
3. Corrigir ou remover registros específicos da carga usando o log e os `external_id`, sempre com aprovação explícita e nunca em massa.

## Pós-Virada 360 de Receita (Cap. 15, seção 9)
1. **Receita líquida x bruta:**
   - Webhooks de `reembolso`, `chargeback`, `assinatura_cancelada` e `parcela_atrasada` atualizam `status_cliente_prd` (`ativo`, `inadimplente`, `cancelado`, `reembolsado`) no Contato + registram evento. Tag cumulativa nunca é removida.
   - Inadimplência abre **Card novo** em `[Financeiro] Recuperação / Inadimplência`, sem reabrir Card comercial.
   - [FATO MCP] Card só tem `open`, `won`, `lost` (`crm_opportunity_list`); `crm_metrics_read` soma `won_amount`/`won_count`; `crm_hotmart_sales_read` separa reembolsos/chargebacks. Receita líquida nativa ainda não existe no produto: calcule a partir desses dados.
2. **Motor de renovação, expansão e LTV:**
   - Gatilho 60 a 90 dias antes do vencimento (ou marco/NPS alto no CS) abre **Card novo** em `[CS] Renovação & Upsell` levando produto atual, entregáveis e notas do CS. Nunca transformar pipeline de Onboarding/CS em pipeline de venda.
3. **Governança Semanas 1 a 4 e Sinal Verde de Desligamento:**
   - SLA de 1º atendimento por canal e time + ritual semanal (15 a 30 min): zerar Cards sem próxima tarefa, auditar Cards acima do SLA da etapa, revisar motivos de perda vazios/"outros", confirmar conversas na Inbox oficial.
   - **4 critérios do Sinal Verde (após 14 a 30 dias estáveis):** (1) 100% dos webhooks novos caindo na WorkSales sem perda; (2) templates e agentes validados; (3) histórico e backup exportados fora do CRM antigo; (4) time operando 100% na WorkSales.
