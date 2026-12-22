> **Neste arquivo:** 1 · O papel de cada ferramenta e como a importação funciona hoje na WorkSales · 2 · O processo em 10 passos (com 1-record test, dedup pós-carga, Go/No-Go e rollback) · 3 · A tabela de-para v3 (com status e contorno hoje na WorkSales) · 4 · Inventário do comportamento que NÃO migra automaticamente · 5 · Plano de Rollback concreto e Gate formal de Go/No-Go · 6 · Os 8 critérios de aceite do Go/No-Go · 7 · Os 4 pontos cegos da virada (Dia D / Cutover) · 8 · Migração de templates de WhatsApp (API oficial / Meta + MCP WorkSales) · 9 · Pós-virada: visão 360° de receita (receita líquida, renovação e governança)

## 15 · Migração: sair de um CRM bagunçado para um CRM que segue as boas práticas

**Regra do plugin (vale sobre este capítulo):** quem importa é sempre o cliente, na tela Contatos › Importações, com os modelos oficiais. Onde este capítulo cita `crm_import` ou `crm_import_contacts_start`, leia como a mesma importação feita pelo cliente na tela; o assistente nunca importa nem grava dados em massa pelo MCP, só lê o resultado (`crm_import_read`).

**Status: Existe hoje (com pontos a validar)**. Importação em massa (crm_import) para contatos, deals, mensagens, campos e tags existe hoje no painel para Dono/Admin, com prévia e merge com desfazer. Validar no ambiente do cliente: reprocessamento por external_id e reversão de lote.

Veredito direto: **faz sentido usar MCP ou API/lote, mas eles são só o meio de transporte dos dados.** Quem decide o que vai, o que fica e onde cada coisa fica na estrutura nova é o **de-para** aprovado por gente. Se a importação só copiar a estrutura antiga, você paga a mudança para a bagunça ganhar um endereço novo.

> **Em resumo:** Antes de migrar, desenhe e aprove a estrutura nova na WorkSales (nivelamento). Depois, classifique cada objeto do CRM de origem na matriz de-para: o que migra, o que muda de tipo e o que é descartado. Antes da carga completa, teste 1 registro, depois o piloto de 50 a 200, e só então carregue tudo, com plano de rollback pronto.

> **A tese do capítulo:** o caminho certo é **nivelar e aprovar a estrutura nova → mapear cada objeto antigo na matriz de-para (mudando de tipo quando necessário) → limpar e deduplicar com regra de conflito → testar 1 registro → piloto de 50–200 registros → carregar na ordem de dependência → reconciliar e deduplicar pós-carga → assinar Go/No-Go com rollback concreto → virar com delta → hipercare de 2–4 semanas**. Copiar a estrutura antiga do jeito que está (*lift-and-shift*) é a causa-raiz número um de fracasso em migrações de CRM.

### 1 · O papel de cada ferramenta e como a importação funciona hoje na WorkSales

| Ferramenta | Para que serve na mudança | Limites e cuidados |
| --- | --- | --- |
| **MCP WorkSales (v1.5.0)** | Explorar e auditar o CRM de origem e o de destino (pipelines, colunas, campos, automações, amostras), propor o de-para, conferir exceções pós-carga e fazer ajustes pontuais com prévia/aprovação. | Não serve para transportar milhares de registros um a um: é lento, sujeito a limite de chamadas e cada item vira uma interpretação nova. |
| **Importação em massa WorkSales (`crm_import` no painel)** | A ferramenta oficial de carga em massa. Disponível para **Dono/Admin** em 3 etapas (`create` → `stage` em lotes de até 100 linhas → `confirm`). Aceita **contatos, oportunidades (deals), histórico de conversas (messages), campos e tags**, com prévia (`preview-contacts` e `preview-messages`) e relatório de linhas ignoradas. | Não decide significado. **Confirmar no ambiente do cliente antes da carga cheia:** (1) se `external_id` evita duplicata em reprocessamento repetido; (2) se existe reversão automática de lote importado. |
| **Planilha / CSV tratado fora × dentro da WorkSales** | Tratar, normalizar telefones, cruzar duplicatas e traduzir grafias **fora** (Google Sheets/Python) antes de subir pela importação oficial da WorkSales. | Planilha solta fora do sistema não deduplica sozinha. Já na **importação dentro da WorkSales**, linhas repetidas por e-mail ou telefone dentro do mesmo arquivo são ignoradas automaticamente com registro no relatório. Anexos complexos e automações continuam fora do CSV. |

#### Mapa técnico da importação real da WorkSales (verificado v1.5.0)

- **Permissão exigida:** Dono ou Admin.
- **Modos para contato existente (parâmetro do MCP):** `preserve` (mantém dados atuais), `fill_empty` (preenche só campos vazios) ou `update` (sobrescreve com o novo). **[A CONFIRMAR]** se a tela de importação tem essa opção; não ofereça como escolha de tela.
- **Campos-chave no payload de deals:** `external_id`, `contact_external_id` ou `contact_phone`, `source_pipeline`, `source_stage`, `status` e `amount`.

- **Payload de mensagens:** `conversation_external_id`, direção, `sent_at` e `sender_name`.
- **Ordem de subida:** 01 Campos → 02 Tags → 03 Contatos → 04 Oportunidades → 05 Conversas → 06 Delta. Com arquivo de oportunidades, contatos sobem como **Só contatos**.
- **Merge pós-carga com rede de segurança:** o painel suporta mesclagem de contatos (`merge_contacts`) com prévia e opção de **desfazer** (`undo_contact_merge`).
- **Privacidade por canal:** configurável no painel antes de liberar o time no inbox.

