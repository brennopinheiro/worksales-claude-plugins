---
name: worksales-origem-auditoria-depara
description: 'Faz o raio-x dos dados do CRM antigo (exports ou conexão de leitura), mostra a sujeira e decide, item por item, o que vai para a WorkSales, como se transforma e o que fica para trás. Use quando o cliente disser "exportei meus dados", "o que eu faço com as colunas e tags antigas", "vou migrar do HubSpot/RD/Pipedrive/ActiveCampaign/Kommo", ou depois que o desenho da casa nova foi aprovado.'
---

# WorkSales Migração: Auditoria de Origem e De/Para (v1.0)

## Como conduzir a conversa
**Onde estamos:** Etapa 3 · Fazer o de/para.

**Abra assim:** "Agora vamos olhar o que existe no seu sistema antigo, só lendo, sem mudar nada lá. Vou te mostrar o que está sujo e, para cada coisa, propor um destino na casa nova: levar como está, transformar, guardar fora ou descartar."

**Pergunte, uma por vez:**
1. (Só se o sistema não tiver conector.) Você consegue me passar a lista de funis e etapas, campos e etiquetas de hoje? Pode copiar da tela de configurações. Contatos e oportunidades ficam para depois, na importação.
2. Quem do time usa esse sistema no dia a dia e pode me explicar o que significa cada coluna e tag estranha?
3. Tem alguma informação que vocês consideram sagrada e não pode se perder?

**Quem decide:** O cliente (dono do negócio) aprova o mapa de/para. Antes de aprovar, mostre ao cliente as transformações delicadas: colunas de espera, pipelines por campanha, tags de estado e opt-outs.

**Traduza os termos quando aparecerem:**
- **De/para**: a tabela que diz "isto do sistema antigo vira aquilo na WorkSales".
- **Sujeira**: duplicados, telefones incompletos, campos vazios, contatos sem dono.
- **Anti-padrão**: um jeito de organizar que parece prático mas atrapalha (ex.: coluna "No-show").

**Feche assim:** Resuma em números ("são 4 funis com 31 etapas, 46 campos e 23 tags; 23 tags viram 6 campos e 9 etiquetas") e peça a aprovação do mapa.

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
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap02-onde-isso-mora.md`, `references/cap12-anti-padroes.md`, `references/cap15-migracao.md`, `references/cap09-plano-de-tags.md`. Se um resumo desta skill divergir do playbook, vale o playbook.

## Objetivo e quando usar
Auditar a estrutura do CRM de origem (sem dados de pessoas), barrar mapeamentos 1 para 1 que transportam bagunça e produzir a matriz de/para transformacional assinada pelo negócio. Use na Fase 3, somente após o gate `planta_aprovada`.

## Pré-requisitos e entradas
- Gate `planta_aprovada` fechado e pasta `3_documentos/planta_casa_nova/` completa.
- A estrutura do CRM de origem em `1_sistema_antigo/leitura/` e na aba `inventario_origem` (pipelines, etapas, campos, tags, usuários, motivos de perda e quantidades), lida pelo conector ou listada pelo cliente. Sem exportação de contatos, oportunidades ou conversas: ela só vem na etapa 5.
- Abas `pipelines`, `campos` e `tags` da `controle_migracao.xlsx` preenchidas e aprovadas (`planta_aprovada`).
- Entrevistas curtas com quem opera o CRM antigo para validar o significado real de colunas e tags.

## Passo a passo executável
1. **Ler origem:** se a origem for outra conta WorkSales, usar somente leitura (`crm_data_export`, `crm_pipeline_read`, `crm_opportunity_list`, `crm_contact_search`, `crm_record_history_read`, `crm_note_list`, `worksales_painel_consultar` com `field_catalog_context`, `contact_tag_usage`, `list_automations`). Se a origem for Front, Kommo, Clint, Datacrazy, RD Station CRM ou Pipedrive e `origem_conexao` mostrar o sistema conectado, ler direto com as ferramentas `origem_*` (lista em `worksales-migracao-setup/references/origem-por-chave.md`) e salvar o lido em `1_sistema_antigo/leitura/` como CSV datado. Para outro CRM externo, usar a lista de estrutura que o cliente passou em `1_sistema_antigo/leitura/`.
2. **Preencher a aba `inventario_origem` da `controle_migracao.xlsx`:** listar todo objeto antigo com tipo, se fica no contato ou na oportunidade, pipeline onde aparece, volume, percentual de preenchimento e valores distintos. Campos quase vazios e colunas-lixo saem daqui; duplicados e telefones são tratados na etapa 5 (`worksales-higienizacao-carga`), com os dados exportados.
3. **Passar cada objeto no teste rápido e no detector de anti-padrões** (ver `references/regras-anti-padroes-depara.md`):
   - Colunas "No-show", "Reagendou", "Follow-up", "Aguardando" -> viram evento, campo de contagem ou tarefa.
   - Colunas "MQL", "SQL", "Cliente" -> viram mapeamento `journey_stage` (3 camadas), nunca coluna com nome de lifecycle.
   - Pipeline por campanha/lançamento ou vendedor -> vira campo `campanha_ativa` + tag `campaign_prd_<sigla>*` ou dono do Card (ou Modelo Híbrido de Lançamento).
   - Tags transitórias/com expiração, perfil, origem ou opt-out -> viram campos de lista fechada, origem nativa ou `crm_contact_privacy`.
4. **Montar a aba `de_para` da `controle_migracao.xlsx` linha a linha** (o `objeto_novo` usa exatamente o nome das abas `pipelines`, `campos` ou `tags`, e a coluna `veio_de` dessas abas recebe o nome antigo, para o cruzamento ficar dos dois lados): para cada objeto antigo, registrar decisão (`migrar como está`, `transformar`, `arquivar`, `descartar`), objeto novo (Contato, Card, etapa, campo, tag cumulativa, tarefa, privacidade), regra de transformação, exemplo real, dono, `status_existencia` (`existe`, `existe_diferente`, `proposto`) e `substituto_hoje`.
5. **Tratar destinos que ainda não existem no produto:** marcar diário de eventos, `oportunidade` no `journey_stage` e escrita em campo personalizado no Flow Builder como `proposto`/`existe_diferente`, indicando o contorno de hoje.
6. **Submeter para assinatura do negócio** (gate `depara_assinado`).

## Regras invioláveis
- Leitura é livre; esta skill gera apenas arquivos e **nunca cria, altera, apaga ou envia nada na origem nem na WorkSales** (qualquer mudança real ocorre só na Fase 5 após aprovação explícita do usuário + releitura pelo MCP).
- Nunca propor mapeamento 1 para 1 sem checar anti-padrões e o teste rápido dos 7 objetos.
- Nunca migrar tag de opt-out como tag comum (vai para `crm_contact_privacy`).
- Todo objeto de destino usa terminologia **Card** (nunca "Oportunidade" como objeto).

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- Aba `inventario_origem` da `controle_migracao.xlsx` com números reais de volume e preenchimento.
- Nenhuma exportação de contatos, oportunidades ou conversas pedida nesta etapa.
- Aba `de_para` da `controle_migracao.xlsx` com 100% dos objetos da origem classificados, sem linha órfã e com `status_existencia` + `substituto_hoje`.
- Zero anti-padrão aprovado silenciosamente (qualquer exceção exige justificativa escrita e assinatura do dono).
- Gate `depara_assinado` aprovado pelo negócio.

## Próxima skill recomendada
- Com `depara_assinado`: `worksales-higienizacao-carga` (2.4).
