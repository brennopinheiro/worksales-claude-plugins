## 03 · Regras duras para desenhar colunas

**Status: Existe hoje**. Pipelines, colunas, probabilidades, critérios de etapa e motivos de perda existem hoje na WorkSales.

Convergência das três referências: HubSpot trabalha com probabilidade por estágio e propriedades obrigatórias por estágio; o Pipedrive recomenda nomes claros e orientados a marco (“Meeting scheduled”, “Proposal sent”) em vez de vagos (“In progress”), e menos estágios para manter foco e adoção; a Salesforce liga cada estágio a probabilidade e categoria de forecast. Traduzindo para a operação:

> **Em resumo:** Uma boa etapa é aquela em que qualquer pessoa consegue dizer, sem discutir, se o card está nela ou não. Poucas etapas, nome claro e nenhuma etapa usada para guardar tarefa, tag ou evento.

### Quantidade e nome

- **5 a 7 colunas abertas** por pipeline (máximo ~8). Mais que isso, ninguém mantém, e coluna que ninguém mantém vira ruído.
- Nome = **marco verificável**, no passado/particípio ou estado claro: *Qualificado, Proposta apresentada, Pagamento pendente, Contrato assinado*.
- Teste dos dois vendedores: se duas pessoas podem discordar sobre em qual coluna o card está, a coluna está mal definida.
- Coluna é lugar onde o card **espera** (geralmente pelo comprador). Passo de 5 minutos não é coluna.

### Nunca vira coluna

- Verbo de tarefa: *Ligar, Fazer follow-up, Mandar proposta* → tarefa
- Origem: *Meta Ads, Orgânico* → campos nativos de origem (sem duplicar em tag)
- Produto (quando há vários): → campo do card / pipeline separada
- Responsável ou time → campo de responsável
- Urgência/prioridade → campo de prioridade
- “Aguardando cliente” genérico, sem critério e sem SLA → tarefa de follow-up + prazo
- Estado técnico temporário: sessão de WhatsApp aberta, online, “respondeu” → evento + campo

<a id="funil-pipeline"></a>

### Funil de Marketing × Pipeline de CRM: por que confundir os dois nomes quebra as colunas

Muita gente chama pipeline de “funil” e, por causa disso, tenta transformar etapas de marketing e tráfego em colunas do Kanban, como *Clicou no anúncio*, *Baixou e-book*, *Assistiu webinar* ou *Abriu e-mail*. **Pipeline não é funil de marketing.**

|  | Funil de marketing / aquisição | Pipeline no CRM |
| --- | --- | --- |
| **O que é** | O caminho de atração, nutrição e elevação de consciência **antes** da negociação: páginas, anúncios, e-mail, Flow Builder. | A sequência de marcos reais de avanço de um **Card**, depois que existe intenção comercial ou demanda concreta. |
| **Orientado a** | Comprador / Contato | Processo do time sobre um Card |
| **Onde roda** | No **Contato**, com `checkpoint_*` e tags cumulativas, **sem criar Card**. | Nas colunas da pipeline, com o Card andando de marco em marco. |
| **Exemplo** | Visitante → Lead → MQL → SQL → Oportunidade → Cliente | Aplicação / Qualificado → Call → Proposta → Ganho / Perdido |
| **Na HubSpot** | Visão holística ponta a ponta do *Lifecycle*, lida em relatórios de conversão da jornada inteira. | A *Deal Pipeline* é um recorte operacional dentro do funil, cobrindo só aquele pedaço: venda, onboarding, suporte etc. |

> **Para fixar:** “Toda pipeline pode ser lida como um gráfico de funil, mas nem todo funil de marketing deve virar uma pipeline.”

Etapa de marketing antes da negociação fica no pré-pipeline, no Contato. Veja [Pré-Pipeline (Flow Builder) × Pipeline (Card) no capítulo 18](#pre-pipeline).

### Toda coluna precisa de uma especificação

Coluna sem especificação é opinião. Antes de criar, escreva:

| Item da especificação | O que escrever | Exemplo: “Proposta apresentada” |
| --- | --- | --- |
| Definição | O que significa estar aqui, em uma frase | O comprador viu a proposta com preço e condições |
| Critério de entrada | Fato verificável que coloca o card aqui | Call de apresentação realizada ou proposta enviada e confirmada |
| Critério de saída | O que precisa ser verdade para avançar | Comprador respondeu com aceite, objeção ou pedido de ajuste |
| Probabilidade | % de ganho a partir daqui (pipeline comercial) | 50%: calibrar com histórico |
| SLA / rotting | Tempo máximo parado antes de alertar | 3 dias sem resposta → tarefa de follow-up |
| Campos obrigatórios | O que deve estar preenchido ao entrar | Valor proposto, produto, data prevista de fechamento |
| Tarefas automáticas | O que a automação cria ao entrar | Follow-up em 24h; lembrete de vencimento da proposta |
| O que NÃO entra | Casos parecidos que ficam fora | Proposta “que vou mandar amanhã” ainda não é esta coluna |

### Ganho e perdido são desfechos

Não são “colunas de trabalho”. E o motivo mora em **campo obrigatório de lista fechada** (+ detalhe em texto), nunca em várias colunas:

**[Errado]** *Perdido – preço · Perdido – sem resposta · Perdido – concorrente*

**[Certo]** coluna *Perdido* + campo `motivo_perda`: preço / sem resposta / timing / concorrente / desqualificado / adiado…

O HubSpot trata assim: *closed lost reason* é propriedade do deal, separada do estágio. Vale o mesmo para ganho (produto, valor e forma de pagamento são campos).

### Não arraste o card para outra pipeline

Processo novo = card novo. Ao ganhar na pipeline de vendas, **fecha-se o card ali e cria-se um novo** na pipeline de onboarding, ligando os dois.

Mover o mesmo card entre pipelines destrói conversão e tempo por etapa das duas. O Pipedrive alerta exatamente para isso: mover deal entre pipelines prejudica os relatórios.

Regra prática: se a métrica de conversão muda, o card muda.

<a id="reuniao"></a>
