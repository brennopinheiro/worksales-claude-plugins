---
name: worksales-migracao-templates-whatsapp
description: 'Audita os modelos de mensagem do WhatsApp oficial (templates) da conta do cliente, descarta os que não servem, leva ou recria os que ficam e acompanha a aprovação na Meta, para que tudo esteja aprovado antes da virada. Use quando o cliente perguntar "meus templates do WhatsApp", "modelos de mensagem aprovados", "vou perder meus templates", ou quando houver WhatsApp API oficial na operação.'
---

# WorkSales Migração: Templates de WhatsApp (API Oficial) (v1.1)

## Como conduzir a conversa
**Onde estamos:** Frente paralela B · Modelos de mensagem do WhatsApp.

**Abra assim:** "No WhatsApp oficial, as mensagens que iniciam conversa precisam de um modelo aprovado pela Meta, e a aprovação pode levar dias. Por isso a gente cuida deles cedo, bem antes da virada."

**Pergunte, uma por vez:**
1. Vocês usam a API oficial do WhatsApp? Por qual empresa?
2. Quais mensagens automáticas vocês mandam hoje (boas-vindas, lembrete, cobrança, recuperação)?
3. Quem administra o Meta Business de vocês? Normalmente é o gestor de tráfego ou de automações. Essa pessoa cria, uma vez só, a chave da Meta que me deixa ler todos os modelos e copiá-los para a conta nova.

**Quem decide e quem faz:** O cliente faz tudo: cria a chave da Meta, decide quais modelos ficam, aprova a cópia e envia os rascunhos para a Meta pela tela da WorkSales. O assistente lê, monta a planilha, mostra cada prévia e confere. Antes de cada envio, mostre ao cliente a categoria e as variáveis do modelo para ele conferir.

**Traduza os termos quando aparecerem:**
- **Template (modelo)**: mensagem pré-aprovada pela Meta para iniciar conversa.
- **Aprovado**: a Meta liberou; só esses podem ser usados em automações e disparos.

**Feche assim:** Mostre o placar: quantos modelos ficam, quantos foram enviados e quantos já estão aprovados. Avise o que falta antes da virada.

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
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap16-canais-consentimento.md`, `references/cap18-automacoes-chatbots-ia.md`. Se um resumo desta skill divergir do playbook, vale o playbook.

## Objetivo e quando usar
Auditar o catálogo de templates de WhatsApp da API oficial do cliente, eliminar legado inútil, executar o caminho correto entre os cenários A, B ou C da Meta e garantir que 100% dos templates usados por automações e disparos estejam `approved` **antes do Dia D**. Use na frente paralela F11, sempre na janela de preparação.

## Pré-requisitos e entradas
- Identificação da conta de mensagens (WABA) de origem, da conta que a WorkSales vai usar e do Meta Business de cada uma.
- Catálogo antigo guardado antes de mexer no número. Caminho recomendado: chave da Meta no campo do plugin (`references/chave-da-meta.md`). Sem ela: sistema antigo, conector oficial da Meta ou o texto copiado pelo cliente, nesta ordem. Token nunca no chat. Nunca assuma que os modelos aparecem na WorkSales ao conectar o número: confira. Como fazer cada um em `references/ler-modelos-antigos.md`.
- Lista de automações, cadências e campanhas que dependem de cada template.

## Passo a passo executável
1. **Guardar o catálogo antigo e ler destino (somente leitura):** primeiro salve o catálogo antigo (`references/ler-modelos-antigos.md`); com a chave da Meta, use `meta_contas` e `meta_modelos`. No novo modelo da Meta (23/09/2026), templates ficam na conta de mensagens (separada do número). Consultar `whatsapp_template_catalog_read` (filtros `account_id`, `status`, `query`), `automation_catalog_read` e `campaign_whatsapp_read` na WorkSales.
2. **Montar a planilha e classificar (aba `modelos_whatsapp` da `controle_migracao.xlsx`, colunas em `references/planilha-modelos.md`):** puxar `name`, `language`, `category`, `components`, `status`, `quality_score`, `rejected_reason`, `previous_category` e `correct_category`. Cruzar com uso real e classificar: `migra`, `recria como rascunho` ou `descarta` (duplicados, campanhas antigas, rejeitados sem uso). Identificar o cenário (A, B ou C) e fechar gate `templates_whatsapp_auditados`.
3. **Executar o cenário escolhido** (ver `references/cenarios-templates-whatsapp.md`):
   - **Cenário A (mesma conta de mensagens):** conferir na WorkSales via `whatsapp_template_catalog_read`; recriar como rascunho apenas o que faltar ou estiver rejeitado.
   - **Cenário B (entre contas de WhatsApp do mesmo Meta Business):** com a chave da Meta, o cliente copia os elegíveis (`APPROVED` com qualidade `GREEN` ou `UNKNOWN`) com `meta_modelos_copiar`: primeiro a prévia, depois `confirmar: true` só após o sim. Gravar IDs novos e falhas na planilha; cada falha é corrigida e copiada de novo (`modelo_ids`) ou recriada como rascunho. Explique que a Meta recria (não move), que as cópias têm IDs novos e começam com qualidade `UNKNOWN` por 24h. Sem a chave, siga como C.
   - **Cenário C (troca de Meta Business ou limpeza de legado):** filtrar só o que performa, limpar variáveis/categoria/botões e preparar rascunhos.
4. **Subir rascunhos na WorkSales (somente após aprovação explícita):** chamar `whatsapp_template_draft_create` (`account_id`, `name`, `language`, `category`, `components`) com prévia e confirmação humana, e reler via `whatsapp_template_catalog_read`.
5. **Revisão do cliente na Meta e validação pré-Dia D:** orientar o cliente a revisar e enviar cada rascunho para a Meta **visualmente na tela do canal da WorkSales** (o MCP não submete nem aprova na Meta). Acompanhar a coluna `destino_status` da planilha via `whatsapp_template_catalog_read` até 100% dos necessários estarem `approved` (gate `templates_whatsapp_aprovados`).

## Regras invioláveis
- Leitura é livre; **nunca chamar `whatsapp_template_draft_create` nem `meta_modelos_copiar` com `confirmar: true` sem a prévia e o sim do cliente** + releitura.
- O MCP **não envia nem aprova templates na Meta**; nunca afirmar que submeteu um template à Meta.
- Não contar com duplicação automática de templates na migração de número entre parceiros.
- Bloquear `automation_publish` e `campaign_whatsapp_draft_save` enquanto qualquer template necessário não estiver `approved`.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- Aba `modelos_whatsapp` da `controle_migracao.xlsx` completa (origem, decisão e destino) e cenário justificado.
- Todos os `failed_templates` (se cenário B) e rejeitados tratados.
- 100% dos templates usados por automações e disparos confirmados como `approved` em `whatsapp_template_catalog_read` antes do Dia D.

## Próxima skill recomendada
- Liberar publicação de automações em `worksales-migracao-fluxos-ia` (2.9) e religamento em `worksales-canais-coexistencia` (2.6).
