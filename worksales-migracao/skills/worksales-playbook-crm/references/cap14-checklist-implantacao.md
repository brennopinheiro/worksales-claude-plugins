## 14 · Checklist de implantação (nesta ordem)

**Status: Existe hoje**. Ordem de implantação aplicável hoje, com gate de aceite do nivelamento antes da migração.

A ordem importa: processo antes de ferramenta, coluna antes de automação.

> **Em resumo:** Monte nesta ordem: primeiro o desenho do processo, depois as etapas, os campos, as tags e as automações, e só então treine o time. Automatizar a bagunça só faz a bagunça andar mais rápido.

1. **Desenhar o processo no papel.** A partir de 10 vendas reais: onde o comprador fez algo verificável? Esses são os candidatos a coluna.
2. **Decidir quantas pipelines (uma por processo).** Listar os processos comerciais reais e aplicar o teste das 6 coisas do capítulo 11: pipeline nova só se pelo menos 3 mudarem (colunas/portões, time/dono, SLA/ciclo, campos obrigatórios, definição de ganho, permissão) e houver volume. Produto, campanha (reativação, lançamento, Black Friday), vendedor, origem e mês viram campo, tag, segmento ou responsável, referência: 4 a 6 pipelines no total. Toda pipeline nasce com dono, objetivo, critério de entrada e volume mínimo.
3. **Definir colunas com especificacao completa.** 5–7 colunas abertas; definição, entrada, saída, probabilidade, SLA, campos obrigatórios, tarefas automáticas.
4. **Definir campos (contato × card).** Teste do “compraria outro produto amanhã?”; lista fechada para reportar; obrigatório por estágio.
5. **Definir o plano de tags.** Taxonomia categoria_prd_* com prefixo e dono; tag cumulativa, só adiciona, nunca remove nem expira; estado atual em campo; tag de compra (cliente_prd) vinda do gateway.
6. **Definir tarefas e automações.** Toda coluna gera próxima tarefa; no-show, pagamento pendente e rotting disparam recuperação automática.
7. **Definir métricas e ritual.** Conversão, tempo por coluna, % sem tarefa, no-show, motivos de perda, forecast calibrado; revisão semanal com dono.
8. **Definir o catálogo de eventos.** Tipos fechados com dono (call_no_show, boleto_gerado, pagamento_aprovado…), origem/ator/metadados e chave de idempotência; campos-resumo derivados por automação. Sem log, simular com atividade padronizada + campos-resumo + campos de estado/controle, e pedir ao time técnico a Fase 1 do capítulo 6 (historico de eventos + linha do tempo + gatilho + contadores).
9. **Mapear colunas → ciclo de vida.** Critério escrito e dono para MQL e SQL; automação avança o ciclo_vida do contato nos marcos; datas de entrada por estágio; jornada por produto separada do lifecycle global.
10. **Se vem de outro CRM: de-para antes da carga.** Inventário e raio-x do sistema antigo, estrutura nova desenhada primeiro e matriz de-para objeto a objeto aprovada por gente (migrar como está / transformar / arquivar / descartar), capítulo 15. MCP explora e propõe; API/importação em lote transporta com ensaio, log e ID externo anti-duplicação.
11. **Migrar em ondas e conferir os números.** Limpeza/deduplicação e consentimento antes; piloto com 50–200 registros incluindo os casos feios; estrutura nova antes dos dados; automações desligadas durante a carga e ligadas por último; reconciliação por contagem/soma; virada com delta e plano de volta atrás; hipercare de 2–4 semanas.
12. **Virada: deduplicar o 9º dígito do Brasil.** Normalizar telefones para E.164, definir a chave de merge (telefone normalizado × e-mail) e testar com número brasileiro real, com e sem o 9º dígito, antes da carga completa (capítulo 15, ponto cego 1).
13. **Virada: separar os 3 baldes do Dia D.** Vivos (30 a 60 dias) entram abertos com dono e tarefa; histórico entra fechado preservando a data original; arquivo morto fica só em CSV de backup (capítulo 15, ponto cego 2).
14. **Virada: webhooks de gateway em modo sombra.** 3 a 7 dias em paralelo: em captura, validar recebimento, autenticação, schema e mapeamento; depois de ativar, testar ponta a ponta com 1 a 3 leads de teste (compra aprovada, Pix/boleto gerado, carrinho abandonado, reembolso/chargeback e assinatura inadimplente), sem duplicar card quando o Pix vira cartão (capítulo 15, ponto cego 3).
15. **Virada: regra de lead que já tem dono.** Definir quando a reentrada respeita o dono atual e quando redistribui, antes de ligar o rodízio (capítulo 15, ponto cego 4).
16. **Virada: templates de WhatsApp aprovados antes do Dia D.** Identificar o cenário (mesma conta de mensagens, outra conta do mesmo Meta Business ou troca de business), auditar com GET /message_templates, copiar pela Template Migration API ou recriar rascunhos com whatsapp_template_draft_create, revisar e enviar na tela do canal e conferir aprovados antes de publicar automações (capítulo 15, seção 8).
17. **Virada: agentes de IA migrados por camadas e pela escada de autonomia.** Desmontar o agente antigo em prompt, base de conhecimento, Skills, permissões, guardrails/handoff e escopo de canal/pipeline; testar no Playground e subir shadow, suggest e autonomous em ordem (capítulo 18, seção 7).
18. **Pós-virada: receita líquida e eventos financeiros.** Definir o destino de reembolso, chargeback, cancelamento e parcela atrasada (campo de estado no contato + evento), abrir Card novo na pipeline de Cobrança / Recuperação na inadimplência e separar receita bruta de líquida na comissão (capítulo 15, seção 9).
19. **Pós-virada: renovação e expansão.** Gatilho 60 a 90 dias antes do vencimento ou marco de resultado no CS abre Card novo na pipeline de Renovação / Expansão, sem transformar a pipeline de CS em pipeline de venda (capítulo 15, seção 9).
20. **Pós-virada: governança e desligamento do CRM antigo.** SLA de 1º atendimento por canal e time, ritual semanal de higiene nas semanas 1 a 4 e sinal verde de desligamento após 14 a 30 dias estáveis (capítulo 15, seção 9).
21. **Treinar o time com os casos-limite.** Reunião/no-show, sessão de WhatsApp, contatado, aguardando cliente, evento × campo e MQL/SQL, usando o teste rápido deste guia.
22. **Revisar em 30 dias e calibrar.** Probabilidades com histórico real, SLA com tempo real por coluna, arquivar tag/campo sem uso; registrar mudanças no changelog. E, a cada trimestre, revisar a lista de pipelines: sem dono, sem volume ou com etapas iguais às da vizinha, funde ou arquiva (capítulo 11).

