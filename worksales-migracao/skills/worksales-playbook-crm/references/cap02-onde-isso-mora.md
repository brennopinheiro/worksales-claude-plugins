> **Neste arquivo:** Árvore de decisão: as 6 perguntas · Treine com os casos que mais geram confusão · Nível fácil, o básico da pipeline · Nível médio, campo, evento e ciclo de vida · Nível difícil, os casos que enganam

## 02 · Teste rápido: onde isso mora?

**Status: Conceito universal · aplica hoje**. Árvore de decisão e quiz funcionam em qualquer CRM. Quando a resposta der Evento ou Ciclo de vida, aplique o contorno dos capítulos 6 e 7.

Seis perguntas, nesta ordem. A primeira que responder “sim” decide. Use antes de criar qualquer coluna, tag ou campo novo.

> **Na prática:** Quando chegar uma informação nova e não estiver claro onde guardá-la, responda às perguntas da árvore na ordem. A primeira resposta “sim” indica o objeto certo. Depois, treine o time no quiz: são 29 casos reais, do fácil ao difícil, com placar.

### Árvore de decisão: as 6 perguntas

Responda na ordem. A primeira resposta “sim” decide o objeto. Se a resposta for “não”, passe para a próxima pergunta.

#### Pergunta 1 de 6: É o maior marco que esta pessoa já atingiu na relação com a empresa?

*Lead, MQL, SQL, Oportunidade, Cliente, vale para a pessoa, persiste entre funis e só avança. Ex.: “virou MQL pelo formulário”, “já é cliente”.*

**Se sim:** → Ciclo de vida (campo do contato)

Campo ordenado do contato, derivado de marcos das pipelines por automação, várias colunas apontam para o mesmo estágio. Não é coluna (a pessoa pode ter vários cards) nem tag (é único e ordenado). Veja o capítulo 7.

**Se não:** próxima pergunta.

#### Pergunta 2 de 6: É um estado único e ordenado do processo?

*O card está aqui OU ali, nunca nos dois, e existe um “antes” e um “depois” claros. Ex.: Qualificado → Proposta → Negociação.*

**Se sim:** → Coluna (estágio)

Escreva a especificação da coluna: definição, critério de entrada/saída verificável, probabilidade, SLA, campos obrigatórios e tarefas automáticas. Se passar de 7 colunas abertas, provavelmente algo aí não é coluna.

**Se não:** próxima pergunta.

#### Pergunta 3 de 6: Pode ter vários ao mesmo tempo e serve para agrupar?

*A pessoa pode ter comprado o curso X, ter pegado o ebook de automação e estar na campanha de novembro, tudo junto, sem ordem.*

**Se sim:** → Tag (ou campo multi-select)

Use tag com prefixo de categoria (`cliente_prd`, `goal_prd_*`, `campaign_prd_*`…). Se precisar de opções fechadas e governança rígida, prefira campo multi-select. Tag é cumulativa: só é adicionada, nunca removida e nunca expira (capítulo 9). Estado que muda vai para campo.

**Se não:** próxima pergunta.

#### Pergunta 4 de 6: É um valor que você vai filtrar, somar, obrigar ou reportar?

*Número, data, lista fechada, sim/não. Ex.: valor proposto, motivo de perda, faturamento, data da call.*

**Se sim:** → Campo personalizado

Decida a entidade com o teste: “se comprar outro produto amanhã, continua o mesmo?” Sim → contato. Não → card. Lista fechada para reportar; texto livre só para detalhe.

**Se não:** próxima pergunta.

#### Pergunta 5 de 6: É algo que alguém precisa fazer até uma data?

*Tem verbo, responsável e prazo. Ex.: ligar para remarcar, mandar a proposta, fazer follow-up amanhã.*

**Se sim:** → Tarefa / atividade

Crie a tarefa com responsável e prazo, e garanta que todo card aberto sempre tenha uma próxima tarefa. Tarefa concluída gera a próxima ou avança a coluna.

**Se não:** próxima pergunta.

#### Pergunta 6 de 6: Já aconteceu e você só quer histórico ou métrica?

*Entrou no funil, foi contatado, abriu sessão no WhatsApp, deu no-show, reagendou, gerou boleto.*

**Se sim:** → Evento / histórico

Registre na timeline. Se precisar reportar, adicione campo de data ou contador ao lado (ex.: qtd_no_shows, ultima_tentativa_em), sem transformar o evento em coluna.

**Se não:** veja o resultado abaixo.

> #### Não é nenhum dos seis?
>
> Então provavelmente é um **segmento** (consulta salva sobre tags/campos/estágio) ou uma **automação** (reação a uma mudança). Se não for nem isso, questione se a informação precisa existir.

### Treine com os casos que mais geram confusão

