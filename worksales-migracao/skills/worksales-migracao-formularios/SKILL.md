---
name: worksales-migracao-formularios
description: 'Encontra os formulários que o cliente usa fora da WorkSales (Typeform, Tally, Google Forms, Jotform, Fillout, Landbot, Elementor, RD), decide quais continuam e recria em rascunho na WorkSales, cada pergunta no lugar certo (Contato ou Card). Use quando o cliente disser "tenho formulário no Typeform", "minha página de captura", "quero trazer meus formulários", ou quando houver formulários na operação.'
---

# WorkSales Migração: Formulários Externos (v1.0)

## Como conduzir a conversa
**Onde estamos:** Frente paralela C · Formulários.

**Conversa certa:** esta frente roda na sua própria conversa (comando `/worksales-migracao:formularios`). Se esta não é a conversa deste tema e já existe `onde_parou.formularios`, responda só a dúvida e indique a conversa certa: "abra a conversa dos formulários (ou uma conversa nova nesta pasta) e mande `/worksales-migracao:formularios`".

**Abra assim:** "Vamos listar seus formulários e ver quais ainda trazem contato de verdade. Os que ficam, eu recrio na WorkSales e você revisa antes de ir para o ar. O jeito mais rápido é exportar o arquivo do formulário; se não tiver, você abre a tela e me descreve."

**Pergunte, uma por vez:**
1. Quais ferramentas de formulário vocês usam e onde eles aparecem (site, anúncio, bio do Instagram)?
2. Quais estão ativos hoje e quais são de campanhas que já acabaram?
3. Para cada formulário que fica, um por vez: "No seu sistema, abra a tela do formulário X. Tem opção de exportar ou baixar em arquivo (JSON ou outro formato, como .yaml ou .csv)?" Só use essa opção se o seu sistema tiver; não afirme que ele tem.
   - **Tem:** peça para exportar e arrastar o arquivo para a conversa. Guarde em `1_sistema_antigo/formularios/`. Leia só a estrutura (perguntas, tipos, opções, obrigatórias, lógica de pulo, pontuação, telas de fim, destinos e integrações). Se o arquivo trouxer respostas ou listas de pessoas, ignore esses registros: não copie, não resuma e não grave em nenhum outro lugar.
   - **Não tem:** peça para abrir a tela do formulário e descrever, uma pergunta de cada vez: qual a pergunta, o tipo de resposta (texto, lista, número, data), as opções, se é obrigatória, se pula para outra pergunta conforme a resposta e para onde vão os dados depois do envio. Se a tela mostra o texto, o cliente pode copiar e colar. Nunca peça print.
4. Algum formulário tem pontuação, perguntas que pulam conforme a resposta ou envia dados para outro sistema?

**Quem decide:** O cliente decide quais formulários seguem e aprova cada rascunho. Mostre ao cliente o destino de cada pergunta (Contato ou Card) e o que ele vai ajustar na tela.

**Traduza os termos quando aparecerem:**
- **Rascunho**: o formulário fica pronto na WorkSales, mas fora do ar até você aprovar.
- **Contato × Oportunidade (card)**: o que é da pessoa (cargo, nicho) fica no Contato; o que é desta compra (dor, orçamento) fica na Oportunidade.

