---
name: worksales-higienizacao-carga
description: 'Limpa e prepara os dados antes de entrar na WorkSales: junta duplicados (inclusive o 9º dígito do celular), resolve conflitos, separa negociações vivas do histórico, preserva quem pediu para não receber mensagens e gera os arquivos de importação. Use quando o cliente perguntar "como eu limpo minha base", "tenho contato duplicado", "o que eu importo", ou depois que o mapa de/para foi aprovado.'
---

# WorkSales Migração: Higienização e Preparação de Carga (v1.0)


**Caminho escolhido (leia antes de tudo):** leia `caminho` no `estado_do_projeto.yaml`. Se estiver vazio, não siga: faça a pergunta da decisão exatamente como está em `worksales-migracao-orquestrador/references/decisao-de-caminho.md` (sem recomendar nenhuma opção), grave a resposta em `caminho` (`completo` ou `importar_como_esta`) e anote no `LEIA-ME.md`. Nunca force o de/para. Esta skill serve aos dois caminhos: no `importar_como_esta`, use os gates do caminho "manter como está" (`depara_simples_aprovado` no lugar de `planta_aprovada` e `depara_assinado`).

## Como conduzir a conversa
**Onde estamos:** Etapa 5 · Importar os dados (preparar as planilhas).

**Abra assim:** "Antes de importar, vamos limpar. Vou juntar contatos repetidos, arrumar telefones e separar o que ainda está vivo do que é só histórico. Nada entra na WorkSales nesta etapa: eu gero as planilhas e você aprova as regras. Depois, quem sobe as planilhas é você, na tela de importação."

**Pergunte, uma por vez:**
1. A exportação de contatos e oportunidades já está em `1_sistema_antigo/` (foi pedida para conferir o de/para). Peça de novo só se ela tiver mais de 48 horas. Se formos levar o histórico, exporte agora as conversas e salve na mesma pasta, sem mexer nos arquivos.
2. Quando dois cadastros da mesma pessoa discordam, qual vale mais: o de quem já comprou, o mais completo ou o mais recente? (O padrão é nessa ordem.)
3. Até quantos dias atrás uma negociação ainda conta como viva? (O comum é 30 a 60 dias.)
4. Você tem lista de quem pediu para não receber mensagens ou e-mails? Ela fica guardada à parte e protegida. Como ela é aplicada na WorkSales ainda vamos confirmar com o time WorkSales; até lá, ninguém dessa lista recebe disparo.

**Quem decide:** O cliente aprova as regras de conflito e a lista de quem não quer receber mensagens. Antes de seguir, mostre ao cliente os números da amostra para ele conferir.

**Traduza os termos quando aparecerem:**
- **Duplicado**: a mesma pessoa cadastrada mais de uma vez.
- **Negociação viva**: está em andamento e entra aberta, com dono.
- **Opt-out**: a pessoa pediu para não receber contato; isso é respeitado sempre.