29 casos em 3 níveis. Clique onde cada coisa mora, a explicação indica o objeto certo do CRM, e o placar conta só a primeira resposta de cada caso.

**Placar:** no HTML, o quiz é interativo e conta só a primeira resposta de cada caso. Abaixo, os 29 casos com alternativas, gabarito e justificativa.

### Nível fácil, o básico da pipeline

#### 1. “Ligar amanhã às 10h para a Maria”

Alternativas:

- a) Etapa / coluna
- b) Tag
- c) Tarefa
- d) Evento

**Gabarito:** c) Tarefa

**Justificativa:** Tem verbo, dono e prazo, e ainda vai acontecer: é tarefa. Nunca vira coluna “Follow-up”.

#### 2. “Cliente VIP”

Alternativas:

- a) Etapa / coluna
- b) Campo de perfil do contato + segmento
- c) Tarefa
- d) Evento

**Gabarito:** b) Campo de perfil do contato + segmento

**Justificativa:** Perfil e segmento não são tag (capítulo 9). VIP é um valor de perfil do contato, que pode mudar, então mora em campo do contato (ex.: nivel_cliente = vip) e vira segmento por filtro.

#### 3. “Proposta apresentada” (o cliente já viu preço e condições)

Alternativas:

- a) Etapa / coluna
- b) Tag
- c) Campo
- d) Evento

**Gabarito:** a) Etapa / coluna

**Justificativa:** É etapa: o card está aqui OU na etapa anterior, nunca nas duas, e dá para verificar se aconteceu.

#### 4. “Maria deu no-show na call das 14h”

Alternativas:

- a) Etapa / coluna
- b) Tag
- c) Tarefa
- d) Evento

**Gabarito:** d) Evento

**Justificativa:** Já aconteceu e pode acontecer de novo: evento. O card não muda de etapa; nasce uma tarefa “remarcar” e o contador de faltas sobe para 1.

#### 5. “Veio do Meta Ads” (origem do lead)

Alternativas:

- a) Etapa / coluna
- b) Campos nativos de origem / UTMs
- c) Tarefa
- d) Ciclo de vida

**Gabarito:** b) Campos nativos de origem / UTMs

**Justificativa:** Origem mora nos campos nativos de origem e UTMs do contato e do card, nunca em tag (capítulo 9) e nunca em etapa. Etapa é onde o card está no processo, não de onde o lead veio.

#### 6. “Aguardando cliente” (ele não responde há 3 dias)

Alternativas:

- a) Etapa / coluna
- b) Tag
- c) Tarefa de follow-up + prazo da etapa atual
- d) Ciclo de vida

**Gabarito:** c) Tarefa de follow-up + prazo da etapa atual

**Justificativa:** “Aguardando” não é etapa: é tarefa com data para cobrar de novo. O card continua na etapa onde estava, com prazo máximo para ficar parado.

#### 7. “Urgente / prioridade alta”

Alternativas:

- a) Etapa / coluna
- b) Campo de prioridade
- c) Tarefa
- d) Evento

**Gabarito:** b) Campo de prioridade

**Justificativa:** Urgência é um campo do card, para ordenar a fila. Se virar etapa, a pipeline passa a mostrar pressa em vez de processo.

#### 8. “Responsável pelo card: Ana”

Alternativas:

- a) Etapa / coluna
- b) Tag
- c) Campo de responsável
- d) Evento

**Gabarito:** c) Campo de responsável

**Justificativa:** Quem cuida é campo de responsável + filtro por pessoa. Etapa com nome de vendedor esconde em que ponto a venda está.

### Nível médio, campo, evento e ciclo de vida

#### 9. “Maria reagendou a call pela segunda vez”

Alternativas:

- a) Etapa / coluna
- b) Evento + nova tarefa
- c) Tag
- d) Ciclo de vida

**Gabarito:** b) Evento + nova tarefa

**Justificativa:** Cada reagendamento é um evento novo, é assim que se sabe que já foram duas vezes. O card continua em “Call agendada” e nasce uma tarefa nova.

#### 10. “Sessão do WhatsApp aberta (expira amanhã 9h)”

Alternativas:

- a) Etapa / coluna
- b) Evento + campo com a hora que expira
- c) Tag
- d) Tarefa

**Gabarito:** b) Evento + campo com a hora que expira

**Justificativa:** Sessão aberta é relógio: abre e fecha sozinha. É registrada como evento e em campo (“expira em…”), e a automação age dentro da janela. Etapa, nunca.

#### 11. “Boleto gerado, R$ 497, vence sexta”

Alternativas:

- a) Etapa / coluna
- b) Tag
- c) Evento
- d) Ciclo de vida

**Gabarito:** c) Evento

**Justificativa:** Gerar boleto é um fato que aconteceu: evento, com valor e vencimento como detalhes. O card pode ir para “Pagamento pendente”, mas a pessoa ainda não é Cliente.

