# Go/No-Go, Rollback e Pós-Virada 360 de Receita (v1.0)

## Rollback concreto obrigatório (base: `worksales-playbook-crm/references/cap15-migracao.md`, seção 5)
Antes do go, `3_documentos/validacao/rollback.md` precisa ter os itens abaixo. Sem eles, não é plano de volta.
1. **Snapshot e rastreio:** backup completo exportado do sistema antigo antes do congelamento (em `1_sistema_antigo/`) e a lista dos ids carregados na WorkSales: ids de cada importação (aba `importacoes` e `4_registros/log_execucao.md`) e os `external_id` de cada arquivo em `2_importacao_worksales/`.
2. **Gatilho objetivo de acionamento:** divergência maior que 2% em valor ou contagem sem explicação, mensagens caindo no provedor antigo (quebra de roteamento de canal) ou disparo indevido de automação ou IA em massa.
3. **Janela de decisão de 24 a 48h** depois da virada, com **dono do acionamento** nomeado (quem pode dizer "voltamos").
4. **Como voltar:** até o go, o sistema antigo continua ativo e em uso; ele só é congelado no Dia D, depois do go. Se o gatilho disparar dentro da janela, o time volta a operar no sistema antigo (descongelado), e o que entrou na WorkSales nesse meio-tempo vira um delta de volta, anotado à mão.
5. **Desfazer a importação:** se a WorkSales consegue desfazer uma importação está (a confirmar com o time WorkSales). Se não houver, rollback é **não virar** (no-go) ou **voltar a operar na origem**; registros específicos com erro são corrigidos um a um pelos `external_id`, sempre com prévia e aprovação explícita, nunca em massa.
6. Merges feitos pós-carga: desfazer com a ação de desfazer merge do painel.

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
