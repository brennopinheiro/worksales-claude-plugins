---
name: worksales-higienizacao-carga
description: 'Limpa e prepara os dados antes de entrar na WorkSales: junta duplicados (inclusive o 9º dígito do celular), resolve conflitos, separa negociações vivas do histórico, preserva quem pediu para não receber mensagens e gera os arquivos de importação. Use quando o cliente perguntar "como eu limpo minha base", "tenho contato duplicado", "o que eu importo", ou depois que o mapa de/para foi aprovado.'
---

# WorkSales Migração: Higienização e Preparação de Carga (v1.0)

## Como conduzir a conversa
**Onde estamos:** Etapa 5 · Importar os dados (preparar as planilhas).

**Abra assim:** "Antes de importar, vamos limpar. Vou juntar contatos repetidos, arrumar telefones e separar o que ainda está vivo do que é só histórico. Nada entra na WorkSales nesta etapa: eu gero as planilhas e você aprova as regras. Depois, quem sobe as planilhas é você, na tela de importação."

**Pergunte, uma por vez:**
1. Agora sim: exporte do sistema antigo os contatos, as oportunidades e, se formos levar o histórico, as conversas, e salve em `1_sistema_antigo/` sem mexer nos arquivos. (É a primeira vez que pedimos dados de pessoas; a estrutura já está aprovada.)
2. Quando dois cadastros da mesma pessoa discordam, qual vale mais: o de quem já comprou, o mais completo ou o mais recente? (O padrão é nessa ordem.)
3. Até quantos dias atrás uma negociação ainda conta como viva? (O comum é 30 a 60 dias.)
4. Você tem lista de quem pediu para não receber mensagens ou e-mails? Ela entra protegida.

**Quem decide:** O cliente aprova as regras de conflito e a lista de quem não quer receber mensagens. Antes de seguir, mostre ao cliente os números da amostra para ele conferir.

**Traduza os termos quando aparecerem:**
- **Duplicado**: a mesma pessoa cadastrada mais de uma vez.
- **Negociação viva**: está em andamento e entra aberta, com dono.
- **Opt-out**: a pessoa pediu para não receber contato; isso é respeitado sempre.

**Feche assim:** Mostre o antes e depois em números e uma amostra de 5 registros limpos. Peça a aprovação das regras.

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
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap15-migracao.md`, `references/cap16-canais-consentimento.md`, `references/anexo-a-csvs.md`. Se um resumo desta skill divergir do playbook, vale o playbook.

## Objetivo e quando usar
Transformar os exports brutos da origem em arquivos limpos, deduplicados e validados no layout exato da importação da WorkSales, com regras explícitas de conflito e consentimento. Use na Fase 4, após `depara_assinado` e antes de qualquer carga.

## Pré-requisitos e entradas
- Aba `de_para` da `controle_migracao.xlsx` assinado (gate `depara_assinado`).
- Exportação de contatos, oportunidades e conversas, pedida nesta etapa (nunca antes), intocada em `1_sistema_antigo/`.
- Regras de consentimento/LGPD e lista de supressão do cliente.
- Decisão da regra dos 3 baldes do Dia D (vivos abertos, encerrados recentes e arquivo histórico).

## Passo a passo executável
1. **Ler destino (somente leitura):** consultar `crm_contact_search`, `crm_data_export`, `crm_import_read` e `worksales_painel_consultar` (`field_catalog_context`) para saber o que já existe na conta e evitar sobrescrita acidental.
2. **Normalizar identidade e deduplicar:**
   - Telefones em E.164 (+DDI + DDD + **regra do 9º dígito do Brasil**), e-mail em minúsculas sem espaços e `external_id` da origem preservado em todo registro.
   - Aplicar regra de sobrevivência em conflito: 1º registro com compra/cliente confirmado; 2º campo mais completo; 3º mais recente. Conflitos de significado vão para `2_importacao_worksales/conferencia/conflitos.csv` com decisão humana.
3. **Aplicar a regra dos 3 baldes do Dia D:** separar Cards vivos (ex.: 30 a 60 dias, entram abertos com dono), encerrados recentes (para métricas/cohort) e legado morto (arquivado fora, sem poluir o Kanban). Remover dados de teste e inativos.
4. **Garantir consentimento e opt-out:** gerar `2_importacao_worksales/conferencia/consentimento.csv` mapeando opt-in, opt-out e supressão por canal para a privacidade nativa `crm_contact_privacy`. Nunca descartar opt-out nem transformar em tag comum.
5. **Gerar os arquivos finais em `2_importacao_worksales/`:** separar por entidade no formato da importação da WorkSales (contatos, cards, campos, tags cumulativas e, se decidido na F6, mensagens) copiando o cabeçalho exato dos modelos em `assets/modelos-importacao/` (regras de formato em `references/regras-dedup-e-layouts.md`). Ler os exports que o cliente salvou em `1_sistema_antigo/` sem alterar os originais. Nomear na ordem de subida (`01_campos.csv`, `02_tags.csv`, `03_contatos_parte01.csv`, `04_oportunidades_parte01.csv`, `05_conversas_parte01.csv`) e dividir em partes de 19 mil linhas (nunca mais de 19.950; o limite da tela é 20 mil) e até 10 MB, com o cabeçalho em cada parte.
6. **Preencher a aba `importacoes` da `controle_migracao.xlsx` (uma linha por arquivo) e o log de transformações em `4_registros/`:** documentar ordem de carga, política de `contatos_existentes` (`preserve` por padrão; `fill_empty` para completar lacunas; `update` só com ok explícito), contagens esperadas por pipeline/etapa/tag/valor e recorte de 1 registro + piloto (50 a 200 registros com casos feios).
7. **Submeter para aprovação** das regras de conflito e da lista de supressão (gate `regras_limpeza_aprovadas`).

## Regras invioláveis
- Leitura é livre; **nunca chamar `crm_import_contacts_start` nem criar, alterar, apagar ou enviar nada na WorkSales** (quem importa é o cliente, na tela de importação da WorkSales, acompanhado pela skill `worksales-execucao-assistida`). Esta skill gera somente arquivos e relatórios.
- Nunca descartar opt-out ou lista de supressão.
- Nunca inventar datas ou histórico ausente: usar data de corte explícita.
- Respeitar sempre a terminologia **Card** (mesmo quando o layout técnico usar `deals`).

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- `2_importacao_worksales/conferencia/regras_dedup.md`, `2_importacao_worksales/conferencia/conflitos.csv`, `2_importacao_worksales/conferencia/consentimento.csv` e log de transformações salvos.
- Arquivos finais em `2_importacao_worksales/` sem duplicatas de telefone/e-mail e com 100% de `external_id`.
- Aba `importacoes` da `controle_migracao.xlsx` com contagens esperadas para reconciliação na Fase 7 e amostras prontas (1 registro e piloto).
- Gate `regras_limpeza_aprovadas` assinado pelo responsável de negócio e LGPD.

## Próxima skill recomendada
- Com `regras_limpeza_aprovadas`: `worksales-execucao-assistida` (2.5).
