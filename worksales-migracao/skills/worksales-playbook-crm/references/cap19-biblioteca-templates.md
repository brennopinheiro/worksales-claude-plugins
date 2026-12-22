> **Neste arquivo:** Lançamento híbrido canônico: funil no Contato + pipeline de recuperação opcional · Aba 1 · Pipelines (6 modelos) · Aba 2 · Taxonomia de Tags · Aba 3 · Campos Contato × Card · Aba 4 · Motivos de Perda · Aba 5 · Triagem de formulários e automações · Catálogo de formulários (uma linha por formulário) · Detalhe de perguntas (uma linha por pergunta) · Triagem de automações e chatbots (uma linha por fluxo, 4 baldes)

## 19 · Biblioteca de templates prontos (copiar e baixar em CSV)

**Status: Pronto para copiar e baixar**. Use como base padrão no nivelamento (passo 2) e na preparação da migração (passo 3). Todos os CSVs abrem direto no Google Sheets e Excel.

Tudo que faltava para sair da teoria e montar uma operação WorkSales em horas: **6 templates de pipelines completos**, **9 templates de pipelines além de vendas** (catálogo após o mapa de arquitetura), **taxonomia de tags**, **dicionário de campos contato × card**, **10 motivos de perda padronizados** a **matriz de-para** e os **modelos de triagem de formulários e de automações/chatbots** (incluídos desde a v4).

> **Na prática:** Em vez de começar do zero, escolha a aba do que você precisa montar, baixe o CSV ou copie a tabela, cole na sua planilha e ajuste os nomes e prazos da sua empresa.

