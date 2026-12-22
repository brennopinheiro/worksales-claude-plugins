## 13 · Métricas e governança

**Status: Existe diferente hoje**. Funil, valores e SLA de 1ª resposta existem hoje. SLA por etapa e relatório por origem/UTM ainda têm limitações conhecidas no MCP v1.5.0 (conferir também na tela).

Pipeline bem desenhado se mede sozinho. Se uma métrica exige “perguntar para o vendedor”, o desenho está errado.

> **Em resumo:** Uma pipeline bem desenhada se mede sozinha: quantos cards avançam de uma etapa para outra, quanto tempo ficam parados e quantos estão sem próxima tarefa. Se, para responder, você precisa perguntar ao vendedor, o desenho está errado.

#### Conversão entre colunas

% de cards que avançam de cada coluna para a próxima. É a métrica que a coluna de no-show destrói, e a que mostra onde o funil vaza de verdade.

#### Tempo por coluna & aging

Mediana de dias em cada coluna + cards acima do SLA (rotting). Card parado além do prazo é alerta, não paisagem.

#### % sem próxima tarefa

Meta: zero. Card aberto sem tarefa é erro de processo, revisar diariamente.

#### Taxa de no-show

**No-shows ÷ calls agendadas**, ou 1 − (calls realizadas ÷ agendadas), a partir das **atividades**: segmentável por closer, origem e score da aplicação. A conta “calls realizadas ÷ agendadas” mede a **taxa de comparecimento** (show rate), não o no-show.

#### Motivos de perda

Distribuição do campo `motivo_perda`. Se “sem resposta” domina, o problema é cadência/SLA, não oferta.

#### Forecast & qualidade de dado

Forecast = valor × probabilidade **calibrada**. Qualidade = % de campos obrigatórios preenchidos por estágio.

#### Conversão de ciclo de vida

Lead→MQL→SQL→Cliente e tempo entre estágios, a partir das datas de entrada no contato. É a métrica da base inteira, a conversão entre colunas mede só quem já tem card.

#### Métricas de evento

Ocorrências por tipo e período: no-shows por call agendada, tentativas até responder, checkouts iniciados × pagamentos aprovados. Só existe se houver log de eventos (capítulo 6), campo-resumo não reconstrói série histórica.

### Governança mínima

- **Dono do pipeline** nomeado: uma pessoa responde pelo desenho, pelas especificações de coluna e pelo ritual de revisão.
- **Changelog de colunas:** mudar/renomear coluna quebra a série histórica, registrar data e motivo, e versionar o desenho.
- **Ritual semanal:** cards sem tarefa, cards em rotting, motivos de perda da semana, forecast × realizado.
- **Antes de criar** coluna/tag/campo: passar pelo teste rápido (capítulo 2) e responder “em qual relatório/automação isso entra?”.

### Lead Scoring (benchmark de mercado) + cruzamento de dados para relatórios e BI

#### Benchmark de lead scoring

| Plataforma | Como trata lead scoring |
| --- | --- |
| **HubSpot** | Motor nativo completo (Fit + Engagement + perda de pontos por inatividade), mas só nos planos pagos mais altos. |
| **Pipedrive** | Sem motor pesado nativo; opera com formulários pontuados e campos personalizados. |
| **Salesforce** | O core não tem motor comportamental; depende de add-ons enterprise (Pardot / Einstein). |
| **WorkSales hoje** | Já tem **scoring nativo nos Formulários** (notas por opção + faixas), sem motor global comportamental contínuo. |

#### Boa prática pragmática: Errado × Certo

| Errado | Certo |
| --- | --- |
| Tentar replicar scoring complexo de “+5 abriu e-mail”, que ninguém no comercial confia. | Para 80% das operações digitais e high ticket, usar o **score nativo no Formulário de Aplicação** + **2 campos simples** (`lead_score` numérico + `lead_faixa` A/B/C/D), atualizados só por marcos relevantes. |
| Travar a operação esperando um motor de scoring comportamental. | Motor comportamental com decaimento só vira necessidade real quando o volume de leads supera a capacidade de atendimento e exige fila priorizada automática. |

**Lifecycle atrelado à coluna:** funciona bem para operações de 1 produto ou funil simples. Vira gargalo em operações multiproduto ou com pipelines holísticas, onde entra `lifecycle_prd` no Contato (capítulo 7).

#### Como cruzar dados para relatórios e BI

- **[FATO] O que o painel nativo agrupa hoje, pelo MCP:** `crm_metrics_read` agrupa por dimensões padrão: `owner`, `product`, `stage`, `origin`, `campaign`, `loss_reason`, `channel` e tempo (`day`, `month`). Por isso manter 1 pipeline por processo e origem/produto limpos no Card é obrigatório.
- **Como cruzar pré-pipeline com receita hoje:** exportar Contatos (campos personalizados + tags) e Cards (etapa, valor, status, origem) e unir por `JOIN` na chave `contact_id` em BI ou planilha. Assim dá para cruzar lead magnet, checkpoint ou faixa de score com a receita do card.
- **Evolução desejada de produto:** liberar filtro e agrupamento por campo personalizado (Contato e Card) e por tag direto no construtor de relatórios nativo, para a análise virar BI dentro da WorkSales.

Depois da venda, a receita continua: receita líquida após reembolso e inadimplência, e renovação/expansão em pipeline própria. Veja [Pós-virada: visão 360° de receita, capítulo 15, seção 9](#receita-pos-virada).

<a id="checklist"></a>