**Feche assim:** Mostre o antes e depois em números e uma amostra de 5 registros limpos. Peça a aprovação das regras.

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
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap15-migracao.md`, `references/cap16-canais-consentimento.md`, `references/anexo-a-csvs.md`. Se um resumo desta skill divergir do playbook, vale o playbook, exceto nas regras do plugin: ordem dos dados (estrutura antes, contatos e oportunidades só na etapa 5), importação feita pelo cliente na tela, nunca pedir print e nunca chave no chat. Nessas, vale o plugin.

## Objetivo e quando usar
Transformar os exports brutos da origem em arquivos limpos, deduplicados e validados no layout exato da importação da WorkSales, com regras explícitas de conflito e consentimento. Use na Etapa 5, após `depara_assinado` e antes de qualquer carga. No caminho "manter como está" (`caminho: importar_como_esta` no `estado_do_projeto.yaml`), aceite `depara_simples_aprovado` no lugar de `depara_assinado` e não exija `planta_aprovada`.

## Pré-requisitos e entradas
- Aba `de_para` da `controle_migracao.xlsx` assinada (gate `depara_assinado`; no caminho "manter como está", `depara_simples_aprovado`).
- Exportação de contatos e oportunidades da conferência do de/para (gate `depara_conferido_com_dados`), intocada em `1_sistema_antigo/`; conversas, pedidas nesta etapa.
- Regras de consentimento/LGPD e lista de supressão do cliente.
- Decisão da regra dos 3 baldes do Dia D (vivos abertos, encerrados recentes e arquivo histórico).

## Passo a passo executável
1. **Ler o destino (somente leitura, sem baixar dados de pessoas):** `crm_import_read` (importações anteriores e seus totais), `worksales_painel_consultar` (`field_catalog_context`) e contagens agregadas; `crm_contact_search` só para conferir um caso específico. Não exporte a base do destino aqui (o backup do destino é da execução, em `2_importacao_worksales/conferencia/`).
2. **Normalizar identidade:**
   - E-mail em minúsculas, sem espaços. `external_id` da origem preservado em todo registro.
   - Telefone para E.164, nesta ordem: (a) tirar tudo que não é dígito, lembrando se o original começava com `+` ou `00`; (b) número com DDI de outro país (começa com `+` ou `00` e não é 55) é estrangeiro: mantém o DDI como veio e não passa pela regra brasileira; (c) só acrescente `+55` quando o tamanho bater com número brasileiro: 10 ou 11 dígitos (DDD + número) ou 12 ou 13 já com o 55; (d) sem DDD (8 ou 9 dígitos) ou tamanho que não bate: não adivinhe, mande para `2_importacao_worksales/conferencia/conflitos.csv` com o motivo (`sem_ddd` ou `tamanho_invalido`); (e) **9º dígito só para celular:** depois do DDD, número de 8 dígitos começando com 6 a 9 é celular antigo e ganha o 9; começando com 2 a 5 é fixo e fica com 8 dígitos, sem o 9.
   - Conte e mostre ao cliente: telefones normalizados, estrangeiros mantidos, enviados para conflitos e descartados (vazios ou lixo), por motivo.
3. **Deduplicar e gerar o mapa de merge:**
   - Chave: telefone normalizado (principal) e e-mail (segunda). Celular com e sem o 9º dígito é o mesmo quando DDD e os 8 dígitos finais batem.
   - **Regra 0 (consentimento):** se qualquer cadastro do grupo de duplicados tem opt-out, o sobrevivente fica com opt-out.
   - Sobrevivência: 1º quem comprou ou é cliente confirmado; 2º o mais completo; 3º o mais recente. Conflitos de significado (ex.: donos diferentes em oportunidades abertas) vão para `2_importacao_worksales/conferencia/conflitos.csv` com decisão humana.
   - Gerar `2_importacao_worksales/conferencia/mapa_merge.csv` (`external_id_perdedor;external_id_sobrevivente;chave;motivo`).
   - Antes de dividir em partes, reescrever `contact_external_id` nos arquivos 04 (oportunidades) e 05 (conversas) trocando cada perdedor pelo sobrevivente. Conferir que nenhuma linha de 04 ou 05 aponta para um id perdedor.
4. **Aplicar a regra dos 3 baldes do Dia D:** separar oportunidades vivas (ex.: 30 a 60 dias, entram abertas com dono), encerradas recentes (para métricas) e legado morto (fica fora, só no backup, sem poluir o Kanban). Remover dados de teste e inativos.
5. **Consentimento e opt-out:** gerar `2_importacao_worksales/conferencia/consentimento.csv` (`external_id;canal;situacao;origem_da_informacao;data`, com `situacao` = opt_in, opt_out ou supressao), já com os ids sobreviventes. Na carga, a lista entra pela coluna `opt_out` do modelo de contatos (`1` = não contatar; vazio ou `0` não muda nada, e o arquivo nunca reativa ninguém): marque `1` em cada cadastro da lista e nos outros com o mesmo telefone ou e-mail (regra em `references/regras-dedup-e-layouts.md`). Nunca descartar e nunca transformar em etiqueta comum.
5a. **Contatos sem telefone e sem e-mail, e sem nome:** conte e proponha ao cliente deixar de fora os sem telefone e sem e-mail; sem nome mas com e-mail ou telefone, proponha usar o e-mail ou o telefone como nome (o nome é obrigatório no modelo). Decisão do cliente; regra em `references/regras-dedup-e-layouts.md`.
5b. **Etiquetas só no contato:** as etiquetas das oportunidades vão para a coluna `tags` do contato, sem repetir (regra em `references/regras-dedup-e-layouts.md`). **Etiquetas com o nome novo:** se o de/para trocou ou juntou etiquetas, troque cada etiqueta dos contatos e oportunidades pelo `objeto_novo` do de/para ao gerar os arquivos, como em `worksales-origem-auditoria-depara/references/padronizar-etiquetas.md`. Nunca suba com os nomes antigos para arrumar dentro da WorkSales.
6. **Gerar os arquivos finais em `2_importacao_worksales/`** com o cabeçalho exato dos modelos em `assets/modelos-importacao/` (regras de formato em `references/regras-dedup-e-layouts.md`), lendo os exports de `1_sistema_antigo/` sem alterar os originais. Ordem única de subida: `01_campos.csv` → `02_tags.csv` → `03_contatos_parteNN.csv` → `04_oportunidades_parteNN.csv` → `05_conversas_parteNN.csv` (só se o histórico foi decidido na frente A, gate `historico_mensagens_decidido`) → `06_delta_<tipo>.csv` (na virada). Campos e tags entram por **um** caminho só: se o assistente já criou pela ferramenta na Etapa 4, não gere 01 e 02; se não, eles sobem pela tela com 01 e 02. Coluna extra no fim do arquivo só para campo personalizado. Motivo de perda não tem coluna no modelo: não prometa que entra (a confirmar com o time WorkSales).
6a. **Contatos, oportunidades e conversas em JSON (opcional, além da planilha):** se a importação da conta aceitar JSON, os arquivos 00, piloto, 03, 04 e 05 podem sair em `.json`, no modelo `assets/modelos-importacao/modelo-contacts.json`, `modelo-deals.json` e `modelo-messages.json`; contatos e oportunidades levam também notas internas, Instagram e campos personalizados pelo nome. Regras em `references/formato-json.md`; confira tudo com `scripts/conferir_json.py` antes de entregar. Sem confirmação de que a conta aceita JSON, fique na planilha.
6b. **Conversas:** uma linha (ou objeto) por mensagem de texto, com `conversation_external_id` juntando a conversa e `sent_at` com fuso; anexos não vão. O telefone das conversas só localiza o contato: **troca de número se faz importando Contatos de novo** com o mesmo `external_id` e o `phone_e164` novo, escolhendo atualizar os que já existem, antes das conversas (regra em `references/formato-json.md`). Em JSON, gere as partes com `scripts/conversas_json.py`.
7. **Teste e piloto antes das partes:** monte `00_teste_<tipo>.csv` (1 contato com 1 oportunidade completa) e `piloto_<tipo>.csv` (50 a 200 registros com casos feios). Depois gere as partes finais **excluindo os `external_id` já usados no teste e no piloto**, para nada subir duas vezes. Registre isso na aba `importacoes` (linha do teste e do piloto, e na observação das partes: "sem os ids do teste e do piloto").
8. **Dividir e avisar o volume:** corte cada parte no que vier primeiro, **19.000 linhas ou 9,5 MB**, medido no arquivo final (com aspas e cabeçalho); nunca mais de 19.950 linhas nem 10 MB (limite da tela: 20 mil linhas e 10 MB). Cabeçalho em todas as partes; contatos e oportunidades divididos na mesma ordem (por data de criação). Diga ao cliente o volume em subidas ("são 4 partes de contatos, 2 de oportunidades e 12 de conversas: 18 subidas"). Quando o histórico de conversas for gigante, ofereça deixar as conversas antigas fora da WorkSales, guardadas no backup em `1_sistema_antigo/`.
9. **Preencher a aba `importacoes` da `controle_migracao.xlsx` (uma linha por arquivo, com `tamanho_mb`) e o log de transformações em `4_registros/` (só contagens, nunca dados de pessoas):** ordem de carga, contagens esperadas por pipeline/etapa/situação/valor e o recorte de teste e piloto. Contato que já existe na conta: a política `preserve`/`fill_empty`/`update` é parâmetro do MCP, não da tela; não ofereça como escolha de tela (a confirmar se a tela tem essa opção).
10. **Submeter para aprovação** as regras de conflito, o mapa de merge e a lista de consentimento (gate `regras_limpeza_aprovadas`).

## Regras invioláveis
- Leitura é livre; **nunca chamar `crm_import_contacts_start` nem `crm_contact_privacy` em lote, nem criar, alterar, apagar ou enviar nada na WorkSales** (quem importa é o cliente, na tela de importação da WorkSales, acompanhado pela skill `worksales-execucao-assistida`). Esta skill gera somente arquivos e relatórios.
- Nunca descartar opt-out ou lista de supressão, nem transformá-los em tag comum.
- Ao cliente, fale em partes de até 19 mil linhas, nunca no limite de 20 mil da tela.
- Nunca inventar datas ou histórico ausente: usar data de corte explícita.
- Para o cliente, o termo é **Oportunidade** (nome da tela e do modelo); "card" é só sinônimo.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- `2_importacao_worksales/conferencia/regras_dedup.md`, `2_importacao_worksales/conferencia/conflitos.csv`, `2_importacao_worksales/conferencia/mapa_merge.csv`, `2_importacao_worksales/conferencia/consentimento.csv` e log de transformações (só contagens) salvos.
- Arquivos finais em `2_importacao_worksales/` sem duplicatas de telefone/e-mail, com 100% de `external_id`, nenhum `contact_external_id` apontando para id perdedor e nenhuma parte acima de 19.000 linhas ou 9,5 MB.
- Aba `importacoes` da `controle_migracao.xlsx` com contagens esperadas e `tamanho_mb` para a reconciliação da Etapa 6, e amostras prontas (teste e piloto) já fora das partes.
- Gate `regras_limpeza_aprovadas` assinado pelo responsável de negócio e LGPD.

## Próxima skill recomendada
- Com `regras_limpeza_aprovadas`: `worksales-execucao-assistida`.
