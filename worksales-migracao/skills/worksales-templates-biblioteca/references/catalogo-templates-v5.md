# Catálogo de Templates WorkSales (v1.0, alinhado ao Guia v5)

## 6 Modelos Comerciais (Vendas)
Entre parênteses, o ciclo de vida em conceito. Na coluna `estagio_jornada` da aba `pipelines` só valem `lead`, `mql`, `sql`, `cliente` e `mantem`: o conceito Oportunidade fica em `mantem`, e SQL é o aceite de vendas, nunca a call agendada.
1. **Low ticket / checkout:** Lead -> Cliente no pagamento confirmado (sem MQL/SQL). Recuperação de carrinho/boleto.
2. **Low/mid no WhatsApp:** Lead -> MQL (fit mínimo) -> SQL (vendedor assumiu e confirmou fit/dor) -> Oportunidade (oferta apresentada) -> Cliente.
3. **High ticket / aplicação + call:** Aplicação (Lead) -> Qualificado (MQL) -> Call agendada (`mantem`; agenda não é SQL) -> Proposta enviada (SQL: o closer aceitou depois da call) -> Negociação (`mantem`) -> Ganho (`ganho`, Cliente) / Perdido (`perdido`, `mantem`).
4. **Backend / ascensão:** contato já é Cliente; jornada da oferta vive na Oportunidade.
5. **High-end / mentoria:** Aplicação (MQL) -> Aprovado na seleção (SQL) -> Proposta e condições (Oportunidade) -> Ganho (Cliente).
6. **Lançamento (Modelo Híbrido):** funil pré-pipeline no Contato + Flow Builder (`campanha_ativa`, `estagio_lancamento`, tags `campaign_prd_<sigla>*`, sem Oportunidade). Pipeline `[Vendas] Recuperação de Carrinho de Lançamentos (Opcional)` só se houver recuperação humana: Recuperação pendente, Em contato, Ganho, Perdido (sem Inscrito nem Engajado).

## 9 Templates Holísticos (além de vendas, sem probabilidade de ganho)
1. `[CS] Onboarding / Implantação` (Oportunidade = implantação): Compra confirmada; Acesso liberado; Kickoff; Configuração; Ativado / 1º valor; Concluído. Tags: `cliente_prd`, `goal_prd_completou_onboarding`.
2. `[CS] Jornada de Mentoria / Entrega` (Oportunidade = matrícula/ciclo): Diagnóstico; Em execução; 1º resultado; Consolidação; Pronto para renovação; Concluído. Risco em campo `health_score`, nunca tag temporária.
3. `[Suporte] Atendimento / Tickets` (Oportunidade = chamado): Novo; Triagem; Em atendimento; Aguardando cliente (com SLA); Resolvido; Encerrado. VIP em campo do Contato.
4. `[CS] Renovação & Upsell (Expansão)` (Oportunidade = ciclo de renovação aberto 60 a 90 dias antes do vencimento): Mapeado; Revisão de valor; Proposta; Negociação; Renovado / Churn.
5. `[Financeiro] Recuperação / Inadimplência` (Oportunidade = fatura/parcela em atraso): Vencido D+1; Contato ativo; Acordo / Novo link; Regularizado / Cancelado. Ao regularizar, atualizar `status_cliente_prd` para `ativo`, sem remover tags.
6. `[Marketing] Eventos / Imersões / Masterminds` (Oportunidade = participação presencial/imersão com acompanhamento humano): Inscrito; Confirmado; Check-in; Pós-evento / Oferta; Concluído.
7. `[Parcerias] Parcerias & Indicações` (Oportunidade = parceiro/indicação ativa): Mapeado; Conversa inicial; Acordo / Link ativo; Primeira indicação; Recorrente.
8. `[Marketing] Produção de Conteúdo` (Oportunidade = peça/entrega): Pauta aprovada; Em produção; Revisão; Aprovado; Publicado; Arquivado.
9. `[RH] Recrutamento Comercial` (Oportunidade = candidatura): Aplicou; Triagem; Entrevista; Roleplay; Proposta / Contratado; Reprovado.

## Taxonomia de Tags Cumulativas (Cap. 9)
Formato: `categoria_prd_subcategoria_detalhes` (snake_case, minúsculas, sem acento, sigla 3 letras, até 50 chars). Só adiciona, nunca remove:
- `cliente_prd` | `goal_prd_*` | `lm_prd_*` | `topic_prd_*` | `webinar_prd_*` | `campaign_prd_<sigla>*` | `action_prd_*` (enxuta, só toque assistido de alto sinal).
- Opt-out: privacidade do contato, nunca tag (na importação, entra pela coluna `opt_out` da planilha de contatos). Origem/UTM: campos nativos (nunca tag). Estado atual: campo de lista fechada.
