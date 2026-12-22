> **Neste arquivo:** 1 · A história da Maria, página por página · 2 · “Não dá para resolver só com campo?” · 3 · Como implementar no WorkSales (desenho para o time técnico) · 4 · Em que ordem entregar (fases sugeridas) · 5 · Regras de bolso do evento

## 06 · Evento: o registro do que aconteceu (e como construir isso no WorkSales)

**Status: Proposta + contorno hoje**. Log de eventos imutável (histórico de eventos) é proposta de produto. Contorno hoje: atividade/nota padronizada + campo-resumo no card + campo de estado/controle (com a data, quando houver prazo). Tag só para registrar o evento, cumulativa e sem expiração (capítulo 9).

Você nunca viu um botão “evento” na maioria dos CRMs porque ele costuma estar escondido com outro nome: histórico, linha do tempo, atividades. Aqui vai a explicação simples primeiro, e depois o desenho completo para pedir ao time técnico.

> **Em resumo:** O **evento** é o registro histórico do que já aconteceu, com data e hora, e não deve ser editado (ex.: “terça, 14h, a Maria faltou na call”). O campo mostra o estado atual (“última call: compareceu”); o histórico de eventos guarda todas as ocorrências. A tarefa é o que ainda falta fazer; o evento é o que já foi feito ou aconteceu. Para fixar: o campo é a foto do estado atual; o evento é o histórico completo.

> **Regra de bolso:** se já aconteceu, é evento. Se ainda vai acontecer, é tarefa. Se pode acontecer de novo amanhã, não é etapa. E o nome do acontecimento vai no passado: “pagamento aprovado”, não “pagar”.

### 1 · A história da Maria, página por página

Maria quer entrar numa mentoria cara (high ticket). Repare que, em cada passo, cinco coisas diferentes se mexem, e cada uma mora no seu lugar:

- **Evento** = o acontecimento que ficou registrado no histórico.
- **Campo** = o valor atual resumido.
- **Etapa / coluna** = onde o card está no processo.
- **Tarefa** = o próximo passo com dono e prazo.
- **Ciclo de vida** = o nível da Maria na relação com a empresa.

**[Passo 1 · Segunda, 9h]**

#### Maria responde o formulário de aplicação

- **Evento:** “Maria respondeu o formulário da mentoria”, com as respostas e a nota dela guardadas junto.
- **Campo:** nota da aplicação = 8 (campo do card).
- **Card / etapa:** o card nasce na etapa *Aplicação recebida*.
- **Tarefa:** “Analisar a aplicação da Maria, hoje até 13h”.
- **Ciclo de vida:** ela já entra como **MQL** (marketing aprovou pelo formulário). Não precisa “passar” por Lead.

**[Passo 2 · Segunda, 9h05]**

#### Maria chama no WhatsApp

- **Evento:** “Maria mandou mensagem” e “sessão do WhatsApp aberta”.
- **Campo:** “sessão expira em: terça, 9h05” e “última conversa: agora”.
- **Card / etapa:** não muda de etapa. Sessão aberta é relógio, não progresso.
- **Tarefa:** “Responder a Maria dentro da janela”.
- **Ciclo de vida:** continua MQL.

**[Passo 3 · Segunda, 11h]**

#### Call marcada para terça, 14h

- **Evento:** “Call foi agendada para terça, 14h”. Atenção: isso **não** quer dizer que ela compareceu, comparecer ainda não aconteceu.
- **Campo:** “data da call: terça, 14h”.
- **Card / etapa:** avança para *Call agendada* (neste funil, agendar é um marco de verdade).
- **Tarefa:** “Fazer a call com a Maria, terça, 14h” + lembretes automáticos.
- **Ciclo de vida:** vira **SQL** (neste funil, vendas aceitou e qualificou a Maria ao marcar a conversa; SQL é a decisão de vendas, não o agendamento em si, capítulo 7).

**[Passo 4 · Terça, 14h]**

#### Maria não aparece (no-show)

- **Evento:** “Maria deu no-show na call das 14h”.
- **Campo:** “resultado da última call: no-show” e “faltas: 1”.
- **Card / etapa:** **não muda de etapa**: continua em *Call agendada*. Faltar não é avançar nem voltar; é só um fato que aconteceu.
- **Tarefa:** nasce sozinho: “Remarcar com a Maria, hoje até 18h”.
- **Ciclo de vida:** continua SQL. Faltar não rebaixa ninguém.

