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
2. **Camada 2 (objeto Oportunidade, também chamado de card):** nasce conforme o modelo (em Lead/MQL com SDR no Kanban, em SQL após pré-atendimento/Flow Builder, na proposta com closer único, ou em Lead no checkout low ticket).
3. **Camada 3 (coluna `estagio_jornada` da aba `pipelines`):**
   - Valores aceitos: `lead`, `mql`, `sql`, `cliente` e `mantem` (a etapa não muda o estágio).
   - Regras: 1 critério claro por estágio; nunca 2 estágios na mesma etapa; etapas intermediárias em `mantem`; etapa `ganho` em `cliente`; etapa `perdido` em `mantem`; nunca regredir.
   - O produto também tem `pagamento`: **não usar** (pagamento pendente é etapa da Oportunidade, não da pessoa). `oportunidade` não existe como estágio: a etapa de proposta fica em `sql` (se é ali que vendas aceita) ou `mantem`.

| Modelo | MQL | SQL (aceite de vendas, nunca agenda) | Oportunidade (conceito; no produto fica em `mantem`) |
|---|---|---|---|
| High ticket (SDR + closer) | Qualificado | Closer aceitou depois da call (ex.: Call realizada ou Proposta enviada); "Call agendada" fica em `mantem` | Negociação |
| Closer único | Lead com fit | Closer confirmou fit e dor | Proposta enviada |
| Low/mid no WhatsApp | Fit mínimo na conversa | Vendedor assumiu e confirmou fit/dor | Oferta apresentada |
| High-end / mentoria | Aplicação com perfil | Aprovado na seleção | Proposta e condições |
| Low ticket / checkout | Não se aplica | Não se aplica | Lead direto para Cliente |

## Teste da segunda aplicação (Contato x Oportunidade)
Pergunte: "se esta pessoa aplicar ou comprar outro produto amanhã, este dado continua o mesmo?"
- **Sim -> Contato:** perfil, cargo, nicho, tamanho do time, ICP, faturamento atual, `status_cliente_prd`, `campanha_ativa`, `estagio_lancamento`, `first_touch_*`.
- **Não -> Oportunidade:** dor atual, urgência, orçamento daquela compra, `produto_aplicacao`, `tipo_fechamento` (`venda_direta`, `upsell`, `downsell`), `score_aplicacao`, `motivo_perda`.

## Passagens de bastão (Handoffs)
- **SDR -> Closer:** dentro da mesma pipeline comercial (passagem nativa por `meeting` ou `stage`).
- **Closer -> CS / Onboarding:** a Oportunidade comercial fecha em Ganho e dispara Oportunidade nova na pipeline separada de Onboarding/CS.

## Modelo Híbrido de Lançamento
- Pré-pipeline no Contato + Flow Builder: `campanha_ativa`, `estagio_lancamento` e tags `campaign_prd_<sigla>*`, sem Oportunidade. Onboarding de lançamento é checklist automatizado.
- Pipeline de recuperação de carrinho é **opcional** (só se houver recuperação humana), sem colunas de Inscrito ou Engajado.
