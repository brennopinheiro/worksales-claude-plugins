# Teste das 6 Coisas, Lifecycle em 3 Camadas e Campos (v1.0)

## Teste das 6 coisas (quando criar pipeline nova)
Só criar nova pipeline quando pelo menos 3 mudam de verdade:
1. Etapas / portões de passagem (marcos diferentes).
2. Critérios de qualificação e saída.
3. SLA e cadência operacional.
4. Time ou papel responsável.
5. Ciclo de venda / entrega.
6. Motivos de perda ou desfecho.

Lançamento, Black Friday, mês, turma, origem de tráfego ou vendedor são **campanha, campo, tag cumulativa ou responsável**, nunca pipeline.

## Lifecycle em 3 camadas
1. **Camada 1 (Conceito, no Contato):** `Lead -> MQL -> SQL -> Oportunidade -> Cliente`.
   - MQL: marketing ou triagem confirmou fit mínimo.
   - SQL: vendas aceitou e qualificou pelo critério escrito (não é evento de agenda).
   - Oportunidade: negociação comercial ativa com oferta, valor e previsão.
2. **Camada 2 (Objeto Card):** nasce conforme o modelo (em Lead/MQL com SDR no Kanban, em SQL após pré-atendimento/Flow Builder, em Oportunidade com closer único, ou em Lead no checkout low ticket).
3. **Camada 3 (Mapeamento Coluna -> `journey_stage`):**
   - Regras: 1 critério claro por estágio; nunca 2 estágios na mesma coluna; colunas intermediárias em `mantem`; nunca regredir.
   - **Estado real no MCP v1.5.0:** enum nativo tem `lead`, `mql`, `sql`, `pagamento`, `cliente` e `mantem`. **Não usar `pagamento`** como lifecycle. `oportunidade` ainda não existe no produto.

| Modelo | MQL | SQL | Oportunidade |
|---|---|---|---|
| High ticket (SDR + closer) | Qualificado | Call agendada (ou Call realizada) | Proposta enviada |
| Closer único | Lead com fit | Closer confirmou fit e dor | Proposta enviada |
| Low/mid no WhatsApp | Fit mínimo na conversa | Vendedor assumiu e confirmou fit/dor | Oferta apresentada |
| High-end / mentoria | Aplicação com perfil | Aprovado na seleção | Proposta e condições |
| Low ticket / checkout | Não se aplica | Não se aplica | Lead direto para Cliente |

## Teste da segunda aplicação (Contato x Card)
Pergunte: "se esta pessoa aplicar ou comprar outro produto amanhã, este dado continua o mesmo?"
- **Sim -> Contato:** perfil, cargo, nicho, tamanho do time, ICP, faturamento atual, `status_cliente_prd`, `campanha_ativa`, `estagio_lancamento`, `first_touch_*`.
- **Não -> Card:** dor atual, urgência, orçamento daquela compra, `produto_aplicacao`, `tipo_fechamento` (`venda_direta`, `upsell`, `downsell`), `score_aplicacao`, `motivo_perda`.

## Passagens de bastão (Handoffs)
- **SDR -> Closer:** dentro da mesma pipeline comercial (passagem nativa por `meeting` ou `stage`).
- **Closer -> CS / Onboarding:** Card comercial fecha em Ganho e dispara Card novo na pipeline separada de Onboarding/CS.

## Modelo Híbrido de Lançamento
- Pré-pipeline no Contato + Flow Builder: `campanha_ativa`, `estagio_lancamento` e tags `campaign_prd_<sigla>*`, sem Card. Onboarding de lançamento é checklist automatizado.
- Pipeline de recuperação de carrinho é **opcional** (só se houver recuperação humana), sem colunas de Inscrito ou Engajado.