**[Passo 5 · Terça, 16h]**

#### Maria pede desculpa e remarca

- **Evento:** “Maria reagendou a call para quinta, 10h”.
- **Campo:** “resultado da última call: reagendou”; “faltas” continua 1, o contador não zera, porque a falta aconteceu de verdade.
- **Card / etapa:** continua em *Call agendada*.
- **Tarefa:** nova tarefa “Call com a Maria, quinta, 10h”.
- **Ciclo de vida:** SQL.

**[Passo 6 · Quinta, 10h]**

#### Maria comparece e qualifica

- **Evento:** “Call realizada, Maria compareceu e qualificou”.
- **Campo:** “resultado da última call: compareceu”.
- **Card / etapa:** agora sim avança: *Qualificado / Proposta*. Só agora houve progresso de verdade.
- **Tarefa:** “Apresentar a proposta, em até 24h”.
- **Ciclo de vida:** SQL, a caminho de Oportunidade quando a proposta for apresentada.

**[Passo 7 · Quinta, 15h]**

#### Maria gera o boleto

- **Evento:** “Boleto gerado, mentoria, R$ 12.000, vence sábado”.
- **Campo:** “forma de pagamento: boleto”; “vencimento: sábado”.
- **Card / etapa:** avança para *Pagamento pendente*. Isso é etapa do card, **não** é ciclo de vida da pessoa.
- **Tarefa:** lembretes automáticos de vencimento.
- **Ciclo de vida:** Oportunidade. Ainda **não** é Cliente, boleto gerado não é dinheiro no caixa.

**[Passo 8 · Sexta, 10h]**

#### Pagamento aprovado

- **Evento:** “Pagamento aprovado, R$ 12.000” (quem avisa é o gateway, automaticamente, por uma mensagem entre sistemas chamada webhook).
- **Campo:** “valor fechado: R$ 12.000”; tag `comprou_mentoria` aplicada automaticamente.
- **Card / etapa:** avança para *Ganho*, e nasce um card novo, na pipeline de onboarding.
- **Tarefa:** “Dar boas-vindas e liberar acesso, hoje”.
- **Ciclo de vida:** vira **Cliente**. Só agora, com o dinheiro confirmado.

**O que essa história ensina:** o histórico de eventos guardou os 8 acontecimentos, na ordem, com data. O campo mostra só o resumo de agora. O card só avançou nos marcos. Cada evento novo pôde criar uma tarefa, aplicar uma tag ou avançar o ciclo de vida. Se tivéssemos guardado só o campo, a falta da Maria (passo 4) teria sumido da história.

#### A mesma ideia no low ticket (produto barato, sem vendedor)

1. “Checkout iniciado” → evento + lembrete de recuperação.
2. “Boleto gerado” → evento + card em *Pagamento pendente* + lembretes.
3. “Pagamento aprovado” → evento + card em *Ganho* + ciclo de vida vira Cliente + tags `cliente_wpc` e `goal_wpc_comprou`.
4. “Pagamento recusado” → evento + tarefa/mensagem “tenta outro cartão?”.
5. “Reembolso feito” → evento + tag `reembolsado`. Se era a única compra, aí sim o ciclo de vida pode sair de Cliente, por regra combinada, nunca sozinha.

#### A mesma ideia no webinar (aula ao vivo)

1. “Inscreveu-se no webinar” → evento + tag `webinar_wpc_registrado`.
2. “Entrou no webinar” → evento.
3. “Ficou até a oferta” → evento + tag `assistiu-ate-oferta` (quem fica até o preço está mais quente).
4. “Clicou no botão de compra” → evento + tarefa de abordagem rápida, se houver vendedor.

Repare: nada disso é etapa. São eventos que servem para separar quem está quente de quem só se inscreveu.

### 2 · “Não dá para resolver só com campo?”

Não dá, e o exemplo da Maria mostra o porquê. Imagine que só existe o campo “resultado da call”:

**[Terça, 14h]**

Registra no campo: **no-show**.

**[Terça, 16h]**

Escreve por cima: **reagendou**. O no-show sumiu.

**[Quinta, 10h]**

Escreve por cima: **compareceu**. Agora o campo diz que está tudo lindo, e ninguém sabe que ela faltou uma vez.

