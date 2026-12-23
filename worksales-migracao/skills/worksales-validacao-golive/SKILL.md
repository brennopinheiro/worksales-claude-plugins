---
name: worksales-validacao-golive
description: 'Confere se tudo chegou certo na WorkSales, conduz a decisão de virar a chave (Go/No-Go) com plano de volta, acompanha as primeiras semanas (receita líquida, renovação, rotina do time) e diz quando é seguro desligar o CRM antigo. Use quando o cliente perguntar "está tudo certo?", "já posso virar?", "quando desligo o sistema antigo", "como acompanho as primeiras semanas", ou depois da carga.'
---

# WorkSales Migração: Validação, Go-Live e Pós-Virada 360 (v1.0)


**Caminho escolhido (leia antes de tudo):** leia `caminho` no `estado_do_projeto.yaml`. Se estiver vazio, não siga: faça a pergunta da decisão exatamente como está em `worksales-migracao-orquestrador/references/decisao-de-caminho.md` (sem recomendar nenhuma opção), grave a resposta em `caminho` (`completo` ou `importar_como_esta`) e anote no `LEIA-ME.md`. Nunca force o de/para. Esta skill serve aos dois caminhos: no `importar_como_esta`, use os gates do caminho "manter como está" (`depara_simples_aprovado` no lugar de `planta_aprovada` e `depara_assinado`).

## Como conduzir a conversa
**Onde estamos:** Etapa 6 · Virar a chave, e Etapa 7 · Primeiras semanas.

**Abra assim:** "Os dados estão na WorkSales. Agora vamos conferir se bate com o sistema antigo, decidir juntos se é hora de virar a chave e ter um plano caso algo dê errado. Depois eu te acompanho nas primeiras semanas."

**Pergunte, uma por vez:**
1. Quem do comercial pode olhar uma amostra de contatos e negociações na tela hoje?
2. Quem dá a palavra final para virar a chave?
3. Os pagamentos (Hotmart, Kiwify, Stripe, Asaas) já estão avisando a WorkSales sobre reembolso e atraso?

**Quem decide:** O cliente decide virar a chave e, depois, desligar o sistema antigo; essas decisões são sempre humanas. O cliente confere a amostra e o checklist de virada, com o assistente guiando item por item.

**Traduza os termos quando aparecerem:**
- **Go/No-Go**: a decisão formal de virar a chave ou esperar, com critérios claros.
- **Plano de volta (rollback)**: o que fazer se algo grave aparecer depois da virada.
- **Receita líquida**: o que fica depois de reembolsos e cancelamentos.

**Feche assim:** Mostre um placar simples (origem × WorkSales por pipeline) e os critérios da virada marcados como ok ou pendente. Sem todos ok, recomende esperar.