**Feche assim:** Mostre a lista final (segue, recria, descarta) e o que falta conferir na tela para cada formulário.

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

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave no `estado_do_projeto.yaml` só a entrada `onde_parou.formularios` (relendo o arquivo na hora e trocando só essa entrada; nunca salve a partir de uma cópia lida antes) com skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Base no playbook
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap17-formularios.md`, `references/cap08-campo-contato-card.md`. Se um resumo desta skill divergir do playbook, vale o playbook, exceto nas regras do plugin: ordem dos dados (estrutura antes, contatos e oportunidades só na etapa 5), importação feita pelo cliente na tela, nunca pedir print e nunca chave no chat. Nessas, vale o plugin.

## Objetivo e quando usar
Inventariar, extrair (primeiro pelo arquivo exportado; se não houver, pela descrição guiada do cliente), triar e recriar formulários externos na WorkSales, mapeando corretamente cada pergunta para Contato ou Oportunidade. Use na Frente C: catálogo cedo, recriação só depois da estrutura criada na Etapa 4 (gate `estrutura_criada`).

## Pré-requisitos e entradas
- Lista de ferramentas de formulário em uso e, para cada formulário, o arquivo exportado (se o sistema tiver essa opção), a URL pública ou a descrição do cliente. Chave de API nunca no chat.
- Planta da casa nova (`3_documentos/planta_casa_nova/`: produto, pipeline, etapa de entrada e dicionário de campos Contato x Card).

## Passo a passo executável
1. **Ler destino na WorkSales (somente leitura):** `crm_form_read` para ver os formulários que já existem (para editar em vez de duplicar). Para o resto (domínios, formulários de anúncio da Meta, rastreamento), consultar pelo painel (`worksales_painel_buscar` → `worksales_painel_consultar`), sem supor o nome do subcomando.
2. **Inventariar** (ver `references/extracao-formularios-por-origem.md`): para cada formulário, nesta ordem: arquivo exportado (guardado em `1_sistema_antigo/formularios/`); URL pública para formulário linear; descrição guiada do cliente com a tela aberta. Preencher a aba `formularios` da `controle_migracao.xlsx` (`form_id`, `nome`, `ferramenta`, `nivel`, `url`, `perguntas`, `destino_worksales`, `situacao`, `observacao`) e fechar gate `formularios_catalogados`.
3. **Triar com o cliente (gate `formularios_triados`):** separar formulários ativos de testes e campanhas encerradas; registrar volume, destino e integrações de saída.
4. **Completar o que faltar:** lógica escondida, pontuação, campos ocultos e webhooks que o arquivo ou a URL não mostram: o cliente abre a tela e descreve, uma pergunta por vez. Salvar checkpoint em `4_registros/checkpoints/formularios/<form_id>.json` (só estrutura).
5. **Padronizar e aplicar o Teste da segunda aplicação:** gerar `3_documentos/formularios/intermediario/<form_id>.json` e `3_documentos/formularios/perguntas/<form_id>.csv`, marcando para cada pergunta se grava em campo de **Contato** (perfil, ICP, faturamento atual) ou **Oportunidade** (dor, urgência, orçamento daquela compra).
6. **Conferir o gate antes de criar:** a recriação precisa do pipeline, das etapas e dos campos já criados na WorkSales. Confira `estrutura_criada` no `estado_do_projeto.yaml`; se estiver aberto, grave em `onde_parou.formularios` o `pendente_do_cliente`: "aguardando etapa 4 da conversa principal" e pare aqui (o catálogo e o mapeamento ficam prontos).
7. **Recriar na WorkSales (só com o mapeamento aprovado):** primeiro reler com `crm_form_read` o que já existe, para não duplicar. Depois `crm_form_create` (suporta `layout`, `jumps`, `option_scores`, `score_bands`, telas de fim, tags), `crm_form_fields_save` para as perguntas e `crm_form_update` para ajustes. Cada criação mostra a prévia e só vale com o "sim" do cliente. Isso é estrutura, não importação de dados de pessoas. Reler com `crm_form_read` para provar que ficou como pedido.
8. **Gerar checklist pós-migração (`3_documentos/formularios/pos_migracao_formularios.md`):** conferir na tela os gaps reais do MCP v1.5.0 (`redirect_url`, `embed_code`, `public_url` e vínculo exato de cada pergunta ao `custom_field_id` de Contato ou Oportunidade). Webhooks de saída viram rascunho de automação na Frente D (`crm.form.submitted` -> `webhook.send`).

## Regras invioláveis
- Leitura é livre; **nunca criar, alterar ou publicar formulário (`publish_form` ou `publish: true`) sem aprovação explícita** + releitura pelo MCP.
- Nunca enviar formulário real do cliente para descobrir lógica sem combinar (gera lead falso no CRM dele).
- Nunca usar o painel para escrever em temas ou pastas de formulário.
- Nunca raspar cookies/tokens; login em ferramenta externa é sempre feito pelo cliente, na tela dele.
- Do arquivo exportado use só a estrutura; respostas e listas de pessoas são ignoradas.
- Nunca peça print: arquivo exportado, URL pública ou descrição do cliente.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- Aba `formularios` da `controle_migracao.xlsx`, arquivos exportados em `1_sistema_antigo/formularios/`, perguntas por formulário e checkpoints salvos.
- Destino Contato x Card validado pelo Teste da segunda aplicação em 100% das perguntas.
- Rascunhos aprovados e relidos via `crm_form_read` (gate `rascunhos_formularios_aprovados`) e `3_documentos/formularios/pos_migracao_formularios.md` entregue.

## Próxima skill recomendada
Diga ao cliente o que fazer, sem rodar aqui:
- Webhooks e automações disparadas por formulário: "abra uma conversa nova nesta pasta e mande `/worksales-migracao:automacoes`".
- Conferência final antes da virada: "na conversa principal, mande `/worksales-migracao:virada`".