Se a Maria faltar de novo no mês que vem, sem histórico de eventos ninguém sabe se é a primeira ou a terceira falta. E a regra “faltou 2 vezes, sai do funil” vira chute. O mesmo vale para “última interação”: o campo diz *quando* foi a última tentativa, mas não diz *quantas* tentativas houve até a pessoa responder.

**Contas que só o histórico de eventos permite fazer:**

- **Taxa de comparecimento:** calls que aconteceram ÷ calls marcadas. Precisa contar cada página “call realizada” e cada página “no-show”.
- **Tentativas até responder:** quantas páginas “mensagem enviada” antes da primeira “mensagem recebida”.
- **Tempo entre boleto gerado e boleto pago:** a diferença entre as datas das duas páginas. Com um campo só, a data de gerar some quando o pagamento chega.
- **Quem fez o quê, e quando:** se um cliente reclamar “ninguém me ligou”, o histórico de eventos mostra a verdade, com data e responsável.

> **Resumo:** campo e evento não competem, trabalham juntos. O histórico de eventos guarda cada acontecimento; o campo guarda o resumo de agora (último resultado, quantas vezes, última vez), atualizado automaticamente a partir dos eventos. Campo sem histórico de eventos perde a história; histórico sem campo obriga a reler tudo para saber o estado atual.

### 3 · Como implementar no WorkSales (desenho para o time técnico)

