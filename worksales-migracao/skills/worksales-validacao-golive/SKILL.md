---
name: worksales-validacao-golive
description: 'Confere se tudo chegou certo na WorkSales, conduz a decisão de virar a chave (Go/No-Go) com plano de volta, acompanha as primeiras semanas (receita líquida, renovação, rotina do time) e diz quando é seguro desligar o CRM antigo. Use quando o cliente perguntar "está tudo certo?", "já posso virar?", "quando desligo o sistema antigo", "como acompanho as primeiras semanas", ou depois da carga.'
---

# WorkSales Migração: Validação, Go-Live e Pós-Virada 360 (v1.0)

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
- **Chave, token ou senha nunca passam pelo chat.** Se o cliente colar uma, não use nem teste: avise que ela ficou exposta, peça para revogar e gerar outra, e ofereça o conector com login (botão Conectar) ou a exportação em planilha. A chave do sistema antigo entra só no campo do plugin (`/plugin configure worksales-migracao@worksales`), nunca no chat nem em arquivo do projeto.
- Fale com o cliente em português simples, como um consultor paciente. Explique o porquê de cada passo em uma frase.
- Faça uma pergunta por vez e dê um exemplo de resposta. Se a pessoa não souber, ofereça a opção mais comum e siga.
- Nunca mostre nome de ferramenta, comando, código interno ou nome de gate. Fale do efeito: "vou ler seus pipelines", "salvei o desenho na pasta do projeto".
- Antes de qualquer mudança na WorkSales, mostre a prévia em palavras simples e espere um "sim" claro para aquela prévia.
- Ao abrir e ao fechar, diga onde o projeto está no mapa da jornada (veja a skill `worksales-migracao-orquestrador`).
- Registre cada aprovação do cliente no estado do projeto com nome e data. Aprovação é a pessoa dizer, por escrito no chat, que concorda.

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave, no bloco `onde_parou` do `estado_do_projeto.yaml`, só a entrada desta conversa (skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Base no playbook
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap15-migracao.md`, `references/cap13-metricas-governanca.md`, `references/cap10c-catalogo-alem-de-vendas.md`. Se um resumo desta skill divergir do playbook, vale o playbook.

## Objetivo e quando usar
Validar a integridade dos dados migrados após o piloto e a carga total, conduzir o gate formal de Go/No-Go com plano de rollback concreto, acompanhar o hipercare (2 a 4 semanas) e garantir a visão 360 de receita pós-virada até o desligamento seguro do CRM antigo. Use na Fase 7.

## Pré-requisitos e entradas
- Contagens esperadas na aba `importacoes` da `controle_migracao.xlsx` e ids de importação de `4_registros/`.
- Critérios de aceite do Go/No-Go e dono formal da assinatura.
- Plano de rollback e acesso ao CRM antigo mantido em leitura até a auditoria final.

## Passo a passo executável
1. **Reconciliar números via MCP (somente leitura):** consultar `crm_import_read`, `crm_opportunity_list`, `crm_data_export`, `crm_contact_search`, `crm_contact_read360`, `crm_metrics_read`, `crm_hotmart_sales_read`, `crm_task_list`, `crm_record_history_read`, `crm_note_list` e `worksales_painel_consultar` (`list_deal_operational_slas`). Preencher a aba `reconciliacao` da `controle_migracao.xlsx` comparando origem x destino por pipeline, etapa, tag, responsável e valor.
2. **Amostra na tela e merge pós-carga:** conferir amostra real com o time comercial (incluindo formulários e fluxos recriados). Listar órfãos e duplicados residuais; executar merge de contatos apenas com prévia aprovada (mantendo a rede de segurança de desfazer merge).
3. **Fechar Go/No-Go e Rollback:** preencher os 8 critérios de aceite em `3_documentos/validacao/go_nogo.md` e o plano concreto em `3_documentos/validacao/rollback.md` (voltar à origem, desfazer merges, corrigir registros via `external_id`). Sem assinatura no gate `go_nogo`, não religar automações.
4. **Conferir Pós-Virada 360 de Receita (Cap. 15, seção 9 e itens 18 a 20 do Cap. 14)** (ver `references/pos-virada-360-e-rollback.md`):
   - **Receita líquida x bruta (`3_documentos/validacao/pos_virada/receita_liquida.md`):** conferir webhooks de `reembolso`, `chargeback`, `assinatura_cancelada` e `parcela_atrasada` atualizando `status_cliente_prd` no Contato + evento (sem remover tags cumulativas), abrindo **Card novo** em Cobrança/Recuperação na inadimplência sem reabrir Card comercial, e separando receita líquida de bruta para comissão/BI (no MCP, Card tem apenas `open`, `won` e `lost`).
   - **Motor de renovação e expansão (`3_documentos/validacao/pos_virada/renovacao_expansao.md`):** validar gatilho de 60 a 90 dias antes do vencimento (ou marco/NPS alto no CS) abrindo **Card novo** em Renovação/Expansão com histórico do CS, sem misturar CS com vendas.
   - **Governança das semanas 1 a 4 (`3_documentos/validacao/pos_virada/governanca_semanas_1_4.md`):** monitorar SLA de 1º atendimento e conduzir ritual semanal (15 a 30 min) para zerar Cards sem próxima tarefa, Cards parados acima do SLA e motivos de perda genéricos.
5. **Sinal verde para desligar o CRM antigo (`3_documentos/validacao/pos_virada/sinal_verde_desligamento.md`):** só após 14 a 30 dias estáveis validando os 4 critérios obrigatórios (webhooks 100% na WorkSales, templates/agentes validados, histórico/backup fora do CRM antigo e time 100% na WorkSales).

## Regras invioláveis
- Leitura é livre; **nunca executar merge, desfazer merge, alterar ou apagar dados sem prévia e aprovação explícita** + releitura pelo MCP.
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