### Gate de aceite do nivelamento (antes de liberar a migração)

Nenhum dado entra na estrutura nova antes de fechar estes 6 critérios de nivelamento com o comercial e ops:

- **Arquitetura de pipelines fechada:** cada pipeline passou pelo teste das 6 coisas (cap. 11), sem pipeline por vendedor, campanha ou produto com processo idêntico.
- **Especificação de coluna completa:** toda coluna tem critério objetivo de entrada, critério de saída, probabilidade crescente (sem inversão) e SLA definido.
- **Ciclo de vida sem regressão:** `journey_stage` configurado em ordem crescente nas colunas e sem colunas chamadas “MQL” ou “SQL”.
- **Dicionário de campos aprovado:** campos separados em Contato × Card, com tipo fechado (lista/número/data) e obrigatoriedade por etapa.
- **Taxonomia de tags e motivos de perda fechados:** prefixos padronizados definidos, lista fechada de motivos de perda aprovada e proibição de tag duplicando coluna.
- **Time nivelado:** vendedores e gestores completaram o quiz do capítulo 2 com pelo menos **mínimo de 80% de acerto** (24 de 29 casos, 82,8%).

Antes da virada, confira também [os 4 pontos cegos do Dia D no capítulo 15](#pontos-cegos): 9º dígito e deduplicação, os 3 baldes do corte, webhooks de gateway em modo sombra e lead que já tem dono.

### Downloads para implantar

CSVs gerados a partir dos modelos deste guia, abra no Google Sheets/Excel e adapte.

**Arquivo CSV:** Modelos de pipeline (`modelos-de-pipeline-worksales.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Dicionário de campos contato × card (`dicionario-de-campos-contato-x-card.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Plano de tags (`plano-de-tags-negocios-digitais.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Checklist de implantação (`checklist-implantacao-pipelines.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Motivos de perda padronizados (`motivos-de-perda-worksales-v3.csv`). Conteúdo completo no Anexo A.

**Arquivo CSV:** Matriz de-para de migração v3 (`matriz-de-para-migracao-crm-v3.csv`). Conteúdo completo no Anexo A.

> **Resumo em uma frase para colar na parede:** coluna é onde o card está; ciclo de vida é o maior marco que a pessoa já atingiu; tag é a que grupo ela pertence; campo é o valor atual do atributo; tarefa é o próximo passo com dono e prazo; evento é cada coisa que já aconteceu, registrada sem sobrescrever. Quem mistura, não mede, e quem não mede, não escala.

<a id="migracao"></a>