**[Proposta de produto]** O que segue é o desenho recomendado para desenvolver, não é uma funcionalidade que já existe hoje. Para operar hoje, vá direto a “Enquanto não desenvolve” e ao [Apêndice B](#apendice-b). No fim desta parte está o que dá para simular sem desenvolver nada, e o limite de cada simulação.

#### a) O que o usuário vê

- **Aba “Histórico” (linha do tempo)** no contato e no card, com frases de gente, não códigos: “Maria deu no-show na call das 14h”, “Boleto gerado, R$ 12.000”, “Pagamento aprovado”. Cada tipo de acontecimento tem um ícone e uma cor.
- **Filtro por tipo** na linha do tempo: ver só calls, só pagamentos, só mensagens.
- **Botão “Registrar acontecimento”** para o que o sistema não viu (ex.: “cliente ligou por fora”, “compareceu ao evento presencial”). A pessoa escolhe de uma **lista fechada**: nada de digitar nome livre, senão cada um escreve de um jeito e a conta quebra.
- Nos campos do contato/card, os resumos automáticos: “faltas: 2”, “última conversa: há 3 dias”, “boletos gerados: 3”, sem ninguém digitar.

#### b) O que o sistema registra sozinho

Toda ação que já existe no WorkSales deveria registrar um evento, sem o usuário fazer nada:

`contato_criado` · `formulario_respondido` · `mensagem_enviada` · `mensagem_recebida` · `sessao_whatsapp_aberta` · `sessao_whatsapp_expirada` · `card_criado` · `coluna_mudou` (de onde para onde) · `tag_aplicada` · `call_agendada` · `call_realizada` · `call_no_show` · `call_reagendada` · `checkout_iniciado` · `boleto_gerado` · `pix_gerado` · `pagamento_aprovado` · `pagamento_recusado` · `reembolso` · `card_ganho` · `card_perdido`

Os nomes com underline são o nome interno para o sistema; na tela aparece sempre a frase humana (“Pagamento aprovado”).

#### c) A automação usando os eventos

- **Gatilho novo:** “quando acontecer X”, ex.: quando acontecer *pagamento aprovado*, quando acontecer *no-show*.
- **Condição simples sobre o detalhe que vai junto** (esse detalhe é o que o técnico chama de *metadado*): ex.: produto = mentoria; valor maior que R$ 5.000; canal = WhatsApp.
- **Ações que já existem:** mover o card de etapa, aplicar/remover tag, criar tarefa, enviar mensagem, atualizar campo, avançar o ciclo de vida.
- **Ação nova:** “registrar acontecimento”, para a automação registrar um evento personalizado (ex.: “entrou na lista de espera”).

Exemplo completo, em português claro: *quando acontecer “no-show” pela segunda vez no mesmo card → mover para Perdido com motivo “2 faltas”, aplicar a tag `no-show-2x` e avisar o closer.*

#### d) Resumos automáticos em campos (campos derivados)

Para cada tipo de acontecimento, o sistema mantém sozinho três resumos: **quantas vezes aconteceu**, **quando foi a última vez** e **há quantos dias foi**. Eles aparecem como campo normal (dá para filtrar e ordenar por eles), mas ninguém digita: quem alimenta são os eventos. É assim que nascem `qtd_no_shows`, `tentativas_contato` e `ultima_interacao` sem depender de boa vontade do vendedor.

#### e) Separar pessoas e fazer contas (segmento e relatório)

- Segmento por acontecimento: “fez X nos últimos 7 dias” (gerou boleto e não pagou), “fez X pelo menos 2 vezes” (faltou 2 calls), “nunca fez X” (nunca respondeu).
- Funil de acontecimentos: inscreveu → assistiu → ficou até a oferta → clicou → comprou, com a perda em cada passo.
- Taxas prontas: comparecimento em call, boleto pago ÷ boleto gerado, tentativas até responder, por vendedor, por origem, por produto.

#### f) Bastidores (para quem vai programar)

Em linguagem simples, com o nome técnico entre parênteses:

- **Uma tabela que só adiciona linha nova, nunca apaga nem sobrescreve** (o técnico chama isso de *append-only*). Cada linha guarda: identificador, workspace, contato, card (quando o fato é daquela negociação), tipo do acontecimento, quando aconteceu, quando foi registrado, de onde veio (manual, automação, webhook do gateway, API, WhatsApp), quem fez, e os detalhes estruturados (produto, valor, canal…).
- **Proteção contra duplicação:** se o gateway mandar o mesmo aviso duas vezes, o sistema reconhece que é o mesmo fato e não registra de novo, senão o contador, a tag e a receita dobram. (O nome técnico disso é *idempotência*: repetir o aviso não muda o resultado.)
- **Catálogo de tipos com dono:** tipos do sistema (lista acima) + tipos personalizados por workspace, cada um com nome interno, frase humana para a tela, ícone e quais detalhes aceita. Variação não vira tipo novo: “boleto da mentoria” e “boleto do curso” são o mesmo tipo `boleto_gerado`, com o produto no detalhe.
- **Porta de entrada para sistemas de fora** (API/webhook): gateway de pagamento, página de webinar e outras ferramentas registram o evento no contato certo.
- **Permissões:** quem pode registrar acontecimento manual, quem pode ver o histórico, e registro de quem registrou.
- **Erro não se apaga, se corrige:** se alguém registrou no-show por engano, cria-se um novo acontecimento de correção (“correção: a call aconteceu”) e os resumos se ajustam. Apagar um evento destruiria a confiança no histórico.
- **Privacidade (LGPD):** acontecimento de comportamento é dado pessoal, definir por quanto tempo guardar, permitir exportar o histórico de um contato e excluir quando a lei mandar.

### 4 · Em que ordem entregar (fases sugeridas)

**[Fase 1 · O essencial]**

#### Histórico de eventos funcionando

- Registrar sozinho os acontecimentos do sistema (item b)
- Linha do tempo no contato e no card, com frases humanas e filtro
- Botão “registrar acontecimento” com lista fechada
- Gatilho de automação “quando acontecer X”
- Resumos automáticos: quantas vezes + última vez

Isso já resolve no-show, boleto e pagamento sem depender de digitação.

**[Fase 2 · Abrir para fora]**

#### Personalizar e conectar

- Tipos personalizados por workspace
- Registrar acontecimento via API/webhook (gateway, webinar, ferramentas externas)
- Segmento por acontecimento (“fez X nos últimos 7 dias”, “nunca fez X”)
- Condição da automação sobre o detalhe (produto, valor)

**[Fase 3 · Medir]**

#### Relatórios de eventos

- Funil de acontecimentos
- Taxas prontas (comparecimento, boleto pago, tentativas até responder)
- Campos-resumo configuráveis (escolher quais contadores mostrar)

#### Enquanto não desenvolve: o que dá para simular hoje

| Simulação | Como fazer | Limite honesto |
| --- | --- | --- |
| Atividade padronizada | Cada acontecimento vira uma atividade registrada na hora, com tipo escolhido de lista fechada (nada de anotação com nome inventado). | Depende de a pessoa registrar; o que esquecer de anotar não existiu. E atividade foi feita para tarefa futura, então a conta de “quantas vezes” fica manual. |
| Campo-resumo no card ou contato | “Resultado da última call”, “faltas”, “última conversa” atualizados por automação ou na mão. | Mostra o agora, apaga o antes. Sem histórico de eventos, não dá para reconstruir a ordem nem o intervalo entre os fatos. |
| Tag cumulativa de marco + campo de estado | Tag cumulativa (`goal_prd_*`, `campaign_prd_*`, `webinar_prd_*`) para registrar o marco que aconteceu, nunca removida; campo de lista fechada para o estado atual (ex.: `checkout_status_prd`, `estagio_lancamento`). | A tag mostra que o marco aconteceu, mas não guarda propriedades da ocorrência nem conta repetições; o campo mostra só o agora e sobrescreve o antes. Sem histórico de eventos, não dá para reconstruir a ordem nem o intervalo entre os fatos. |

As simulações juntas seguram a operação por um tempo, mas nenhuma substitui o histórico de eventos. Elas são o curativo; a Fase 1 é o tratamento.

### 5 · Regras de bolso do evento

- **Já aconteceu?** Evento. **Ainda vai acontecer?** Tarefa com dono e prazo.
- **Pode acontecer de novo amanhã?** Então não é etapa: falta, reagendamento e tentativa se repetem.
- **Nome no passado:** “pagamento aprovado”, “call realizada”, “boleto gerado”. Se o nome é um verbo de fazer (“pagar”, “ligar”), é tarefa.
- **Detalhe vai junto, não vira tipo novo:** produto, valor e canal são detalhes do acontecimento. Um tipo para cada variação vira bagunça impossível de contar.
- **Evento não se edita:** se houver erro, registre a correção como evento novo.
- **Todo acontecimento importante pode disparar uma automação:** criar tarefa, aplicar tag, mover o card, avançar o ciclo de vida.

**Para quem quer aprofundar: como os CRMs de referência fazem isso**

| CRM | O que existe | Leitura |
| --- | --- | --- |
| **HubSpot** | Duas camadas de registro: (1) atividades na linha do tempo do registro, ligações, e-mails, reuniões, notas, tarefas e mensagens, com desfecho da reunião pronto (agendada, realizada, reagendada, no-show, cancelada) ([fonte](https://knowledge.hubspot.com/records/manually-log-activities-on-records)); (2) *Custom Events*: acontecimentos personalizados com detalhes próprios, enviados por API ou importação, separados dos campos do CRM ([fonte](https://knowledge.hubspot.com/reports/create-custom-events?is_listing=false)). (3) *Marketing Events*, que é outra coisa: um **objeto** do CRM para o evento em si (webinar, aula ao vivo, imersão), com o status de participação de cada contato (inscrito, compareceu, cancelou, não compareceu). Chega automático por integrações como Zoom e Eventbrite, ou manual, por API ou workflow. Já o *Custom Event* é o **stream** de comportamento: cada ocorrência guarda data e propriedades e pode se repetir, mas exige configurar o schema e enviar por API, tracking ou webhook. Nenhum dos dois cria deal sozinho: eles alimentam linha do tempo, segmentos, scoring e relatórios, e quem cria deal é um workflow, integração ou pessoa ([marketing events](https://knowledge.hubspot.com/integrations/use-marketing-events)). | É o que tem “evento” como recurso de verdade: linha do tempo de atividades + acontecimento estruturado. |
| **Salesforce** | Linha do tempo de atividades e histórico de campos. Cuidado com o nome: lá, “Event” é compromisso de calendário (reunião marcada), não acontecimento. Acontecimento de comportamento (abriu e-mail, clicou, respondeu formulário) mora no módulo de marketing (Account Engagement/Pardot). | Histórico forte via atividades; o histórico de comportamento fica em outro módulo. |
| **Pipedrive** | Atividades (a tarefa agendada) + histórico de mudanças no detalhe do card e do contato: mudança de etapa, de valor, de tag e de campo, com data e usuário ([fonte](https://support.pipedrive.com/en/article/deal-detail-view)). | Não tem um objeto “acontecimento” como o do HubSpot: o histórico é formado pelas mudanças registradas + atividades. |

Tradução dos termos técnicos usados neste capítulo: **append-only** = só adiciona linha nova, nunca apaga nem sobrescreve. **Metadado** = detalhe que vai junto com o acontecimento. **Idempotência** = se o aviso repetir, não duplica. **Webhook** = mensagem automática que um sistema manda para o outro quando algo acontece. **Campo derivado** = resumo calculado automaticamente a partir dos eventos.

<a id="ciclo"></a>