**Arquivo CSV:** 6 Templates de Pipelines (`templates-pipelines-worksales-v3.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Templates de pipelines além de vendas (`templates-pipelines-alem-de-vendas-worksales-v5.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Taxonomia de Tags (`taxonomia-tags-worksales-v3.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Campos Contato × Card (`dicionario-campos-worksales-v3.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Motivos de Perda (`motivos-de-perda-worksales-v3.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Matriz De-Para v3 (`matriz-de-para-migracao-crm-v3.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Catálogo de formulários (`catalogo-formularios-migracao-worksales-v4.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Triagem de automações e chatbots (`triagem-automacoes-chatbots-worksales-v4.csv`). Conteúdo completo no Anexo A.

### Lançamento híbrido canônico: funil no Contato + pipeline de recuperação opcional

Lançamento é campanha, não pipeline (capítulo 11). O modelo híbrido separa duas camadas.

#### Camada 1 · Padrão: pré-pipeline no Contato + Flow Builder, zero Card

Todo o funil do lançamento, da inscrição até a oferta, roda no **Contato**. Nenhum Card é criado nessa fase.

- **Histórico (tag cumulativa com a sigla de 3 letras da edição):** `campaign_prd_<sigla>_inscrito` para a participação, e `goal_prd_<sigla>_*` para marcos reais e confiáveis, como formulário respondido, pesquisa respondida e checkout, boleto ou Pix gerado na Hotmart. Só adiciona, nunca remove. Assim a mesma pessoa guarda todos os lançamentos de que participou no ano.
- **Estado atual (campos de lista fechada no Contato):** `campanha_ativa` (qual edição está valendo agora) e `estagio_lancamento`: `Inscrito` → `No grupo` → `Pesquisa respondida` → `Em oferta` → `Comprador`. Lista fechada, nunca texto livre: grafia diferente quebra filtro, automação e relatório. **[FATO]** Criar campo personalizado de lista fechada no Contato já funciona hoje (`crm_custom_field_create`).
- **Os dois juntos:** a tag guarda o histórico de todas as edições; o campo mostra onde a pessoa está hoje. Um não substitui o outro.
- **“Onboarding do lançamento” é checklist automatizado, não Kanban:** entrar no grupo, responder a pesquisa e receber os e-mails são passos automáticos do Flow Builder, sem dono humano por inscrito. Kanban só quando existe dono humano 1:1, como em *[Marketing] Eventos / Imersões / Masterminds*.

**[FATO] Grupos do WhatsApp no Flow Builder:** existe a ação **Adicionar ao grupo do WhatsApp** (`whatsapp.group.add`), mas não existe gatilho nativo “entrou no grupo” quando a pessoa entra pelo link de convite. Os gatilhos de grupo disponíveis são “Mensagem recebida em grupo” e “Sequência de grupo terminou”. Para marcar `No grupo`, use um sinal confiável (ex.: primeira mensagem no grupo, resposta à pesquisa ou clique rastreado), ou registre na mão. O gatilho “entrou no grupo” ainda não existe no produto.

#### Camada 2 · Opcional: pipeline comercial só com recuperação humana

- **Lançamento 100% self-service:** zero pipeline de lançamento. A compra chega pelo gateway e o comprador recebe as tags e o campo atualizados.
- **Com recuperação humana** na janela de carrinho, boleto ou Pix, ou com aplicação high ticket: use a pipeline única e reutilizável *[Vendas] Recuperação de Carrinho de Lançamentos (Opcional)*, abaixo. Ela não tem as colunas de inscrito e engajado, que são do funil de marketing: `Recuperação pendente` → `Em contato` → `Ganho` / `Perdido (Carrinho fechado)`. Checkout, boleto e Pix ficam em `lead` no ciclo de vida.

### Aba 1 · Pipelines (6 modelos)

Nas tabelas abaixo, `estagio_jornada` usa só `lead`, `mql`, `sql`, `cliente` e `mantem` (nunca `pagamento`; Oportunidade é conceito e fica em `mantem`). No high ticket, SQL é o aceite de vendas: "Call agendada" fica em `mantem` e a etapa em que o closer aceita (aqui, Proposta enviada) é `sql`. `sla_horas` é inteiro de 1 a 120; prazo maior vira tarefa ou alerta. Ganho e Perdido entram na aba `pipelines` com `tipo_etapa` `ganho` e `perdido`, não como etapas comuns.

#### High Ticket / Consultivo

Mentoria, consultoria ou serviço B2B acima de R$ 5k com aplicação e call de fechamento.

| Coluna | Entrada | Saída | Prob. | sla_horas (1 a 120) | Campos obrigatórios | estagio_jornada |
| --- | --- | --- | --- | --- | --- | --- |
| 1 · Aplicação recebida | Lead preencheu formulário de aplicação | Triagem concluída (score + fit) | 10% | 2 | produto_oferta, origem_campanha, score_aplicacao | lead |
| 2 · Qualificado (SDR) | Score acima do corte e perfil ICP validado | Call de diagnóstico agendada e confirmada | 25% | 24 | faturamento_faixa, decisor_confirmado | mql |
| 3 · Call agendada | Data/hora da call confirmada no calendário | Call realizada (no-show fica aqui com tarefa) | 45% | 48 (contadas da data da call) | data_call, resultado_ultima_call, qtd_no_shows | mantem |
| 4 · Proposta enviada | Diagnóstico feito e proposta formal entregue | Aceite verbal ou objeção mapeada | 70% | 120 | valor_proposto, forma_pagamento, data_prevista_fechamento | sql |
| 5 · Negociação / Fechamento | Decisor validando contrato ou pagamento | Contrato assinado e pagamento confirmado | 85% | 96 | desconto, objecao_principal | mantem |
| 6 · Ganho | Pagamento/contrato confirmado | Cria card automático em [CS] Onboarding | 100% | - | valor_fechado, id_transacao | cliente |
| 7 · Perdido | Desistência explícita ou 2+ no-shows sem retorno | Motivo de perda obrigatório + ação pós-perda | 0% | - | motivo_perda | mantem |

#### Inbound B2B (SDR + Closer)

Operação com passagem de bastão estruturada entre pré-vendas (SDR) e executivo (Closer).

| Coluna | Entrada | Saída | Prob. | sla_horas (1 a 120) | Campos obrigatórios | estagio_jornada |
| --- | --- | --- | --- | --- | --- | --- |
| 1 · Novo Lead | Lead entrou via formulário, WhatsApp ou anúncio | Primeiro contato realizado (SLA 1ª resposta) | 5% | 1 (1ª resposta em 15 min por automação ou alerta) | origem_campanha, canal_entrada | lead |
| 2 · Em qualificação (SDR) | Contato respondendo ou em cadência ativa | Critérios BANT/fit validados | 15% | 48 | tamanho_equipe, dor_principal, cargo | mql |
| 3 · Reunião agendada (Handoff) | Closer alocado e convite aceito | Reunião de descoberta concluída | 35% | 24 (contadas da reunião) | data_call, closer_responsavel | mantem |
| 4 · Diagnóstico / Demo | Demo técnica ou levantamento de escopo feito | Proposta comercial enviada | 55% | 120 | escopo_resumo, valor_proposto | sql |
| 5 · Proposta & Negociação | Proposta nas mãos do decisor | Aprovação comercial + jurídico/financeiro | 75% | 120 (passou disso, tarefa de follow-up) | data_prevista_fechamento, objecao_principal | mantem |
| 6 · Ganho | Contrato assinado / 1ª fatura paga | Handoff automático para Onboarding | 100% | - | valor_fechado, plano_contratado | cliente |
| 7 · Perdido | Sem fit, perdeu para concorrente ou sem resposta | Motivo de perda fechado obrigatório | 0% | - | motivo_perda | mantem |

#### Recorrência / SaaS

Produto de assinatura com trial/demo assistida e foco em ativação rápida.

| Coluna | Entrada | Saída | Prob. | sla_horas (1 a 120) | Campos obrigatórios | estagio_jornada |
| --- | --- | --- | --- | --- | --- | --- |
| 1 · Trial / Conta criada | Usuário criou conta ou pediu demo | Uso inicial ou resposta ao SDR | 10% | 1 | origem_campanha, plano_interesse | lead |
| 2 · PQL / Engajado | Atingiu marco de ativação no produto ou pediu call | Call de diagnóstico ou proposta de plano | 30% | 48 | uso_trial_score, tamanho_equipe | mql |
| 3 · Demo realizada | Demonstração personalizada concluída | Proposta de assinatura enviada | 55% | 72 | valor_proposto, ciclo_cobranca | sql |
| 4 · Checkout / Aprovação | Link de assinatura ou contrato anual enviado | Pagamento recorrente aprovado | 80% | 96 | forma_pagamento, data_prevista_fechamento | mantem |
| 5 · Ganho (Assinante) | Assinatura ativa confirmada no gateway | Dispara trilha de Onboarding | 100% | - | valor_fechado, mrr_inicial | cliente |
| 6 · Perdido | Trial expirou sem conversão ou desistiu | Motivo de perda + nutrição | 0% | - | motivo_perda | mantem |

#### Recuperação de Carrinho de Lançamentos (Opcional)

Modelo híbrido de lançamento. Camada 1, padrão: o funil do lançamento, da inscrição até a oferta, roda no Contato com o Flow Builder, sem criar Card: tag cumulativa com a sigla de 3 letras da edição (campaign_prd_<sigla>_inscrito e goal_prd_<sigla>_*) + campos de lista fechada no Contato (campanha_ativa e estagio_lancamento). Camada 2, opcional: só quando há recuperação humana na janela de carrinho, boleto ou Pix, ou aplicação high ticket, usa-se esta pipeline única e reutilizável para todos os lançamentos, sem as colunas de inscrito e engajado. Lançamento 100% self-service não precisa de pipeline de lançamento. Checkout, boleto e Pix ficam em lead: pagamento pendente não é ciclo de vida.

| Coluna | Entrada | Saída | Prob. | sla_horas (1 a 120) | Campos obrigatórios | estagio_jornada |
| --- | --- | --- | --- | --- | --- | --- |
| 1 · Recuperação pendente | Checkout iniciado, boleto ou Pix gerado e não pago, ou carrinho abandonado na janela | Alguém do time assumiu o contato ou o pagamento foi aprovado | 45% | 2 | campanha_ativa, produto_oferta, link_checkout, status_pagamento, valor_proposto | lead |
| 2 · Em contato | Recuperação humana em andamento | Pagamento aprovado, recusa ou janela encerrada | 60% | 24 | campanha_ativa, responsavel, objecao_principal, proximo_passo | lead |
| 3 · Ganho | Pedido aprovado no gateway | Entrega de acesso + boas-vindas | 100% | - | valor_fechado, id_transacao | cliente |
| 4 · Perdido (Carrinho fechado) | Janela encerrada sem compra ou recusa | Motivo de perda + lista de espera ou nutrição | 0% | - | motivo_perda | mantem |

#### Onboarding / CS

Mesma estrutura do Blueprint 2 e do catálogo [CS] Onboarding / Implantação. Sem probabilidade de ganho: o que vale é o SLA de ativação. Ativação pós-venda para garantir o primeiro resultado (time-to-first-value) e evitar churn precoce.

| Coluna | Entrada | Saída | Prob. | sla_horas (1 a 120) | Campos obrigatórios | estagio_jornada |
| --- | --- | --- | --- | --- | --- | --- |
| 1 · Boas-vindas | Pagamento confirmado; card criado a partir do ganho | Acesso liberado, boas-vindas enviadas e primeiro acesso ou kickoff feito | - | 48 (acesso liberado em até 1h por automação) | plano_contratado, pedido_origem, data_primeiro_acesso, data_kickoff, status_setup, marco_entregue, status_cliente | cliente |
| 2 · Setup & Acesso | Cliente fazendo a configuração inicial | Setup concluído e acesso em uso | - | 120 (kickoff no 7º dia vira tarefa) | plano_contratado, pedido_origem, data_primeiro_acesso, data_kickoff, status_setup, marco_entregue, status_cliente | cliente |
| 3 · 1º Valor Entregue | Cliente usando a entrega | Primeiro marco de valor atingido e registrado | - | - (prazo longo: tarefa ou alerta por produto) | plano_contratado, pedido_origem, data_primeiro_acesso, data_kickoff, status_setup, marco_entregue, status_cliente | cliente |
| 4 · Acompanhamento | CS acompanha uso e resultado | Ciclo de onboarding encerrado, ou sinal de risco com plano de resgate | - | - (check-in por tarefa; alerta de inatividade) | plano_contratado, pedido_origem, data_primeiro_acesso, data_kickoff, status_setup, marco_entregue, status_cliente | cliente |
| 5 · Concluído / Risco | Desfecho do onboarding | Concluído: entra na rotina de CS ou na jornada de mentoria. Risco: resgate com dono e motivo | - | - | plano_contratado, pedido_origem, data_primeiro_acesso, data_kickoff, status_setup, marco_entregue, status_cliente | cliente |

#### Renovação & Upsell (Expansão)

Mesma estrutura do Modelo 4 e do catálogo [CS] Renovação & Upsell (Expansão). Sem probabilidade de vendas aqui: renovação e expansão seguem o ciclo do contrato. Reativação de base é campanha, não pipeline.

| Coluna | Entrada | Saída | Prob. | sla_horas (1 a 120) | Campos obrigatórios | estagio_jornada |
| --- | --- | --- | --- | --- | --- | --- |
| 1 · Mapeado | Faltam 60 a 90 dias para o vencimento, ou o cliente atingiu um sinal de expansão; card criado | Revisão de valor agendada | - | - | contrato_atual, data_vencimento, valor_atual, valor_proposto, tipo_renovacao (renovacao/upsell), motivo_churn | cliente |
| 2 · QBR / Revisão de Valor | Reunião de revisão de valor realizada | Proposta de renovação ou expansão apresentada | - | - | contrato_atual, data_vencimento, valor_atual, valor_proposto, tipo_renovacao (renovacao/upsell), motivo_churn | cliente |
| 3 · Proposta de Expansão | Proposta apresentada | Cliente responde: aceite, objeção ou pedido de ajuste | - | - | contrato_atual, data_vencimento, valor_atual, valor_proposto, tipo_renovacao (renovacao/upsell), motivo_churn | cliente |
| 4 · Negociação | Ajustes de valor, prazo ou escopo em curso | Aceite final ou recusa | - | - | contrato_atual, data_vencimento, valor_atual, valor_proposto, tipo_renovacao (renovacao/upsell), motivo_churn | cliente |
| 5 · Renovado / Churn | Desfecho do ciclo | Renovado: novo ciclo registrado. Churn: motivo obrigatório | - | - | contrato_atual, data_vencimento, valor_atual, valor_proposto, tipo_renovacao (renovacao/upsell), motivo_churn | cliente |

### Aba 2 · Taxonomia de Tags

| Prefixo | Família | Exemplos prontos | Quem aplica | Regra de uso | Para que serve |
| --- | --- | --- | --- | --- | --- |
| `cliente_prd` | Cliente do produto | cliente_wpc, cliente_mnt | Gateway (pagamento confirmado) | Nunca remove | Marca quem comprou cada produto |
| `goal_prd_*` | Marcos irreversíveis de conversão | goal_wpc_comprou, goal_mnt_agendou_call, goal_wpc_completou_onboarding | Automação no marco | Nunca remove | Histórico de marcos atingidos |
| `lm_prd_*` | Lead magnets consumidos | lm_wpc_ebook_automacao, lm_wpc_checklist_lancamento | Automação na entrega | Nunca remove | Materiais que a pessoa pegou |
| `topic_prd_*` | Interesses demonstrados | topic_wpc_automacao, topic_mnt_gestao | Automação / conversa | Nunca remove | Interesses acumulados |
| `webinar_prd_*` | Marcos de webinar evergreen | webinar_wpc_registrado, webinar_wpc_assistiu_completo, webinar_wpc_nao_compareceu | Automação do webinar | Nunca remove | Cada marco é uma tag nova |
| `campaign_prd_*` | Participação em campanhas e lançamentos | campaign_wpc_blackfriday_2026_inscrito, campaign_wpc_lancamento_q1_comprou | Automação / importação | Nunca remove | Campanha marcada no contato, sem pipeline nova |
| `action_prd_*` | Toques assistidos de alto sinal (enxuto) | action_wpc_direct_palavra_chave, engajou_post_reels | Automação / Flow Builder | Nunca remove | Só quando não há UTM limpa; não duplica origem nativa |

> **O que NUNCA vira tag:** estágio de funil (`em_negociacao`), motivo de perda (`perdido_preco`), valor monetário, data de reunião, status único que muda toda hora ou nome de vendedor. Tudo isso já tem objeto próprio (coluna, campo ou responsável).

### Aba 3 · Campos Contato × Card

Na aba `campos` da `controle_migracao.xlsx`, a entidade é `contato` ou `oportunidade` (Card é o mesmo objeto) e o tipo é um dos aceitos pela WorkSales: `text`, `number`, `currency`, `date`, `boolean`, `url`, `phone`, `single_select`, `multi_select` ou `user`. Na tabela abaixo: Moeda (R$) → `currency`; Lista fechada ou ordenada → `single_select`; Número → `number`; Data → `date`; Texto → `text`; Telefone → `phone`; Sim/Não → `boolean`.

| Campo (snake_case) | Entidade | Tipo | Obrigatoriedade | Uso em scoring / roteamento | Status WorkSales hoje |
| --- | --- | --- | --- | --- | --- |
| `telefone_e164` | Contato | Telefone (+55...) | Obrigatório na criação | Chave de deduplicação e casamento com WhatsApp | Existe hoje (padrão) |
| `email` | Contato | E-mail | Obrigatório na criação | Chave de deduplicação e e-mail transacional | Existe hoje (padrão) |
| `consentimento_optin` | Contato | Sim/Não + data + canal | Obrigatório na captação | Gate de disparo WhatsApp/E-mail (Meta + LGPD) | Existe hoje (campo personalizado de contato nativo) |
| `origem_primeiro_toque` | Contato | Lista fechada | Automático (não sobrescrever) | Atribuição de aquisição de longo prazo | Existe hoje (origem/UTM) |
| `faturamento_faixa` | Contato | Lista fechada | Na qualificação | Lead scoring e roteamento para High Ticket × Mid | Existe hoje (campo personalizado de contato nativo) |
| `tamanho_equipe` | Contato | Número / faixa | Na qualificação | Lead scoring B2B e definição de plano | Existe hoje (campo personalizado de contato nativo) |
| `ciclo_vida` | Contato | Lista ordenada | Automático pelos marcos | Separa Lead/MQL/SQL/Oportunidade/Cliente | Existe diferente (coluna estagio_jornada de cada etapa) |
| `produto_oferta` | Card | Lista fechada | Obrigatório na criação | Evita criar pipeline por produto; filtra receita | Existe hoje (campo de card) |
| `valor_proposto` | Card | Moeda (R$) | Obrigatório na proposta | Forecast e priorização por ticket | Existe hoje (amount) |
| `data_prevista_fechamento` | Card | Data | Obrigatório na proposta | Previsibilidade mensal de caixa | Existe hoje (campo de card) |
| `origem_campanha_card` | Card | Texto / UTMs | Automático na criação | ROI por campanha e anúncio (multi-toque) | Existe hoje (UTMs no card) |
| `score_aplicacao` | Card | Número (0–100) | Automático na triagem | Roteamento automático (SDR × Closer sênior) | Existe hoje (campo de card) |
| `resultado_ultima_call` | Card | Lista: compareceu/no-show/reagendou | Após cada call | Contorno do evento de call sem criar coluna No-show | Existe hoje (campo de card) |
| `qtd_no_shows` | Card | Número (contador) | Automático / SDR | Regra de corte: 2+ faltas encerra ou vai para nutrição | Existe hoje (campo de card) |
| `objecao_principal` | Card | Lista fechada | Na negociação | Playbook de contorno e análise de perda | Existe hoje (campo de card) |
| `motivo_perda` | Card | Lista fechada (cap. 19) | Obrigatório ao perder | Diagnóstico de gargalo e régua pós-perda | Existe hoje |

### Aba 4 · Motivos de Perda

| Código (snake_case) | Rótulo na tela | Definição objetiva | Ação recomendada pós-perda | Gera reativação futura? |
| --- | --- | --- | --- | --- |
| `preco_fora_orcamento` | Preço fora do orçamento | Achou caro ou sem caixa no momento | Nutrição de valor + campanha de condição especial em 60–90 dias | Sim (reativação 60d) |
| `timing_nao_prioridade` | Timing / não é prioridade agora | Tem fit, mas projeto fica para outro trimestre | Agendar tarefa/campanha de reativação na data informada | Sim (reativação 90d) |
| `sem_decisor` | Sem acesso ao decisor | Interlocutor não aprova compra nem envolveu quem decide | Nutrição educativa + abordagem executiva futura | Sim (reativação 60d) |
| `sem_fit_icp` | Sem fit com o ICP | Perfil, porte ou necessidade fora do escopo do produto | Desqualificar e excluir de cadências comerciais | Não |
| `escolheu_concorrente` | Escolheu concorrente | Fechou com alternativa de mercado (registrar qual na nota) | Reativação próxima ao fim do contrato (6–12 meses) + feedback produto | Sim (6–12 meses) |
| `sem_resposta_ghosting` | Sem resposta (ghosting) | Parou de responder após cadência mínima definida no SLA | Entrar em régua de nutrição passiva / reativação trimestral | Sim (reativação 60d) |
| `no_show_reincidente` | No-show reincidente (2+) | Faltou duas ou mais calls sem reagendamento efetivo | Desqualificar do closer; manter só em nutrição automatizada | Não (só nutrição) |
| `restricao_tecnica` | Restrição técnica / integração | Precisa de recurso ou integração que a plataforma não entrega hoje | Registrar demanda de produto + avisar quando lançar | Sim (quando lançar) |
| `adiou_projeto_interno` | Adiou projeto interno | Mudança de gestão, reestruturação ou congelamento interno | Retomar contato em 90 dias com diagnóstico atualizado | Sim (reativação 90d) |
| `duplicado_erro_cadastro` | Duplicado / erro de cadastro | Card criado em duplicidade, teste interno ou lead falso | Excluir de métricas de conversão (não entra em taxa de perda comercial) | Não |

### Aba 5 · Triagem de formulários e automações

### Catálogo de formulários (uma linha por formulário)

| Coluna | Para que serve | Preencher |
| --- | --- | --- |
| `form_id_origem` | ID na ferramenta de origem |  |
| `nome_formulario` | Nome |  |
| `ferramenta_origem` | Typeform, Tally, Google Forms, Landbot, Jotform, Fillout, Elementor, RD, Meta Lead Ads etc. |  |
| `link_publico` | URL que o agente abre |  |
| `pagina_embed` | Pagina onde esta embedado |  |
| `acesso` | publico / login / privado |  |
| `forma_de_extrair` | API da origem / export / navegador / print do editor |  |
| `status_origem` | ativo / pausado / arquivado |  |
| `volume_envios_90d` | Prioridade de migracao |  |
| `tipo_layout` | uma pagina / uma pergunta por tela / multi-etapa |  |
| `qtd_perguntas` | Conferencia |  |
| `perguntas_extraidas` | Link para a aba de perguntas |  |
| `tem_logica_condicional` | sim/nao + descricao |  |
| `tem_scoring` | sim/nao + regra de nota |  |
| `campos_ocultos_utm` | Parametros capturados |  |
| `integracoes_saida` | Webhooks, Zapier/Make, CRM, planilha, e-mail |  |
| `pos_envio` | mensagem / redirecionamento (URL) |  |
| `pixel_gtm` | IDs e eventos |  |
| `destino_crm_origem` | Pipeline/etapa/lista onde o lead cai hoje |  |
| `produto_worksales` | product_name para publicar criando oportunidade |  |
| `pipeline_worksales` | Pipeline de entrada (target_pipeline_id) |  |
| `etapa_inicial_worksales` | Etapa de entrada (target_initial_stage_id) |  |
| `modo_envio_worksales` | create_opportunity / contact_only |  |
| `tags_worksales` | Tags aplicadas no envio |  |
| `respostas_antigas` | migrar como campo / arquivar / nao migrar |  |
| `status_migracao` | catalogado / extraido / recriado rascunho / validado / publicado / link trocado |  |
| `responsavel` | Quem faz |  |
| `aprovado_por` | Quem aprova a publicacao |  |
| `observacoes` | Livre |  |

### Detalhe de perguntas (uma linha por pergunta)

| form_id_origem | ordem | texto_pergunta | help_text | tipo_origem | tipo_worksales | opcoes | obrigatoria | logica_salto | nota_por_opcao | campo_destino_worksales (card/contato) | oculto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |

### Triagem de automações e chatbots (uma linha por fluxo, 4 baldes)

| id_origem | nome_fluxo | plataforma_origem | nivel_extracao (1 JSON / 2 hibrido / 3 reconstrucao) | pasta | status_origem (ativo/rascunho/arquivado) | execucoes_90d | gatilho_origem | gatilho_worksales | acoes_principais | usa_codigo_loop_ou_conector_externo (sim/nao) | integracoes_externas | qtd_nos_estimada | balde (migra 1:1 / reescreve como agente de IA / mantem fora via webhook / descarta) | destino_worksales (automation_draft_create / ai_agent_draft_save / webhook externo / nenhum) | dependencias (campos, tags, templates) | status_migracao | responsavel | aprovado_por | observacoes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

<a id="glossario"></a>