> **O desenho recomendado é o híbrido:**
>
> **MCP / Export lê** (estrutura + amostras da origem) → **Agente propõe** (matriz de-para objeto a objeto) → **Negócio aprova** (significado + gate de nivelamento) → **Cliente importa na tela** (1 registro → piloto → carga) → **Agente confere** (reconciliação + dedup pós-carga) → **Dono assina** (Go/No-Go + rollback pronto)
>
> **Regra de bolso: a IA analisa, propõe e confere; o lote repetível transporta; gente aprova o significado e assina o Go/No-Go.**

### 2 · O processo em 10 passos (com 1-record test, dedup pós-carga, Go/No-Go e rollback)

Cada passo tem uma saída verificável, sem saída, o passo não aconteceu.

| Passo | O que se faz | Saída (a prova) | Quem aprova |
| --- | --- | --- | --- |
| **1 · Inventário e raio-x completo** | Listar pipelines, colunas, tags, campos, usuários, volumes **e todo o comportamento que não migra** (automações, agentes de IA, templates WhatsApp, sequências, regras de SLA e distribuição). Medir duplicatas, campos vazios e colunas-lixo. | Inventário quantitativo + lista de comportamentos a reconstruir | Ops / dono da migração |
| **2 · Nivelar e desenhar a estrutura nova** | Aprovar pipelines (cap. 10–11), ciclo de vida, tags, campos contato × card e motivos de perda usando os templates do capítulo 19. Fechar o **Gate de aceite do nivelamento** (cap. 14) antes de começar o de-para. | Estrutura nova desenhada + Gate de nivelamento assinado | Negócio (comercial + marketing) |
| **3 · Matriz de-para objeto a objeto** | Classificar cada objeto antigo em **Migrar como está**, **Transformar**, **Arquivar** ou **Descartar**, indicando também o **contorno hoje na WorkSales** quando o destino ideal for proposta futura. | Matriz de-para assinada (CSV no cap. 19) | Negócio, linha a linha |
| **4 · Limpeza, identidade e regra de sobrevivência** | Normalizar telefone (E.164: país + DDD + nono dígito) e e-mail (minúsculo, sem espaços). Aplicar **regra explícita de conflito** quando dois registros brigam: **regra 0 (segurança):** se qualquer duplicado tem `opt-out`, o sobrevivente fica com `opt-out`; **1º** registro com compra/contrato confirmado; **2º** registro mais completo; **3º** registro mais recente. Gerar o mapa de merge (perdedor → sobrevivente) e reescrever o `contact_external_id` de oportunidades e conversas antes de dividir. Exportar lista de supressão e prova de opt-in (como aplicá-la na WorkSales: **[A CONFIRMAR]** com o time WorkSales; o modelo de contatos não tem coluna de opt-out). | Base higienizada + regra de sobrevivência documentada + snapshot pré-carga | Ops + responsável LGPD |
| **5 · Ensaio em 2 camadas: 1 registro → piloto 50–200** | **Camada A (padrão Salesforce):** carregar **1 único registro completo** (1 contato + 1 deal + 1 conversa) usando `preview-contacts`/`preview-messages` e validar cada campo, vínculo e etapa na tela. **Camada B:** subir **50–200 registros representativos** incluindo casos feios (duplicado, sem dono, grafia ruim, cliente comprando segundo produto). | 1 registro validado + piloto aprovado na tela pelo comercial | Comercial + Ops |
| **6 · Criar a estrutura nova primeiro** | Criar usuários/times, pipelines, colunas (com `journey_stage` crescente), campos, tags, motivos de perda e privacidade por canal **antes** de qualquer dado entrar. Manter automações, sequências e agentes de IA **desligados**. | Estrutura nova montada, vazia e revisada | Ops |
| **7 · Carga em ondas na ordem de dependência** | Carregar sempre pai antes de filho com `external_id`, na ordem única: **Campos → Tags → Contatos → Oportunidades → Conversas** (o delta vem na virada). Empresas e tarefas não têm modelo de importação e não são lote: tarefas futuras viram próxima tarefa da oportunidade. Partes cortadas no que vier primeiro, 19.000 linhas ou 9,5 MB. Definir regra de SLA para cards legados (ex.: zerar relógio de SLA na data de carga ou marcar como legado para evitar falso estouro em massa). | Carga concluída com log de importação e relatório de linhas ignoradas/erros | Ops / técnico |
| **8 · Reconciliação + deduplicação pós-carga** | Conferir contagens e somas antes/depois (pipeline, etapa, responsável, valor). **Rodar deduplicação pós-carga** (duplicatas mascaradas na origem aparecem no destino) e resolver via `merge_contacts` (com prévia e `undo_contact_merge` como rede de segurança). Listar exceções e órfãos com dono. | Relatório de reconciliação batendo + base pós-merge limpa | Negócio + Ops |
| **9 · Gate Go/No-Go, rollback concreto e virada** | O **Dono nomeado do Go/No-Go** audita os 8 critérios de aceite. Só vira com **Rollback concreto pronto** (snapshot pré-carga + lista de IDs carregados + gatilho objetivo de acionamento + janela de decisão de 24–48h). Com o GO assinado (no Dia D): congelar a origem e anotar a hora, exportar o delta por `updated_at` desde a exportação principal (novos, alterados e opt-outs novos), subir em `06_delta_<tipo>.csv` com reconciliação própria (como a tela trata `external_id` repetido: **[A CONFIRMAR]**), conectar canais (cap. 16) e ligar automações/agentes de IA um por vez. Até o GO, a origem segue ativa. | Ata de Go/No-Go assinada + delta carregado + time operando no CRM novo | Dono formal do Go/No-Go |
| **10 · Hipercare (2–4 semanas) e governança** | Acompanhar diariamente nas primeiras 2 semanas: roteamento de canais, SLA real, handoff de agentes de IA e taxa de preenchimento. Revisão de 30/60/90 dias para adoção e limpeza de tags/campos não usados. | Operação estável + cadência de governança ativa | Gestão comercial |

