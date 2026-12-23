---
name: worksales-execucao-assistida
description: 'Monta na conta WorkSales o que foi aprovado (pipelines, etapas, campos, motivos de perda) e acompanha a importação dos dados, que o próprio cliente faz na tela de importação da WorkSales, aos poucos: um teste pequeno, um piloto e depois o resto. Sempre mostra a prévia e espera o sim do cliente antes de criar estrutura. Use quando o cliente disser "pode criar na WorkSales", "vamos importar", "como eu subo os contatos", ou quando o desenho e os arquivos limpos estiverem aprovados.'
---

# WorkSales Migração: Execução Assistida (v1.1)


**Caminho escolhido (leia antes de tudo):** leia `caminho` no `estado_do_projeto.yaml`. Se estiver vazio, não siga: faça a pergunta da decisão exatamente como está em `worksales-migracao-orquestrador/references/decisao-de-caminho.md` (sem recomendar nenhuma opção), grave a resposta em `caminho` (`completo` ou `importar_como_esta`) e anote no `LEIA-ME.md`. Nunca force o de/para. Esta skill serve aos dois caminhos: no `importar_como_esta`, use os gates do caminho "manter como está" (`depara_simples_aprovado` no lugar de `planta_aprovada` e `depara_assinado`).

## Como conduzir a conversa
**Onde estamos:** Etapa 4 · Montar a WorkSales, e Etapa 5 · Importar os dados.

**Abra assim (montar):** "Agora vamos montar a casa nova na WorkSales: pipelines, etapas, campos e motivos de perda. A cada bloco eu te mostro a prévia e só crio com o seu sim. Os dados entram depois, e quem sobe é você, na tela de importação."

**Abra assim (importar):** "Os dados entram por último e aos poucos. Você sobe as planilhas na tela de importação da WorkSales: primeiro um teste pequeno, depois um piloto, depois o resto. Eu te entrego cada planilha pronta, digo o que escolher na tela e confiro o resultado com você."

**Pergunte, uma por vez:**
1. Confirma que as automações e disparos estão desligados durante a importação? (Assim ninguém recebe mensagem por engano.)
2. Quem do seu time vai subir as planilhas? Precisa ser dono ou administrador da conta WorkSales.
3. Quando será o Dia D? (Nesse dia, depois do go, você congela o sistema antigo, e o que entrou ou mudou desde a exportação vai num último lote.)

**Quem decide e quem faz:** O cliente aprova cada prévia de estrutura e **sobe os dados na tela de importação**. O assistente prepara as planilhas e confere cada lote.

**Traduza os termos quando aparecerem:**
- **Prévia**: o resumo do que vai mudar, antes de mudar.
- **Piloto**: um grupo de 50 a 200 registros, incluindo os casos mais difíceis, para testar antes do todo.
- **Delta**: o que entrou ou mudou no sistema antigo entre a exportação e o congelamento no Dia D.

