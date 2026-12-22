---
name: worksales-nivelamento-processo
description: 'Desenha com o cliente como a operação comercial vai funcionar na WorkSales (pipelines, etapas, campos, tags, ciclo de vida e prazos) antes de mexer em qualquer dado, sem copiar a bagunça do CRM antigo. Use quando o cliente disser "quero organizar meu comercial", "como monto meus pipelines", "vou começar na WorkSales", "quero migrar mas antes arrumar o processo", ou no início de qualquer implantação ou migração.'
---

# WorkSales Migração: Nivelamento de Processo (v1.0)

## Como conduzir a conversa
**Onde estamos:** Etapa 2 · Mapear a operação.

**Abra assim:** "Antes de levar qualquer dado, vamos desenhar como o seu comercial funciona hoje de verdade. É como planejar a casa nova antes da mudança: assim a bagunça do sistema antigo não vem junto. Leva umas 2 conversas e no fim você aprova o desenho."

**Pergunte, uma por vez:**
1. O que você vende e como a pessoa compra (checkout direto, conversa no WhatsApp, aplicação com call, seleção)?
2. Quem atende em cada momento (você, SDR, closer, CS, suporte)?
3. Por onde os contatos chegam e quantos por mês, mais ou menos?
4. O que acontece depois da venda (onboarding, acompanhamento, renovação)?
5. Onde hoje mais se perde venda ou se esquece de alguém?

**Quem decide:** O cliente aprova o desenho final da operação. O assistente aplica o teste das 6 coisas ao número de pipelines, ao ciclo de vida e aos campos do Card e explica o resultado ao cliente.

**Traduza os termos quando aparecerem:**
- **Pipeline**: o caminho que um tipo de atendimento percorre, do começo ao fim.
- **Etapa (coluna)**: um marco que aconteceu, nunca uma espera ("Proposta enviada", não "Aguardando").
- **Card**: cada negociação ou atendimento que anda no pipeline.
- **Campo × tag**: campo guarda como a pessoa está agora; tag marca algo que já aconteceu.
- **Ciclo de vida**: em que ponto da relação a pessoa está (lead, qualificado, cliente).