#### 12. “Pagamento aprovado pelo gateway”

Alternativas:

- a) Evento + card vai para Ganho + ciclo de vida vira Cliente
- b) Tag
- c) Tarefa
- d) Só campo

**Gabarito:** a) Evento + card vai para Ganho + ciclo de vida vira Cliente

**Justificativa:** É o evento mais importante: ele move o card para Ganho, avança o ciclo de vida para Cliente, aplica a tag de compra e cria o card de onboarding, tudo por automação.

#### 13. “Faturamento da empresa dela: R$ 30–50 mil/mês”

Alternativas:

- a) Campo do contato
- b) Campo do card
- c) Tag
- d) Etapa / coluna

**Gabarito:** a) Campo do contato

**Justificativa:** É da pessoa/empresa dela e continua valendo na próxima oferta: campo do contato (com data de atualização). No card, some quando a negociação fecha.

#### 14. “Valor da proposta: R$ 12.000”

Alternativas:

- a) Campo do contato
- b) Campo do card
- c) Tag
- d) Evento

**Gabarito:** b) Campo do card

**Justificativa:** É desta negociação: campo do card. No campo do contato, a proposta do próximo produto escreveria por cima e apagaria esta.

#### 15. “Assistiu ao webinar até a oferta”

Alternativas:

- a) Etapa / coluna
- b) Evento + tag cumulativa de marco (webinar_prd_assistiu_completo)
- c) Tarefa
- d) Ciclo de vida

**Gabarito:** b) Evento + tag cumulativa de marco (webinar_prd_assistiu_completo)

**Justificativa:** Aconteceu e tem data: evento. A tag cumulativa de marco (webinar_prd_*) registra que aconteceu e nunca é removida; quem guarda a história completa é o histórico de eventos.

#### 16. “Virou MQL pelo formulário de qualificação”

Alternativas:

- a) Etapa / coluna
- b) Tag
- c) Ciclo de vida
- d) Tarefa

**Gabarito:** c) Ciclo de vida

**Justificativa:** MQL é ciclo de vida: nível da pessoa, único e que só avança. Etapa “MQL” na pipeline duplicaria isso e quebraria quando a pessoa tiver dois cards.

### Nível difícil, os casos que enganam

#### 17. “Cliente do curso barato entrou no funil da mentoria”

Alternativas:

- a) Ciclo de vida volta para Lead
- b) Ciclo de vida continua Cliente; a jornada da mentoria vive no card novo
- c) Aplica tag e apaga o histórico
- d) Card volta para a primeira etapa do curso

**Gabarito:** b) Ciclo de vida continua Cliente; a jornada da mentoria vive no card novo

**Justificativa:** Ciclo de vida não regride: quem já é Cliente continua Cliente. Na mentoria ela pode ser SQL ao mesmo tempo, isso fica no card novo (ou num campo “jornada da mentoria”).

#### 18. “Perdido por preço”

Alternativas:

- a) Etapa própria “Perdido – preço”
- b) Etapa “Perdido” + campo “motivo da perda: preço”
- c) Tag
- d) Evento apenas

**Gabarito:** b) Etapa “Perdido” + campo “motivo da perda: preço”

**Justificativa:** A etapa é só “Perdido”. O motivo é um campo com lista fechada, senão cada um escreve de um jeito (“caro”, “sem grana”) e ninguém consegue contar.

#### 19. “Pediu para sair do WhatsApp (opt-out)”

Alternativas:

- a) Etapa / coluna
- b) Privacidade nativa da WorkSales (crm_contact_privacy)
- c) Tarefa
- d) Apagar o contato

**Gabarito:** b) Privacidade nativa da WorkSales (crm_contact_privacy)

**Justificativa:** Opt-out e consentimento ficam na privacidade nativa da WorkSales (crm_contact_privacy): descadastro de marketing ou de canal, registrado na linha do tempo. Não é tag (capítulo 9). Não é etapa, não é ciclo de vida, e opt-out se respeita sempre.

#### 20. “Em pagamento” como nível da pessoa

Alternativas:

- a) É ciclo de vida
- b) É etapa do card; a pessoa só vira Cliente com pagamento confirmado
- c) É tag permanente
- d) É tarefa

**Gabarito:** b) É etapa do card; a pessoa só vira Cliente com pagamento confirmado

**Justificativa:** Pagamento pendente é onde o card está, não o nível da pessoa. Boleto gerado não é dinheiro no caixa: ciclo de vida Cliente só com pagamento aprovado.

#### 21. “Segunda compra do mesmo cliente”

Alternativas:

- a) Ciclo de vida sobe para “Cliente 2x”
- b) Evento + card novo + tag do novo produto
- c) Sobrescreve a primeira compra no campo
- d) Card volta para o início da pipeline antiga

