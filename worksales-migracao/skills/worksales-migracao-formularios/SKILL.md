---
name: worksales-migracao-formularios
description: 'Encontra os formulários que o cliente usa fora da WorkSales (Typeform, Tally, Google Forms, Jotform, Fillout, Landbot, Elementor, RD), decide quais continuam e recria em rascunho na WorkSales, cada pergunta no lugar certo (Contato ou Card). Use quando o cliente disser "tenho formulário no Typeform", "minha página de captura", "quero trazer meus formulários", ou quando houver formulários na operação.'
---

# WorkSales Migração: Formulários Externos (v1.0)

## Como conduzir a conversa
**Onde estamos:** Frente paralela C · Formulários.

**Abra assim:** "Vamos listar seus formulários e ver quais ainda trazem contato de verdade. Os que ficam, eu recrio em rascunho na WorkSales; você revisa antes de ir para o ar."

**Pergunte, uma por vez:**
1. Quais ferramentas de formulário vocês usam e onde eles aparecem (site, anúncio, bio do Instagram)?
2. Algum formulário tem pontuação, perguntas que pulam conforme a resposta ou envia dados para outro sistema?
3. Quais estão ativos hoje e quais são de campanhas que já acabaram?

**Quem decide:** O cliente decide quais formulários seguem e aprova cada rascunho. Mostre ao cliente o destino de cada pergunta (Contato ou Card) e o que ele vai ajustar na tela.

**Traduza os termos quando aparecerem:**
- **Rascunho**: o formulário fica pronto na WorkSales, mas fora do ar até você aprovar.
- **Contato × Card**: o que é da pessoa (cargo, nicho) fica no Contato; o que é desta compra (dor, orçamento) fica no Card.

**Feche assim:** Mostre a lista final (segue, recria, descarta) e o que falta conferir na tela para cada formulário.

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
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap17-formularios.md`, `references/cap08-campo-contato-card.md`. Se um resumo desta skill divergir do playbook, vale o playbook.

## Objetivo e quando usar
Inventariar, extrair (priorizando API pública; navegador apenas como plano B), triar e traduzir formulários externos para rascunhos na WorkSales, mapeando corretamente cada pergunta para Contato ou Card. Use na frente paralela F8: catálogo cedo, recriação em rascunho após a estrutura criada na Fase 5.

## Pré-requisitos e entradas
- Lista de ferramentas de formulário em uso e credenciais de API fornecidas pelo cliente (ou URLs públicas).
- Planta da casa nova (`3_documentos/planta_casa_nova/`: produto, pipeline, etapa de entrada e dicionário de campos Contato x Card).

## Passo a passo executável
1. **Ler destino na WorkSales (somente leitura):** `crm_form_read` e `worksales_painel_consultar` com `form_mapping_catalog`, `forms_overview`, `public_hosts`, `meta_lead_forms`, `acquisition_tracking`.
2. **Inventariar por nível de origem** (ver `references/extracao-formularios-por-origem.md`): Nível A (100% API: Typeform, Tally, Google Forms, Landbot) e Nível B (API primeiro: Jotform, Fillout) sem navegador; Nível C (Elementor, RD, proprietários) pela lista de URLs. Preencher a aba `formularios` da `controle_migracao.xlsx` (29 colunas) e fechar gate `formularios_catalogados`.
3. **Triar com o cliente (gate `formularios_triados`):** separar formulários ativos de testes e campanhas encerradas; registrar volume, destino e integrações de saída.
4. **Extrair complemento no navegador só quando faltar:** URL pública para formulário linear; login assistido feito pelo cliente na tela apenas para lógica escondida, scoring, hidden fields e webhooks. Salvar checkpoint local em `4_registros/checkpoints/formularios/<form_id>.json`.
5. **Padronizar JSON intermediário e aplicar Teste da segunda aplicação:** gerar `3_documentos/formularios/intermediario/<form_id>.json` e `3_documentos/formularios/perguntas/<form_id>.csv`, marcando para cada pergunta se grava em campo de **Contato** (perfil, ICP, faturamento atual) ou **Card** (dor, urgência, orçamento daquela compra).
6. **Traduzir para rascunho na WorkSales (somente após aprovação explícita):** propor `crm_form_create` (suporta `layout`, `jumps`, `option_scores`, `score_bands`, telas de fim, tags) e `crm_form_fields_save` (com prévia e `approval_id`); usar `worksales_painel_alterar` (`save_form_draft`) para definir destino de pipeline/etapa quando necessário. Reler com `crm_form_read` para provar que ficou como pedido.
7. **Gerar checklist pós-migração (`3_documentos/formularios/pos_migracao_formularios.md`):** conferir na tela os gaps reais do MCP v1.5.0 (`redirect_url`, `embed_code`, `public_url` e vínculo exato de cada pergunta ao `custom_field_id` de Contato ou Card). Webhooks de saída viram rascunho de automação (`crm.form.submitted` -> `webhook.send`).

## Regras invioláveis
- Leitura é livre; **nunca criar, alterar ou publicar formulário (`publish_form` ou `publish: true`) sem aprovação explícita** + releitura pelo MCP.
- Nunca enviar formulário real do cliente para descobrir lógica sem combinar (gera lead falso no CRM dele).
- Nunca chamar `worksales_painel_consultar` com comando de escrita em `form_themes` ou `form_folders`.
- Nunca raspar cookies/tokens; login em ferramenta externa é sempre feito pelo usuário/cliente na tela.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- Aba `formularios` da `controle_migracao.xlsx`, perguntas por formulário e checkpoints salvos.
- Destino Contato x Card validado pelo Teste da segunda aplicação em 100% das perguntas.
- Rascunhos aprovados e relidos via `crm_form_read` (gate `rascunhos_formularios_aprovados`) e `3_documentos/formularios/pos_migracao_formularios.md` entregue.

## Próxima skill recomendada
- Webhooks e fluxos disparados por formulário: `worksales-migracao-fluxos-ia` (2.9).
- Conferência final antes do Go-Live: `worksales-validacao-golive` (2.7).