### 3 · A tabela de-para v3 (com status e contorno hoje na WorkSales)

Quase nenhuma linha é “copiar”. Cada linha abaixo traz o desenho ideal **e como aplicar hoje na WorkSales** sem travar a operação.

| No CRM de origem (bagunçado) | Desenho ideal (boas práticas) | Como aplicar hoje na WorkSales (status + contorno) |
| --- | --- | --- |
| Coluna *“No-show”* | Evento `call_no_show` + campo `resultado_ultima_call` + `qtd_no_shows` + tarefa remarcar; card permanece em *Call agendada*. | **[Contorno hoje]** Nota/atividade padronizada `[NO-SHOW]` + campos de card `resultado_ultima_call` e `qtd_no_shows` + tarefa de remarcação. |
| Coluna *“Reagendou”* | Evento `call_reagendada` + nova tarefa com a nova data; card permanece na mesma coluna. | **[Contorno hoje]** Nota/atividade `[REAGENDADO]` + atualizar campo `data_call` no card + nova tarefa. |
| Coluna *“MQL”* ou *“SQL”* na pipeline | Remover como coluna; usar `ciclo_vida` no contato + coluna de marco comercial objetivo (ex.: *Qualificado* / *Call agendada*). | **[Existe diferente]** Renomear coluna para o marco comercial e mapear `journey_stage` em ordem crescente (`lead` → `mql` → `sql` → `opportunity`). |
| Pipeline por campanha ou produto com mesmo processo | Consolidar na pipeline do processo comercial + campo `produto_oferta` + tag cumulativa `campaign_prd_*` + campo de campanha + segmento. | **[Existe hoje]** Consolidar no `source_pipeline` de destino e carregar produto/campanha como campos de card + tags. |
| Coluna *“Meta Ads”* (origem como coluna) | Campos nativos de origem/UTMs do card; card nasce em *Novo*. Sem tag `origem_meta_ads`, que duplicaria a origem. | **[Existe hoje]** Mapear origem/UTMs na importação, sem duplicar em tag; validar atribuição na lista e no relatório. |
| Coluna *“Follow-up”* / *“Ligar”* | Tarefa com dono e prazo; card fica na coluna do marco atual. | **[Existe hoje]** Manter card na etapa do marco e criar tarefa com prazo e responsável. |
| Coluna *“Aguardando cliente”* | Tarefa de follow-up com data + SLA da etapa atual. | **[Existe hoje]** Card na etapa do marco + tarefa datada; acompanhar cards parados pelo filtro de tempo na etapa. |
| Tag *“em negociação”* duplicando coluna | Descartar a tag; vale apenas a coluna. | **[Existe hoje]** Não importar a tag no `crm_import`. |
| Tag *“perdido-preço”* | Card em *Perdido* + campo `motivo_perda` = `preco_fora_orcamento` (lista fechada). | **[Existe hoje]** Importar com `status=lost` e motivo padronizado (cap. 19). |
| Campo *“valor da proposta”* no contato | Campo `amount` / `valor_proposto` no card. | **[Existe hoje]** Mapear para `amount` no payload de `deals`. |
| Campo *“faturamento”* só no card | Campo de contato com data de atualização (+ foto no card se necessário). | **[Existe hoje]** Campo personalizado de contato existe nativamente **[FATO]**, inclusive no MCP (`crm_custom_field_create` com `entity_type: "contact"`). Criar `faturamento_faixa` no contato, com data de atualização. |
| Campo texto livre *“status”* (40 grafias) | Lista fechada ou ciclo de vida com tabela de tradução aprovada. | **[Existe hoje]** Traduzir todas as grafias na planilha antes do `crm_import`. |
| Coluna *“Cliente”* na pipeline de vendas | `ciclo_vida` = Cliente + card em *Ganho* + card novo na pipeline de Onboarding. | **[Existe diferente]** Marcar card de vendas como `won` (atualiza `journey_stage`) e criar card na pipeline `[CS] Onboarding`. |
| Tag *“comprou_produtoX”* manual | Tag derivada automaticamente do gateway/pedido. | **[Existe hoje]** Cruzar com gateway (ex.: Hotmart) antes de importar; criar automação pós-carga para novas compras. |
| Automações, sequências e agentes de IA antigos | Não migram: redesenhar no CRM novo, validar no piloto e ligar por último. | **[Existe hoje]** Recriar no painel da WorkSales com tudo pausado durante a carga; testar com casos reais antes de ativar. |
| Conversa/histórico sem data confiável | Arquivar fora ou marcar data de corte; nunca fabricar timestamp. | **[Existe hoje]** Importar via `messages` apenas conversas com `sent_at` real; o resto fica em arquivo consultável com data de corte. |