**Gabarito:** b) Evento + card novo + tag do novo produto

**Justificativa:** Cada compra é um evento e um card próprio. O ciclo de vida continua Cliente (não existe “mais cliente”); o que cresce é o histórico e o total comprado.

#### 22. “Aniversário do contato: 12 de março”

Alternativas:

- a) Evento
- b) Campo do contato (data)
- c) Tag
- d) Tarefa

**Gabarito:** b) Campo do contato (data)

**Justificativa:** Aniversário é dado da pessoa que não muda: campo do contato. A automação pode ler essa data e criar uma tarefa/mensagem no dia, mas a data em si é campo, não acontecimento.

#### 23. “Nota da aplicação: 8 de 10”

Alternativas:

- a) Campo do card desta aplicação
- b) Campo do contato para sempre
- c) Tag
- d) Etapa / coluna

**Gabarito:** a) Campo do card desta aplicação

**Justificativa:** A nota é desta aplicação, desta negociação: campo do card. Se ela aplicar de novo no ano que vem, ganha nota nova sem apagar a antiga.

#### 24. “Link de checkout gerado para esta compra”

Alternativas:

- a) Campo do contato
- b) Campo do card + evento “checkout iniciado”
- c) Tag
- d) Ciclo de vida

**Gabarito:** b) Campo do card + evento “checkout iniciado”

**Justificativa:** O link é desta compra: campo do card. E o fato de ter iniciado o checkout é evento, é o que dispara a recuperação se ela abandonar.

#### 25. “Produto comprado: curso X”

Alternativas:

- a) Etapa / coluna
- b) Tag aplicada pelo gateway + evento do pagamento
- c) Tarefa
- d) Campo digitado pelo vendedor

**Gabarito:** b) Tag aplicada pelo gateway + evento do pagamento

**Justificativa:** Quem aplica essa tag é a automação, quando o gateway avisa “pagamento aprovado”. Tag de compra digitada na mão vira mentira no relatório.

#### 26. “Reativação de base: chamar de volta quem comprou há 90 dias”

Alternativas:

- a) Pipeline nova “Reativação”
- b) Campanha: segmento + tag de campanha + eventos; card na pipeline comercial normal
- c) Etapa / coluna
- d) Ciclo de vida

**Gabarito:** b) Campanha: segmento + tag de campanha + eventos; card na pipeline comercial normal

**Justificativa:** Reativação é campanha, não pipeline: público, oferta, janela e sequência definem a campanha. Quem demonstra interesse entra na pipeline normal, já na etapa certa; quem não responde fica só com tag e eventos. Só vira pipeline se for win-back permanente, com time e processo próprios.

#### 27. “Pipeline do vendedor João”

Alternativas:

- a) Pipeline nova para o João
- b) Campo de responsável + filtro por pessoa na pipeline do processo
- c) Tag
- d) Etapa / coluna

**Gabarito:** b) Campo de responsável + filtro por pessoa na pipeline do processo

**Justificativa:** Vendedor é responsável, não pipeline. Pipeline por vendedor esconde o funil da empresa e quebra a comparação entre vendedores. O certo é filtrar a pipeline do processo por responsável = João.

#### 28. “Lançamento de janeiro / Black Friday”

Alternativas:

- a) Pipeline nova para o lançamento
- b) Campanha: tag/campo de campanha + janela de tempo, na pipeline de sempre
- c) Etapa / coluna
- d) Segmento permanente sem data

**Gabarito:** b) Campanha: tag/campo de campanha + janela de tempo, na pipeline de sempre

**Justificativa:** Lançamento e Black Friday mudam oferta e prazo, não a sequência de etapas. São campanhas com janela: mede-se pelo campo/tag de campanha dentro da pipeline normal, sem criar uma pipeline por lançamento. O funil do lançamento roda no Contato. Só com recuperação humana na janela de carrinho, use a pipeline única e opcional [Vendas] Recuperação de Carrinho de Lançamentos (Opcional) (capítulo 19), com cada edição em campaign_prd_* e campanha_ativa.

#### 29. “O mesmo produto vendido no checkout automático e por vendedor no WhatsApp”

Alternativas:

- a) Uma pipeline só, porque é o mesmo produto
- b) Duas pipelines: são dois processos reais (automação em minutos × conversa com objeção)
- c) Pipeline por forma de pagamento
- d) Tag resolve tudo

**Gabarito:** b) Duas pipelines: são dois processos reais (automação em minutos × conversa com objeção)

**Justificativa:** Mesmo produto, processos diferentes: etapas, dono, ritmo e campos obrigatórios mudam, passa no teste das 6 coisas. A unidade da pipeline é o processo, não o produto: produto igual não obriga pipeline igual.

<a id="regras"></a>