### Regras de conversa (valem em toda a jornada)
- **Chave, token ou senha nunca passam pelo chat.** Se o cliente colar uma, não use nem teste: avise que ela ficou exposta, peça para revogar e gerar outra, e peça para gerar outra chave e colocá-la no campo do plugin. Se não der, siga com a estrutura (pipelines, etapas, campos, etiquetas) passada pelo cliente; contatos, oportunidades e conversas só na etapa 5. A chave do sistema antigo entra só no campo do plugin (`/plugin configure worksales-migracao@worksales`), nunca no chat nem em arquivo do projeto.
- **Para o sistema antigo, só as ferramentas de leitura do plugin** (as que começam com `origem_`). Nunca use outro conector do sistema antigo que esteja instalado. Erro de permissão numa leitura não se repete: diga ao cliente o que não deu para ler e siga sem. Se precisar de algo que uma ferramenta já devolveu (por exemplo, depois que a conversa foi resumida), leia de novo com a ferramenta ou use a aba `inventario_origem`; nunca leia os arquivos internos da conversa.
- **Decisão do projeto fica na pasta do projeto** (planilha, `estado_do_projeto.yaml` ou `3_documentos/`), nunca na memória do assistente: outra conversa ou outra pessoa do time precisa achar ali. Ex.: o padrão de escrita das etiquetas fica na aba `tags` e no `LEIA-ME.md`.
- Fale com o cliente em português simples, como um consultor paciente. Explique o porquê de cada passo em uma frase.
- Faça uma pergunta por vez e dê um exemplo de resposta. Se a pessoa não souber, ofereça a opção mais comum e siga.
- Nunca mostre nome de ferramenta, código interno ou nome de gate. Os comandos que o cliente digita (`/worksales-migracao:...`) podem e devem ser mostrados. Fale do efeito: "vou ler seus pipelines", "salvei o desenho na pasta do projeto".
- Antes de qualquer mudança na WorkSales, mostre a prévia em palavras simples e espere um "sim" claro para aquela prévia.
- Ao abrir e ao fechar, diga onde o projeto está no mapa da jornada (veja a skill `worksales-migracao-orquestrador`).
- Registre cada aprovação do cliente no estado do projeto com nome e data. Aprovação é a pessoa dizer, por escrito no chat, que concorda.

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave no `estado_do_projeto.yaml` só a entrada `onde_parou.virada` (relendo o arquivo na hora e trocando só essa entrada; nunca salve a partir de uma cópia lida antes) com skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Base no playbook
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap15-migracao.md`, `references/cap13-metricas-governanca.md`, `references/cap10c-catalogo-alem-de-vendas.md`. Se um resumo desta skill divergir do playbook, vale o playbook, exceto nas regras do plugin: ordem dos dados (estrutura antes, contatos e oportunidades só na etapa 5), importação feita pelo cliente na tela, nunca pedir print e nunca chave no chat. Nessas, vale o plugin.

## Objetivo e quando usar
Validar a integridade dos dados migrados após o piloto e a carga total, conduzir o gate formal de Go/No-Go com plano de rollback concreto, conduzir o delta do Dia D, acompanhar o hipercare (2 a 4 semanas) e garantir a visão 360 de receita pós-virada até o desligamento seguro do CRM antigo. Use na Etapa 6 (Virar a chave) e na Etapa 7 (Primeiras semanas); no caminho "manter como está", na etapa Virar a chave.

## Pré-requisitos e entradas
- **Carga completa conferida:** `piloto_aprovado` fechado e todas as partes importadas, com os totais do `crm_import_read` batendo com as contagens esperadas da aba `importacoes` (ou cada diferença explicada). Sem isso, não comece o go/no-go: grave `pendente_do_cliente: "aguardando etapa 5"` e pare.
- Contagens esperadas e `tamanho_mb` na aba `importacoes` da `controle_migracao.xlsx` e ids de importação em `4_registros/`.
- Dono formal do go/no-go e quem pode acionar o plano de volta.
- O sistema antigo continua **ativo e em uso** até o go. Só no Dia D, depois do go, ele é congelado (ninguém cria nem edita mais nada) e passa a ser só consulta.

## Passo a passo executável
1. **Reconciliar sem exportar registros (somente leitura):** use os totais do `crm_import_read` por arquivo (linhas, importadas, ignoradas) e contagens agregadas na WorkSales com `crm_metrics_read` (`open_count`, `won_count`, `lost_count`, `open_amount`, `won_amount`, `lost_amount`, filtradas por `pipeline_id` e agrupadas por etapa, com período `custom` que cubra as datas importadas); não some páginas de `crm_opportunity_list`; e `crm_contact_search` ou `crm_contact_read360` só para conferir um caso específico da amostra. **Nunca** use `crm_data_export` para baixar a base toda nem traga centenas de páginas com dados de pessoas para a conversa. Preencha a aba `reconciliacao` da `controle_migracao.xlsx` (objeto; pipeline; etapa; contagem_origem; contagem_pos_limpeza; contagem_worksales; diferenca; valor_origem; valor_worksales; motivo; conferido_por; conferido_em). `contagem_origem` é o bruto exportado; `contagem_pos_limpeza` é o que foi para as planilhas depois de dedup e baldes; a diferença que importa é entre pós-limpeza e WorkSales.
2. **Amostra na tela e merge pós-carga:** conferir amostra real com o time comercial (incluindo formulários e fluxos recriados). Listar órfãos e duplicados residuais; executar merge de contatos apenas com prévia aprovada (mantendo a rede de segurança de desfazer merge). Lembre: o opt-out de qualquer duplicado passa para o contato que fica.
3. **Fechar Go/No-Go e plano de volta:** em `3_documentos/validacao/go_nogo.md`, marque ok ou pendente nos 8 critérios de aceite do `worksales-playbook-crm/references/cap15-migracao.md`, seção 6 ("Os 8 critérios de aceite do Go/No-Go"): (1) contagens e somas batem; (2) teste e piloto aprovados na tela; (3) dedup pré e pós-carga concluída; (4) nenhuma oportunidade aberta sem dono e sem próxima tarefa; (5) ciclo de vida coerente; (6) consentimento e canais validados (inclui a lista de opt-out aplicada da forma confirmada com o time WorkSales); (7) comportamento reconstruído e validado; (8) delta planejado e plano de volta pronto. Escreva `3_documentos/validacao/rollback.md` conforme `references/pos-virada-360-e-rollback.md`. Sem assinatura no gate `go_nogo`, não religar automações.
4. **Dia D, depois do go:** (a) o cliente congela a origem e anota a hora; (b) exporta o que tem `updated_at` desde a exportação principal (novos, alterados e opt-outs novos), salvo em `1_sistema_antigo/`; (c) a higienização gera `06_delta_<tipo>.csv` (regras em `worksales-higienizacao-carga/references/regras-dedup-e-layouts.md`, seção Delta) e o cliente sobe pela rotina da execução, uma linha por arquivo na aba `importacoes`; (d) reconciliação própria do delta na aba `reconciliacao` (objeto "delta"); (e) só então conectar os canais e ligar automações e agentes de IA um por vez. Como a tela trata `external_id` repetido está (a confirmar com o time WorkSales).
5. **Conferir Pós-Virada 360 de Receita (Cap. 15, seção 9 e itens 18 a 20 do Cap. 14)** (ver `references/pos-virada-360-e-rollback.md`):
   - **Receita líquida x bruta (`3_documentos/validacao/pos_virada/receita_liquida.md`):** conferir webhooks de `reembolso`, `chargeback`, `assinatura_cancelada` e `parcela_atrasada` atualizando `status_cliente_prd` no Contato + evento (sem remover tags cumulativas), abrindo **oportunidade nova** em Cobrança/Recuperação na inadimplência sem reabrir a oportunidade comercial, e separando receita líquida de bruta para comissão/BI (no MCP, a oportunidade tem apenas `open`, `won` e `lost`).
   - **Motor de renovação e expansão (`3_documentos/validacao/pos_virada/renovacao_expansao.md`):** validar gatilho de 60 a 90 dias antes do vencimento (ou marco/NPS alto no CS) abrindo **oportunidade nova** em Renovação/Expansão com histórico do CS, sem misturar CS com vendas.
   - **Governança das semanas 1 a 4 (`3_documentos/validacao/pos_virada/governanca_semanas_1_4.md`):** monitorar SLA de 1º atendimento e conduzir ritual semanal (15 a 30 min) para zerar oportunidades sem próxima tarefa, oportunidades paradas acima do SLA e motivos de perda genéricos.
6. **Sinal verde para desligar o CRM antigo (`3_documentos/validacao/pos_virada/sinal_verde_desligamento.md`):** só após 14 a 30 dias estáveis validando os 4 critérios obrigatórios (webhooks 100% na WorkSales, templates/agentes validados, histórico/backup fora do CRM antigo e time 100% na WorkSales).

## Regras invioláveis
- Leitura é livre, mas por contagens: **nunca exportar a base inteira para reconciliar**. **Nunca executar merge, desfazer merge, alterar ou apagar dados sem prévia e aprovação explícita** + releitura pelo MCP.
- Nunca apagar em massa. Não religar automações antes do gate `go_nogo`.
- Desligar ou cancelar o CRM antigo é decisão exclusivamente humana; a skill apenas audita e registra os 4 critérios.
- Não confiar em relatório por origem enquanto o problema de "Origem não reconhecida" não estiver validado.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- Aba `reconciliacao` da `controle_migracao.xlsx`, `3_documentos/validacao/go_nogo.md` assinado e `3_documentos/validacao/rollback.md` prontos.
- Pasta `3_documentos/validacao/pos_virada/` com os 4 artefatos preenchidos e gates `receita_liquida_definida`, `renovacao_expansao_configurada`, `governanca_semanas_1_4_cumprida` e `crm_antigo_desligavel` fechados.
- Hipercare de 2 a 4 semanas encerrado (gate `hipercare_encerrado`) e revisões 30/60/90 agendadas.

## Próxima skill recomendada
- Retornar ao `worksales-migracao-orquestrador` (0) para encerrar o projeto ou abrir ciclo de revisão trimestral.