### 4 · Inventário do comportamento que NÃO migra automaticamente

Em toda migração de CRM, dados viajam em lote, mas **comportamento quase nunca migra**. Trate os 6 blocos abaixo como projetos de reconstrução antes da virada:

#### 1 · Automações e fluxos

Redesenhar já pelas boas práticas do CRM novo. Manter **100% desligadas durante a carga** para não disparar mensagens/tarefas para a base antiga. Ligar uma por vez após a reconciliação.

#### 2 · Agentes de IA

Seguindo o padrão *Microsoft Success by Design*: redefinir escopo, base de conhecimento, limites e regras de escalonamento humano. **Validar com conversas reais representativas** antes da virada e monitorar erros/handoffs nas 2–4 semanas de hipercare.

#### 3 · Templates de WhatsApp

Não são compartilhados entre contas de mensagens (Meta). Ao copiar pela Template Migration API, perdem quality rating e tier, levando **2 a 4 semanas de rampa** e passando por nova checagem de categoria (detalhes no cap. 16).

Passo a passo por cenário em [Migração de templates de WhatsApp, capítulo 15, seção 8](#templates-whatsapp).

#### 4 · Sequências / cadências

Contatos no meio de uma cadência não migram “no passo 3 de 7”. Decida por segmento quem termina a régua no CRM antigo e quem entra limpo numa sequência nova após a virada.

#### 5 · SLA (1ª resposta × etapa)

Separe **SLA de 1ª resposta** (inbox, ativo hoje na WorkSales) de **SLA de permanência na etapa**. Na carga de cards legados, defina explicitamente se o relógio zera na data da migração ou preserva a data original, sem isso, dezenas de cards antigos disparam falso estouro no dia 1.

#### 6 · Distribuição e roteamento

Regras de round-robin, capacidade por vendedor, filas de atendimento e privacidade por canal precisam ser recriadas e testadas com 1 lead real antes de apontar formulários, webhooks e WhatsApp para a WorkSales.

### 5 · Plano de Rollback concreto e Gate formal de Go/No-Go

#### **[Rollback concreto (obrigatório)]**

“Assumido por escrito” sem procedimento **não é rollback**. Antes da virada, deixe prontos estes 3 itens:

- **1. Snapshot e rastreio:** backup completo exportado do CRM antigo (pré-freeze) + lista de `external_id` / lote carregado na WorkSales.
- **2. Gatilhos objetivos de acionamento:** divergência > 2% em valor/contagem sem explicação, quebra de roteamento de canal (mensagens caindo no provedor antigo) ou disparo indevido de automação/IA em massa.
- **3. Janela e ação de retorno (24–48h):** definir janela máxima de decisão (alinhada ao padrão de mercado Pipedrive 48h / HubSpot Revert), quem tem autoridade para acionar e como retomar operação na origem sem perder o delta (e validar antes se a WorkSales oferece reversão de lote no ambiente: **[A CONFIRMAR]**; se não houver, rollback = não virar ou voltar a operar na origem).

#### **[Gate formal de Go/No-Go]**

A virada só acontece quando o **Dono formal do Go/No-Go** (nomeado no passo 1) marca **OK** nos 8 critérios abaixo na véspera do cutover:

- **Dono do Go/No-Go:** ___________________________ (Ops / Liderança)
- **Janela de freeze / delta:** ___/___ das ___h às ___h
- **Decisão:** [ ] GO (virar) · [ ] NO-GO (corrigir e reagendar)

Regra Microsoft Success by Design: revisão de prontidão é *quality gate*, não formalidade. Se qualquer critério crítico falhar, adie a virada.

### 6 · Os 8 critérios de aceite do Go/No-Go

- **Contagens e somas batem** antes/depois por pipeline, coluna, tag, responsável e valor, ou toda diferença está explicada e aprovada linha a linha.
- **Teste de 1 registro + amostra piloto aprovados na tela** pelo time comercial, incluindo os casos feios.
- **Deduplicação pré e pós-carga concluída** (com regra de sobrevivência aplicada e exceções resolvidas via `merge_contacts`).
- **Nenhum card aberto sem responsável e sem próxima tarefa** (com dono e prazo) e SLA de cards legados tratado.
- **Ciclo de vida coerente:** nenhum cliente virou lead e `journey_stage` sem regressão nas colunas.
- **Consentimento e canais validados:** opt-out/supressão ativos desde o dia 1, prova de opt-in migrada e roteamento de WhatsApp/Instagram/e-mail testado (cap. 16).
- **Comportamento reconstruído e validado:** automações, agentes de IA, sequências e distribuição testados com casos reais e desligados durante a carga.
- **Delta planejado e rollback concreto pronto** (snapshot + gatilho + janela de 24–48h + dono do acionamento).

<a id="pontos-cegos"></a>

### 7 · Os 4 pontos cegos da virada (Dia D / Cutover)

São os problemas que costumam estourar na primeira semana depois da virada. Cada um precisa de regra escrita **antes** do Dia D.

| Ponto cego | O que quebra na semana 1 | O que precisa estar definido antes do Dia D |
| --- | --- | --- |
| **1 · Deduplicação e o 9º dígito do Brasil** | O mesmo contato entra com e-mail no gateway, com o 9º dígito no formulário, sem o 9º dígito no webhook da Meta e só com o @ no Instagram. Vira contato duplicado e disparo duplicado. | Normalização para E.164 antes da importação, chave de merge explícita (telefone normalizado × e-mail) e teste com número brasileiro real. |
| **2 · Corte do Dia D: vivos × histórico × arquivo morto** | Importar 3 anos de cards perdidos na pipeline ativa, ou perder a data original, distorce os gráficos do mês 1. | Regra dos 3 baldes: vivos entram abertos com tarefa; histórico entra ganho/perdido preservando a data original; arquivo morto fica só em CSV de backup. |
| **3 · Virada de webhooks de gateway** (Hotmart, Kiwify, Stripe, Asaas) | Compra, reembolso ou chargeback continua indo só para o CRM antigo, ou duplica card quando o lead gera Pix e depois paga no cartão. | 3 a 7 dias em modo sombra, testando os 5 eventos críticos antes de desligar a ferramenta antiga. |
| **4 · “Lead já tem dono” na distribuição** | Lead da carteira do Closer A preenche novo formulário ou responde campanha e cai no rodízio para o Closer B. Briga comercial no dia 1. | Regra explícita de quando respeita o dono atual e quando redistribui, antes de ligar o rodízio. |

#### 1 · Deduplicação e o “9º dígito” do Brasil (e-mail × telefone × Instagram)

**[FATO]** A documentação da Meta sobre telefones da Cloud API diz: “For Brazil and Mexico, the extra added prefix of the phone number may be modified by the Cloud API. This is a standard behavior of the system and is not considered a bug.” Ou seja, para números do Brasil a Cloud API pode alterar o prefixo extra (o 9º dígito), e isso é comportamento padrão. Relatos no fórum de desenvolvedores da Meta mostram o efeito prático: mensagem recebida com `messages[].from` ou `wa_id` sem o 9º dígito (`55 + DDD + 8 dígitos`) para um número que a pessoa cadastrou com o 9.

O mesmo contato pode chegar assim:

| Origem | Como o identificador chega |
| --- | --- |
| Gateway de pagamento | Muitas vezes só o e-mail |
| Formulário | `+55 DDD 9XXXX-XXXX`, com o 9º dígito |
| Webhook da Meta (WhatsApp) | `wa_id` que pode vir sem o 9º dígito |
| Instagram | Só o `@usuario` |

| Errado | Certo |
| --- | --- |
| Importar telefones como vieram de cada sistema e comparar número por igualdade exata de texto. | Saneamento e **normalização obrigatória para E.164** antes de subir (`+55` + DDD + número), com e-mail em minúsculas e sem espaços. |
| Deixar o sistema “resolver” duplicatas depois da carga. | Definir antes a **chave de merge**: telefone normalizado como chave principal, e-mail como segunda chave, e regra para o caso com e sem 9º dígito (tratar `55DDD9XXXXXXXX` e `55DDDXXXXXXXX` como o mesmo celular quando o DDD e os 8 dígitos finais batem). |
| Subir a base completa e descobrir a duplicata quando o Flow Builder dispara duas vezes. | Teste de deduplicação com um número brasileiro real antes da carga completa: cadastrar pelo formulário com o 9, mandar mensagem no WhatsApp e conferir se caiu no mesmo contato. Depois da carga, rodar a deduplicação pós-carga do passo 8. |

**[FATO] Importação na WorkSales, pelo MCP:** `crm_import_contacts_start` exige `full_name` e e-mail ou telefone com DDI; o telefone vai em `phone_e164`. Também aceita `external_id`, `owner_email`, `created_at` (ISO), `tags` e campos personalizados, e `contatos_existentes` define o que fazer com contato que já existe: `preserve` (padrão), `fill_empty` ou `update`. `crm_contact_create` reutiliza o contato se ele já existir. **[A CONFIRMAR]** o schema não documenta se a WorkSales trata automaticamente como o mesmo contato o celular brasileiro com e sem o 9º dígito. Por isso o teste com número real antes da carga.

#### 2 · Corte do Dia D (Cutover): a regra dos 3 baldes

| Errado | Certo |
| --- | --- |
| Importar 3 anos de cards perdidos na pipeline ativa, ou importar tudo com a data de hoje. Isso distorce os gráficos de conversão, ciclo e volume do mês 1. | Separar a base em 3 baldes antes de importar. |

| Balde | O que entra | Como entra |
| --- | --- | --- |
| **1 · Vivos** | Negociações realmente ativas, dos últimos 30 a 60 dias | Cards abertos na etapa equivalente, com dono e próxima tarefa |
| **2 · Histórico** | Ganhos e perdidos relevantes | Já fechados, preservando `created_at` e a data de fechamento, se suportada, para manter as séries históricas íntegras |
| **3 · Arquivo morto** | Inativos antigos e lixo | Só em CSV de backup / BI, fora do CRM ativo |

**[FATO]** Na importação de contatos pelo MCP, `created_at` (ISO) é aceito por contato. **[A CONFIRMAR]** a preservação da data de criação e da data de fechamento na importação de cards não está descrita no schema do MCP; valide no piloto de 50 a 200 registros.

#### 3 · Virada de webhooks de gateway (Hotmart, Kiwify, Stripe, Asaas) em modo sombra

| Errado | Certo |
| --- | --- |
| Desligar o CRM antigo no mesmo minuto em que liga os webhooks na WorkSales. | Rodar de **3 a 7 dias em modo sombra (paralelo)**: o gateway avisa os dois sistemas, e a WorkSales é conferida contra o gateway antes de assumir. |
| Não tratar idempotência quando o lead gera Pix e depois paga no cartão, duplicando card. | Mesmo pedido ou mesma transação avisada mais de uma vez atualiza o mesmo Card, não cria outro. Testar os **5 eventos críticos** ponta a ponta antes de desligar o CRM antigo: compra aprovada, Pix/boleto gerado, carrinho abandonado, reembolso/chargeback e assinatura inadimplente. |

**[FATO] Webhooks de entrada na WorkSales, pelo MCP:** `crm_webhook_create` cria o webhook em modo `captura` (só recebe e guarda, para mapear). `crm_webhook_mode` muda para `pausado` (guarda os envios por até 7 dias sem processar) ou `ativo`, e ativar exige um envio de teste recebido e o mapeamento salvo. No modo sombra, o modo `captura` valida **recebimento, autenticação, schema e mapeamento dos campos do payload**, sem processar nem alterar Cards. O **teste ponta a ponta**, com 1 a 3 leads de teste criando e movendo Card, roda logo depois de mudar o webhook para `ativo`, antes de abrir o tráfego de produção. Há também conexão nativa com a Hotmart (`hotmart_connection_prepare`) e leitura de vendas da Hotmart com pagas, reembolsos, chargebacks, abandonos e assinaturas (`crm_hotmart_sales_read`).

#### 4 · Regra de “Lead já tem dono” na distribuição (rodízio e passagem SDR → Closer)

| Errado | Certo |
| --- | --- |
| Ligar o rodízio automático sem definir o que acontece quando um lead que já está na carteira do Closer A preenche um novo formulário ou responde uma campanha. Ele cai no Closer B e gera conflito comercial no dia 1. | Definir a regra explícita antes da virada: **quando respeita o dono atual** (ex.: card aberto ou janela ativa de X dias) e **quando redistribui** (ex.: inativo há mais de Y dias ou novo produto de outro time). Testar com 1 lead real de cada caso antes de apontar formulários e campanhas. |

**[FATO] Distribuição na WorkSales, pelo MCP:** `crm_distribution_pipeline_save` define o time que recebe os leads novos de cada pipeline e a passagem para outro time (`none`, `meeting` ao agendar reunião ou `stage` ao chegar numa etapa), e diz que os leads que já estão na pipeline não mudam de dono. `crm_distribution_team_rules_save` define o método de cada papel (rodízio `round_robin`, peso, menos ocupado, manual) e o limite diário; a descrição cita que o resto da regra (carteira, exceções, filas, ausências) fica como está. **[A CONFIRMAR]** o schema não detalha a regra de carteira para lead que reentra; confira em Time › Distribuição e registre a regra combinada.

<a id="templates-whatsapp"></a>

### 8 · Migração de templates de WhatsApp (API oficial / Meta + MCP WorkSales)

> **Regra de ouro:** template entra na janela de preparação, **antes do Dia D**, nunca na hora da virada. **[FATO]** `automation_publish` bloqueia a publicação de fluxos que usam templates ainda não aprovados pela Meta.

#### O que o MCP da WorkSales faz hoje com templates oficiais

- **[FATO] Leitura:** `whatsapp_template_catalog_read` consulta números oficiais e templates em qualquer estado (`draft`, `pending`, `approved`, `rejected`, `paused`, `disabled`, `in_appeal`, `pending_deletion`), com conteúdo, motivo de rejeição e situação da análise da Meta. Aceita filtro por `account_id`, `status` e `query`.
- **[FATO] Rascunho:** `whatsapp_template_draft_create` cria, após confirmação humana, um rascunho no editor oficial da WorkSales, com `account_id`, `name`, `language`, `category` (`MARKETING`, `UTILITY` ou `AUTHENTICATION`) e `components` (`HEADER`, `BODY`, `FOOTER`, `BUTTONS`).
- **[FATO] Limite explícito:** o MCP **não envia nem aprova na Meta**. A revisão e o envio para análise são feitos visualmente no canal, dentro da WorkSales.
- **[FATO] Disparo:** `campaign_whatsapp_draft_save` cria só o rascunho do disparo e exige **template aprovado**. Nunca agenda nem envia: agendar e enviar é feito pela pessoa na tela de Disparos.

#### Qual cenário é o seu?

| Cenário | Situação | Caminho |
| --- | --- | --- |
| **A** | Mesma conta de mensagens (WABA), só conectando a conta existente à WorkSales | Os templates já estão lá. Auditar pela Graph API e conferir na WorkSales. |
| **B** | Passar templates de uma conta de mensagens para outra do **mesmo Meta Business** | Template Migration API, em lotes de até 500. |
| **C** | Troca de Meta Business Manager, ou limpeza de legado com muito lixo histórico | Puxar o catálogo antigo, filtrar e recriar como rascunho na WorkSales. |

**[FATO] Modelo de conta:** no modelo novo da Meta (desde 23/09/2026), os templates ficam na **conta de mensagens**, separada da conta WhatsApp (número). A migração de número entre parceiros não é suportada nesse modelo: o cliente compartilha a conta com o novo parceiro (capítulo 16). Por isso, antes de tudo, confirme se a conta de mensagens que a WorkSales vai usar é a mesma onde os templates já estão.

#### Cenário A · Mesma conta de mensagens (WABA)

**Pré-requisitos**

1. Confirmar que a conta de mensagens conectada à WorkSales é a mesma que guarda os templates do provedor antigo. Os templates vivem na conta da Meta, não no provedor.
2. Ter acesso de leitura à conta pela Graph API (token com permissão de gestão do WhatsApp Business).

**Execução**

1. Listar os templates na Meta: `GET /{version}/{waba-id}/message_templates`. **[FATO]** A referência da Meta lista, entre os campos disponíveis, `name`, `language`, `category`, `components`, `status`, `quality_score`, `rejected_reason`, `previous_category` e `correct_category`.
2. Montar o inventário: nome, idioma, categoria, status, qualidade e motivo de rejeição. Separar os que estão em uso por automação ou campanha.
3. Conferir na WorkSales com `whatsapp_template_catalog_read` se os mesmos templates aparecem, com o mesmo status.
4. Se algum template necessário não aparecer ou estiver rejeitado, recriar como rascunho com `whatsapp_template_draft_create`.

**Validação antes do Dia D**

1. Todo template usado por automação ou disparo está `approved` na WorkSales.
2. Revisar e enviar para a Meta, na tela do canal, os rascunhos criados. O MCP não faz esse envio.
3. Só depois publicar automações (`automation_publish`) e preparar disparos (`campaign_whatsapp_draft_save`).

#### Cenário B · Entre duas contas de mensagens do mesmo Meta Business

**Pré-requisitos**

1. **[FATO]** As duas contas de mensagens pertencem ao **mesmo Meta Business**. A Template Migration API só funciona entre contas do mesmo business.
2. **[FATO]** Só migram templates com status `APPROVED` e `quality_score` `GREEN` ou `UNKNOWN`.
3. **[FATO]** Conferir o limite de templates da conta de destino. No fluxo de saída de Multi-Partner via Embedded Signup, a Meta documenta que, se o destino não comportar todos, duplica só até o limite, e o restante precisa ser recriado e enviado para aprovação.
4. **[FATO]** Método de pagamento: no mesmo fluxo, a Meta documenta que, até o cliente adicionar um método de pagamento, ele não consegue enviar mensagens de template pelo app.
5. **[A CONFIRMAR]** Verificação do Business e desativar a verificação em duas etapas do número são pré-requisitos citados para migração de número, não para a cópia de templates. Confirme na documentação vigente antes de exigir.

**Execução**

1. Auditar a origem: `GET /{version}/{waba-id}/message_templates` e listar os elegíveis (aprovados, qualidade verde ou desconhecida).
2. Copiar: `POST /{destination_waba_id}/migrate_message_templates`, com `source_waba_id` obrigatório. Opcionais: `page_number` (conjuntos de 500, começando em 0), `count` (tamanho do lote, máximo 500) e `template_ids` (até 500 IDs específicos, útil para repetir os que falharam). **[FATO]** A migração não move: ela recria os templates no destino.
3. Ler a resposta: `migrated_templates` (IDs duplicados com sucesso) e `failed_templates` (mapa de ID para motivo, por exemplo “Incorrect category” ou “Formatting error - dangling parameter”).
4. Tratar `failed_templates`: corrigir categoria ou formatação e recriar como rascunho na WorkSales com `whatsapp_template_draft_create`, ou repetir a chamada com `template_ids` depois da correção.
5. Os que não eram elegíveis (rejeitados, pendentes ou de baixa qualidade) não migram: recriar como rascunho só se ainda forem necessários.

**Atenção na migração de número entre parceiros:** **[A CONFIRMAR]** a duplicação automática de templates aprovados com qualidade verde nesse fluxo não pôde ser reconferida: hoje a página da Meta sobre migração programática de número diz que ela não é suportada para contas no modelo novo e que o restante da página descreve o modelo anterior. No fluxo de saída de Multi-Partner via Embedded Signup, a Meta diz explicitamente que os templates **não** são duplicados automaticamente e que é preciso usar a Template Migration API.

**Pós-migração e validação antes do Dia D**

1. **[FATO]** Depois de duplicados, os templates passam por nova checagem de categoria, e alguns podem ficar com status `REJECTED`. Conferir com `whatsapp_template_catalog_read` filtrando `rejected` e ler o motivo.
2. **[FATO]** A qualidade não é copiada: os duplicados começam com qualidade `UNKNOWN` nas primeiras 24 horas, e depois uma nova nota é gerada se houver dados suficientes. O capítulo 16 registra a rampa de 2 a 4 semanas.
3. Corrigir e reenviar os rejeitados como rascunho, e fazer a revisão e o envio visual na tela do canal. O MCP só cria rascunho.
4. Esperar a aprovação da Meta antes de publicar automações (`automation_publish`) e preparar disparos (`campaign_whatsapp_draft_save`).

#### Cenário C · Troca de Meta Business Manager ou limpeza de legado

**Pré-requisitos**

1. Acesso de leitura à conta de mensagens antiga pela Graph API, para exportar o catálogo antes de perder o acesso.
2. Conta de mensagens de destino conectada à WorkSales, com o `account_id` identificado.
3. **[FATO]** Entre Meta Business diferentes, a Template Migration API não se aplica: ela só funciona dentro do mesmo business. O caminho é recriar.

**Execução**

1. Puxar o catálogo antigo: `GET /{version}/{waba-id}/message_templates`, com nome, idioma, categoria, componentes, status, qualidade e motivo de rejeição.
2. Filtrar só o que performa e ainda é usado por automação, cadência ou campanha. Descartar duplicados, campanhas encerradas e rejeitados antigos.
3. Limpar antes de recriar: conferir variáveis, categoria correta e botões.
4. Subir os rascunhos na WorkSales com `whatsapp_template_draft_create`, um por template, cada um com confirmação humana.
5. Revisar e enviar para a Meta na tela do canal, com antecedência.

**Validação antes do Dia D**

1. `whatsapp_template_catalog_read`: todos os templates necessários em `approved`; tratar `rejected` pelo motivo de rejeição.
2. Só então publicar automações (`automation_publish`) e preparar disparos (`campaign_whatsapp_draft_save`).

<a id="receita-pos-virada"></a>

### 9 · Pós-virada: visão 360° de receita (receita líquida, renovação e governança)

A virada entrega o CRM novo. A receita depois dela depende de três coisas que costumam ficar de fora do plano de migração: separar receita líquida de bruta, ter um motor de renovação e expansão, e manter a disciplina do time nas primeiras semanas.

<a id="receita-liquida"></a>

#### 1 · Receita líquida × receita bruta: reembolso, chargeback, cancelamento e inadimplência

| Errado | Certo |
| --- | --- |
| Tratar “venda ganha no checkout” como receita definitiva. Em negócios digitais (Hotmart, Kiwify, Guru, Stripe, Asaas, Pix/boleto parcelado), isso infla o painel comercial e a comissão do closer quando há reembolso na garantia ou parcela atrasada. | Registrar cada evento financeiro depois da venda e separar receita bruta de receita líquida no BI e na apuração de comissão. |

**[RECOMENDAÇÃO]** Como desenhar na migração:

- **Destino de cada webhook financeiro** (`reembolso`, `chargeback`, `assinatura_cancelada`, `parcela_atrasada`): atualizar o campo de estado financeiro no Contato (ex.: `status_cliente_prd`: `ativo`, `inadimplente`, `cancelado`, `reembolsado`) e registrar o acontecimento como evento. Seguindo a regra do capítulo 9, estado atual = campo. Se quiser marcar o marco de forma cumulativa, a tag só é adicionada e nunca removida.
- **Inadimplência ou falha de pagamento recorrente:** abrir automaticamente um **Card novo** na pipeline de **Cobrança / Recuperação**, sem reabrir o Card comercial antigo. O desenho de referência é o template *[Financeiro] Recuperação / Inadimplência* do catálogo (capítulo 19), em que o Card é a fatura ou parcela em atraso.
- **Reembolso, chargeback ou estorno:** registrar status e motivo para separar receita bruta de líquida e ajustar a comissão.

**[FATO]** O status do Card no MCP tem três valores: `open`, `won` e `lost` (`crm_opportunity_list`). As métricas de vendas somam `won_amount` e `won_count` (`crm_metrics_read`), sem métrica própria de estorno. A leitura de vendas da Hotmart separa reembolsos, chargebacks, canceladas e assinaturas (`crm_hotmart_sales_read`). **[A CONFIRMAR]** se o painel nativo da WorkSales tem status próprio de estorno/reembolso que desconte a venda ganha, ou se a receita líquida sai por campo/evento + BI.

<a id="renovacao-ltv"></a>

#### 2 · Motor de renovação, expansão e LTV (escada de valor sem misturar CS com vendas)

Em negócios digitais (low ticket → mentoria → renovação → mastermind), parte relevante da margem está na segunda e na terceira compra.

- **[RECOMENDAÇÃO] Regra arquitetural,** alinhada às passagens de bastão do [capítulo 11](#handoffs): **não transformar a pipeline de Onboarding/CS em pipeline de venda de renovação**.
- **Gatilho prático:** faltando **60 a 90 dias** para o vencimento da mentoria ou anuidade (campo de data de renovação no Contato ou no Card de CS), ou ao atingir um marco de resultado ou NPS alto no CS, uma automação abre um **Card novo** na pipeline de **Renovação / Expansão**. O Card já leva o produto atual, os entregáveis concluídos e as notas do CS para o closer ou account.
- O desenho de referência é o template *[CS] Renovação & Upsell (Expansão)* do catálogo (capítulo 19): a primeira etapa é “Mapeado”, quando faltam 60 a 90 dias para o vencimento, com um Card por ciclo de renovação.

<a id="governanca-pos-virada"></a>

#### 3 · Governança, adoção do time e critério de desligamento do CRM antigo (semanas 1 a 4 pós-virada)

Migração técnica perfeita morre em 15 dias sem disciplina operacional. O passo 10 do processo (hipercare de 2 a 4 semanas) ganha estas regras:

- **SLA de primeiro atendimento** monitorado por canal e por time.
- **Ritual semanal de higiene de pipeline** (15 a 30 minutos, nas semanas 1 a 4): zerar Cards sem próxima tarefa, auditar Cards parados acima do SLA da etapa, revisar motivos de perda genéricos (“outros” ou vazio) e confirmar que toda conversa comercial sai pela Inbox oficial.
- **Sinal verde para desligar o CRM antigo:** só cancelar a assinatura anterior depois de 14 a 30 dias de operação estável, confirmando:
  1. 100% dos webhooks novos caindo na WorkSales, sem perda;
  2. templates e agentes validados;
  3. histórico e backup exportados e arquivados fora do CRM antigo;
  4. time operando 100% na WorkSales, sem voltar ao sistema anterior.

<a id="canais"></a>