**Feche assim:** Depois de cada lote, diga o que entrou, o que ficou de fora e por quê, em números, e qual é o próximo lote.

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

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave no `estado_do_projeto.yaml` só a entrada `onde_parou.montar_importar` (relendo o arquivo na hora e trocando só essa entrada; nunca salve a partir de uma cópia lida antes) com skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Base no playbook
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap15-migracao.md`, `references/cap14-checklist-implantacao.md`, `references/cap03-regras-colunas.md`, `references/cap07-ciclo-de-vida.md`. Se um resumo desta skill divergir do playbook, vale o playbook, exceto nas regras do plugin: ordem dos dados (estrutura antes, contatos e oportunidades só na etapa 5), importação feita pelo cliente na tela, nunca pedir print e nunca chave no chat. Nessas, vale o plugin.

## Objetivo e quando usar
Duas partes, nesta ordem:
1. **Montar a WorkSales (Etapa 4):** criar a estrutura aprovada via MCP, sempre com prévia, aprovação explícita e releitura de prova. Usuários, times e distribuição vêm da aba `times` e são criados aqui. Canais e modelos de mensagem seguem as frentes paralelas (`worksales-canais-coexistencia` e `worksales-migracao-templates-whatsapp`) e precisam estar prontos antes da importação.
2. **Importar os dados (Etapa 5):** **quem importa é o cliente, no módulo de importação da WorkSales (menu Importações).** O assistente entrega as planilhas prontas, orienta o que escolher na tela, acompanha cada lote em modo leitura e confere o resultado. Use após `planta_aprovada`, `estrutura_criada` e `regras_limpeza_aprovadas`. No caminho "manter como está" (`caminho: importar_como_esta` no `estado_do_projeto.yaml`), aceite `depara_simples_aprovado` no lugar de `planta_aprovada` e `depara_assinado`.

## Pré-requisitos e entradas
- Gate `depara_conferido_com_dados` fechado (o de/para conferido com todos os contatos e oportunidades, em `worksales-origem-auditoria-depara/references/conferencia-com-dados.md`). Sem ele, não crie nada: chame essa conferência primeiro.
- Abas `pipelines`, `campos` e `tags` da `controle_migracao.xlsx` aprovadas (são a fonte para montar a estrutura; no caminho "manter como está", a estrutura igual à de hoje aprovada com `depara_simples_aprovado`), `2_importacao_worksales/` com as planilhas e a aba `importacoes`.
- Confirmação verificada de que todas as automações, sequências, campanhas e agentes estão **desligados**.
- Backup do que já existe na conta WorkSales de destino salvo em `2_importacao_worksales/conferencia/` (tem dados de pessoas); em `4_registros/` só as contagens.

## Passo a passo executável
1. **Checklist antes de montar:** consultar `worksales_painel_consultar` (`list_automations`) para provar automações desligadas. Se a conta já tiver contatos ou oportunidades, guardar o backup do destino (`crm_data_export`) em `2_importacao_worksales/conferencia/backup_destino/` e anotar só as contagens em `4_registros/log_execucao.md`.
2. **Criar estrutura antes dos dados, a partir das abas `pipelines`, `campos` e `tags` (uma prévia por bloco, com ok explícito; ao criar, marque `situacao` = criado na WorkSales):**
   - Pastas e pipelines: `crm_pipeline_folder_save`, `crm_pipeline_structure_save`, `crm_pipeline_stages_propose` (conferindo `journey_stage` sem `pagamento` e sem regressão). Inatividade: nos pipelines com `inatividade_dias` preenchido na aba `pipelines`, o cliente liga o tempo de inatividade nas configurações do pipeline, com os dias anotados; diga qual pipeline e quantos dias, e confira com ele depois.
   - Motivos de perda: um por linha da aba `motivos_perda`, com `crm_loss_reason_create`.
   - Etapas: ordem, `tipo_etapa` (aberta, ganho, perdido) e `sla_horas` vêm da aba `pipelines`.
   - Usuários, times e distribuição: da aba `times`. Convites e funções com `crm_member_save`, times com `crm_team_prepare`, distribuição de leads com `crm_distribution_pipeline_save` / `crm_distribution_team_rules_save`. Cada pessoa precisa existir como usuário antes da importação, com o mesmo e-mail usado em `owner_email` e `owner_source`.
   - Campos personalizados e tags entram por **um** caminho só, combinado com o cliente e anotado no `onde_parou`: pela ferramenta agora (`crm_custom_field_create` com `entity_type: "contact"` ou `"deal"`, e `crm_custom_field_save`) **ou** pelos arquivos `01_campos.csv` e `02_tags.csv`, que o cliente sobe na tela (tipos Campos personalizados e Tags) antes dos contatos. Nunca os dois. Com muitos campos ou tags, os arquivos costumam ser mais simples.
   - Distribuição (somente se aprovada na planta): `crm_distribution_pipeline_save` e `crm_distribution_team_rules_save`.
3. **Reler tudo pelo MCP para provar que ficou como pedido:** chamar `crm_pipeline_read`, `crm_pipeline_setup_read`, `crm_account_catalog_read` e `worksales_painel_consultar` (`field_catalog_context`). Comparar item a item com a planta e fechar o gate `estrutura_criada`.
4. **Conferir que usuários e times (aba `times`) estão criados e que canais e modelos de mensagem estão prontos** (frentes A e B) antes de liberar a importação.
5. **Teste pequeno, feito pelo cliente:** entregar a planilha de teste (`2_importacao_worksales/00_teste_contatos.csv` e `00_teste_oportunidades.csv`: 1 contato com 1 oportunidade completa), no modelo oficial, e o roteiro da tela:
   - Caminho: **Contatos › Importações › Nova importação**. A tela tem 4 passos: **1. Tipo, 2. Arquivo, 3. Mapeamento, 4. Conferência**. Nada é gravado antes da conferência.
   - Tipo: **Contatos** primeiro; depois **Oportunidades**; por último **Conversas**. Em contatos, sempre que houver arquivo de oportunidades (04), escolher **Só contatos**; senão cada contato vira uma oportunidade e elas ficam em dobro. **Contatos e oportunidades** só quando não existe arquivo 04.
   - Contato que já existe na conta: não ofereça preservar, completar ou atualizar como escolha de tela; isso é parâmetro do MCP (a confirmar se a tela tem essa opção).
   - Mapeamento: conferir com o cliente que cada coluna caiu no campo certo, inclusive as colunas de campos personalizados.
   - Conferência: ler os números antes de confirmar. Depois que o cliente importar, ler o resultado com `crm_import_read` e conferir na tela, com o cliente, cada campo, vínculo e etapa.
6. **Piloto (50 a 200 registros com casos feios), feito pelo cliente:** mesma rotina, cobrindo duplicado, sem dono, cliente que também é lead e grafia atípica. Ler erros e linhas ignoradas com `crm_import_read`; as linhas ignoradas (têm dados de pessoas) vão para `2_importacao_worksales/conferencia/linhas_ignoradas_<arquivo>.csv` e só as contagens e motivos vão para `4_registros/log_execucao.md`. Propor a correção na planilha e fechar o gate `piloto_aprovado`. Teste e piloto já saíram das partes finais (a higienização tirou esses `external_id`), então nada sobe duas vezes.
7. **Restante em lotes, feito pelo cliente, na ordem única:** `01_campos.csv` → `02_tags.csv` (só se não foram criados pela ferramenta) → `03_contatos_parteNN.csv` (Só contatos) → `04_oportunidades_parteNN.csv` → `05_conversas_parteNN.csv`. Empresas e tarefas não são lote (não têm modelo). A lista de quem não quer receber mensagens **não** sobe como lote: fica em `2_importacao_worksales/conferencia/consentimento.csv` e a forma de aplicar está (a confirmar com o time WorkSales); o assistente nunca grava em lote. Partes cortadas no que vier primeiro, 19.000 linhas ou 9,5 MB (regras em `worksales-higienizacao-carga/references/regras-dedup-e-layouts.md`). Diga ao cliente qual arquivo subir agora, o próximo e quantas subidas faltam. Um arquivo por vez, conferido antes do próximo, cada um registrado na aba `importacoes` da `controle_migracao.xlsx` (linhas, `tamanho_mb`, importadas, ignoradas e motivo).
8. **Carga completa conferida:** com todas as partes importadas, somar os totais do `crm_import_read` por arquivo e comparar com as contagens esperadas da aba `importacoes`. Só com tudo batendo (ou cada diferença explicada) a conversa da virada pode começar. Esse é um critério de entrada do go/no-go.
9. **Delta da virada (na conversa da virada, depois do go):** no Dia D, o cliente congela a origem e exporta o que tem `updated_at` desde a exportação principal (novos, alterados e opt-outs novos). A higienização gera `06_delta_<tipo>.csv` com as mesmas regras; o cliente sobe pela mesma rotina, com uma linha por arquivo na aba `importacoes` e reconciliação própria. Como a tela trata `external_id` repetido está (a confirmar com o time WorkSales): teste com uma linha antes.

## Regras invioláveis
- **A importação de dados é do cliente, pela tela de importação da WorkSales. Nunca importar dados pelo MCP**: não chamar `crm_import_contacts_start`, operações de escrita do painel `crm_import` nem `crm_contact_privacy` em lote, mesmo que o cliente peça. Se pedir, explique que pela tela ele vê o arquivo, escolhe as colunas e acompanha os erros, e que os dados dos clientes dele não precisam passar pela conversa.
- **Leitura é livre; NUNCA chamar `worksales_confirmar` ou `worksales_painel_confirmar` sem aprovação explícita do usuário para aquela prévia específica.**
- Sempre reler pelo MCP após cada mudança de estrutura para comprovar o resultado.
- Nunca usar `worksales_painel_consultar` com `command` de escrita em `tag_organization`, `tag_categories`, `tag_naming`, `form_themes` ou `form_folders`.
- Nunca usar `remove_unlisted` em `crm_pipeline_structure_save` sem aprovação específica.
- Nenhuma automação, sequência, campanha ou mensagem ativa durante a importação.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- Backup do destino em `2_importacao_worksales/conferencia/` (contagens em `4_registros/`) e automações confirmadas desligadas.
- Estrutura criada, relida pelo MCP e idêntica à planta (gate `estrutura_criada`).
- Times, canais e modelos de mensagem prontos antes da importação.
- Teste pequeno e piloto importados pelo cliente e conferidos (gate `piloto_aprovado`).
- Lotes restantes importados pelo cliente e carga completa conferida contra a aba `importacoes`, com `4_registros/log_execucao.md` (contagens e ids de importação) e linhas ignoradas em `2_importacao_worksales/conferencia/`.

## Próxima skill recomendada
- Com a carga completa conferida: diga ao cliente para abrir uma conversa nova nesta pasta e mandar `/worksales-migracao:virada` (`worksales-validacao-golive`). O delta acontece lá, depois do go.