**Feche assim:** Mostre o desenho em uma tabela curta por pipeline (etapas e o que marca cada uma) e peça a aprovação: "Esse desenho representa como vocês trabalham? Posso marcar como aprovado?".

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
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap01-sete-objetos.md`, `references/cap02-onde-isso-mora.md`, `references/cap03-regras-colunas.md`, `references/cap04-reuniao-no-show.md`, `references/cap07-ciclo-de-vida.md`, `references/cap08-campo-contato-card.md`, `references/cap09-plano-de-tags.md`, `references/cap10-modelos-por-funil.md`, `references/cap11-quantas-pipelines.md`, `references/cap12-anti-padroes.md`, `references/cap13-metricas-governanca.md`. Se um resumo desta skill divergir do playbook, vale o playbook.

## Objetivo e quando usar
Desenhar a estrutura ideal da WorkSales a partir dos processos reais do cliente antes de olhar o CRM antigo ("desenhar a casa nova primeiro"). Use na Fase 1 de qualquer implantação ou migração.

## Pré-requisitos e entradas
- Modelo de negócio e processos comerciais reais (checkout, WhatsApp, aplicação + call, seleção/mentoria, ascensão, onboarding/CS, lançamentos).
- Estrutura do time (SDR, closer, CS, suporte), tickets, canais de entrada e volumes mensais.
- Acesso de leitura ao destino na WorkSales (para saber o que já existe, nunca como modelo a copiar).

## Passo a passo executável
1. **Ler destino (somente leitura):** consultar `crm_pipeline_read`, `crm_pipeline_setup_read`, `crm_pipeline_folders_read`, `crm_account_catalog_read`, `crm_catalog_read`, `crm_members_read`, `crm_distribution_read` e `worksales_painel_consultar` (`field_catalog_context`, `list_roles`).
2. **Conduzir discovery e gravar `3_documentos/contexto_empresa/discovery.md`:** mapear os processos reais de ponta a ponta, passagens de bastão (SDR -> Closer na mesma pipeline comercial; Closer -> CS/Onboarding encerrando o Card comercial em Ganho e abrindo Card novo em pipeline separada) e regra de downsell na call.
3. **Definir quantas pipelines existem pelo Teste das 6 coisas** (ver `references/teste-6-coisas-e-lifecycle.md`): só criar pipeline nova se mudarem processo/etapas, critérios, SLA, time ou ciclo; campanha/lançamento, produto ou vendedor não justificam pipeline. Em lançamento, aplicar o **Modelo Híbrido** (funil pré-pipeline no Contato + pipeline de recuperação opcional sem colunas de Inscrito/Engajado).
4. **Instanciar templates base** com apoio de `worksales-templates-biblioteca` (2.2) e **preencher a aba `pipelines` da `controle_migracao.xlsx`**: uma linha por etapa de cada pipeline, com o que o card representa, ordem, quando entra, quando sai, probabilidade (só em vendas), SLA, campos obrigatórios na etapa, etiquetas que a etapa aplica e ciclo de vida. Detalhes longos (tarefas, roteiros) ficam em `3_documentos/planta_casa_nova/`.
5. **Aplicar Lifecycle em 3 camadas:** (1) Conceito no Contato (SQL = aceite/qualificação por vendas, nunca evento de agenda); (2) Quando nasce o objeto **Card**; (3) Mapeamento coluna -> `journey_stage` (1 critério por estágio, nunca 2 estágios na mesma coluna, intermediárias em `mantem`, **nunca usar `pagamento`**; `oportunidade` ainda não existe no produto).
6. **Classificar campos pelo Teste da segunda aplicação e preencher a aba `campos`** (uma linha por campo: `fica_no` Contato ou Oportunidade, tipo, opções, pipelines onde usa e a partir de qual etapa é obrigatório; o mesmo nome usado em `campos_obrigatorios_na_etapa` da aba `pipelines`): se o valor continua o mesmo numa segunda compra/aplicação, é **Contato** (perfil, ICP, faturamento atual, `status_cliente_prd`, `campanha_ativa`, `estagio_lancamento`); se muda por negociação, é **Card** (dor, urgência, orçamento daquela compra, `produto_aplicacao`, `tipo_fechamento`).
7. **Aplicar plano de tags do Cap. 9 e preencher a aba `tags`** (o que marca, quem aplica, quando e em qual pipeline e etapa; o mesmo nome usado em `tags_aplicadas_na_etapa`): estado atual = campo de lista fechada; marco histórico = tag cumulativa permanente (nunca removida, nunca expira). Opt-out vai para `crm_contact_privacy`, nunca tag.
8. **Rodar checklist de aceite do nivelamento** e mostrar ao cliente as abas `pipelines`, `campos` e `tags` (é isso que ele aprova). Confira o cruzamento: todo campo e etiqueta citado numa etapa existe na sua aba, e todo campo de Oportunidade diz em qual pipeline aparece. Depois, gate `planta_aprovada`.

## Regras invioláveis
- Leitura é livre; **nunca criar, alterar ou apagar** pipelines, campos, tags ou motivos de perda nesta fase (a execução fica na 2.5, sempre após prévia e aprovação explícita + releitura pelo MCP).
- Nunca usar a estrutura atual da conta ou do CRM antigo como modelo.
- Zero anti-padrões (colunas "No-show", "Follow-up", "Aguardando", "MQL", "SQL", pipeline por campanha/vendedor, tag com expiração ou tag de opt-out).
- Objeto genérico do pipeline é sempre **Card**.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- `3_documentos/contexto_empresa/discovery.md` completo e abas `pipelines`, `campos` e `tags` da `controle_migracao.xlsx` preenchidas, cruzadas entre si e aprovadas.
- Nenhuma exportação de contatos, oportunidades ou conversas pedida nesta etapa.
- 100% das colunas com ficha completa e dono por pipeline.
- Lifecycle sem regressão, sem `pagamento` e seguindo as 3 camadas.
- 100% dos campos marcados como Contato ou Card e com `status_existencia` (`existe`, `existe_diferente` ou `proposto`).
- Motivos de perda em lista fechada por pipeline.
- Gate `planta_aprovada` assinado pelo negócio.

## Próxima skill recomendada
- Se precisa de templates prontos para instanciar: `worksales-templates-biblioteca` (2.2).
- Com `planta_aprovada`: `worksales-origem-auditoria-depara` (2.3).
