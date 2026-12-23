---
name: worksales-migracao-templates-whatsapp
description: 'Audita os modelos de mensagem do WhatsApp oficial (templates) da conta do cliente, descarta os que não servem, leva ou recria os que ficam e acompanha a aprovação na Meta, para que tudo esteja aprovado antes da virada. Use quando o cliente perguntar "meus templates do WhatsApp", "modelos de mensagem aprovados", "vou perder meus templates", ou quando houver WhatsApp API oficial na operação.'
---

# WorkSales Migração: Templates de WhatsApp (API Oficial) (v1.1)

## Como conduzir a conversa
**Onde estamos:** Frente paralela B · Modelos de mensagem do WhatsApp.

**Conversa certa:** esta frente roda na sua própria conversa (comando `/worksales-migracao:modelos-whatsapp`). Se esta não é a conversa deste tema e já existe `onde_parou.modelos_whatsapp`, responda só a dúvida e indique a conversa certa: "abra a conversa dos modelos de WhatsApp (ou uma conversa nova nesta pasta) e mande `/worksales-migracao:modelos-whatsapp`".

**Antes de perguntar:** leia a aba `canais` da `controle_migracao.xlsx`. A frente A (canais) grava ali, por número, `tipo_numero`, `business_destino`, `conta_whatsapp_destino` e `data_conexao_worksales`. Use esses dados e não pergunte de novo quem é o dono do Meta Business nem para qual conta o número vai. Se a aba estiver vazia, siga com as perguntas abaixo e avise que a frente A precisa ser feita (comando `/worksales-migracao:canais`).

**Abra assim:** "No WhatsApp oficial, as mensagens que iniciam conversa precisam de um modelo aprovado pela Meta, e a aprovação pode levar dias. Por isso a gente cuida deles cedo, bem antes da virada."

**Pergunte, uma por vez:**
1. **Número por número:** cada número de WhatsApp de vocês é oficial (conectado pela Meta, com modelos aprovados) ou não oficial (WhatsApp comum ou Business no celular, conectado por QR code)? Ex.: "o de vendas é oficial, o do suporte é pelo celular". Se a aba `canais` já tem `tipo_numero`, só confirme.
   - **Número não oficial não tem modelos:** nada a migrar nesta frente para ele; a conexão dele é feita na frente A (`/worksales-migracao:canais`). Se o cliente vai passar esse número (ou essas mensagens) para um número oficial, liste com ele as mensagens que mudam: toda mensagem que **inicia** conversa ou sai fora das 24 horas depois da última resposta da pessoa (boas-vindas, lembrete, cobrança, recuperação, disparo) passa a exigir um modelo aprovado. Cada uma vira uma linha na aba `modelos_whatsapp` com `decisao` = recria.
2. Quais mensagens automáticas vocês mandam hoje (boas-vindas, lembrete, cobrança, recuperação)?
3. Quem administra o Meta Business de vocês? Normalmente é o gestor de tráfego ou de automações. Essa pessoa cria, uma vez só, a chave da Meta que me deixa ler todos os modelos. A chave também permite copiar modelos, mas **só entre contas do mesmo Meta Business**; se a empresa dona do número muda (outro Meta Business), os modelos são recriados e passam por nova aprovação da Meta. Antes de criar a chave a pessoa precisa criar um app da empresa na Meta: o passo a passo completo está em `references/chave-da-meta.md`.
   - **Se o gestor não está disponível** (saiu da empresa, não responde, é de agência), ofereça nesta ordem: (a) outro administrador do mesmo Meta Business; (b) o dono do Meta Business (quem criou a conta da empresa na Meta); (c) o suporte do sistema antigo, que pode mandar a lista de modelos. Registre em `onde_parou.modelos_whatsapp` o `pendente_do_cliente` com quem vai fazer e a data combinada (ex.: "pedir a chave ao sócio, até 05/01") e **não trave**: siga com o caminho sem chave (`references/ler-modelos-antigos.md`) enquanto isso.

**Quem decide e quem faz:** O cliente faz tudo: cria a chave da Meta, decide quais modelos ficam, aprova a cópia e envia os rascunhos para a Meta pela WorkSales (o lugar exato na tela: a confirmar com o time WorkSales). O assistente lê, monta a planilha, mostra cada prévia e confere. Antes de cada envio, mostre ao cliente a categoria e as variáveis do modelo para ele conferir.

**Traduza os termos quando aparecerem:**
- **Template (modelo)**: mensagem pré-aprovada pela Meta para iniciar conversa.
- **Aprovado**: a Meta liberou; só esses podem ser usados em automações e disparos.
- **Conta de mensagens**: a conta de WhatsApp da empresa dentro da Meta, onde os modelos ficam guardados (não no número). Nunca diga a sigla técnica ao cliente.
- **Categoria**: o tipo do modelo para a Meta: marketing (promoção, oferta), utilidade (lembrete, confirmação, cobrança) ou autenticação (código de acesso). Categoria errada é o motivo mais comum de rejeição.
- **Qualidade**: a nota que a Meta dá ao modelo pelo retorno das pessoas: verde (boa), amarela (atenção), vermelha (ruim) ou "em avaliação" (modelo novo ou recém-copiado, ainda sem nota). Nunca mostre o código técnico em inglês.

**Feche assim:** Mostre o placar: quantos modelos ficam, quantos foram enviados e quantos já estão aprovados. Avise o que falta antes da virada.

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

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave no `estado_do_projeto.yaml` só a entrada `onde_parou.modelos_whatsapp` (relendo o arquivo na hora e trocando só essa entrada; nunca salve a partir de uma cópia lida antes) com skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Base no playbook
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap16-canais-consentimento.md`, `references/cap18-automacoes-chatbots-ia.md`. Se um resumo desta skill divergir do playbook, vale o playbook, exceto nas regras do plugin: ordem dos dados (estrutura antes, contatos e oportunidades só na etapa 5), importação feita pelo cliente na tela, nunca pedir print e nunca chave no chat. Nessas, vale o plugin.

## Objetivo e quando usar
Auditar o catálogo de templates de WhatsApp da API oficial do cliente, eliminar legado inútil, executar o caminho correto entre os cenários A, B ou C da Meta e garantir que 100% dos templates usados por automações e disparos estejam `approved` **antes do Dia D**. Use na Frente B, sempre na janela de preparação.

## Pré-requisitos e entradas
- Identificação da conta de mensagens de origem, da conta que a WorkSales vai usar e do Meta Business de cada uma: vêm da aba `canais` (`business_destino`, `conta_whatsapp_destino`), preenchida pela frente A.
- **Conta de destino conectada à WorkSales:** a frente A grava `data_conexao_worksales` na aba `canais`. Sem essa data, dá para guardar o catálogo antigo, decidir e preparar a lista, mas não dá para subir rascunhos nem conferir aprovação no destino. Ela precisa sair com folga antes do Dia D: a Meta pode levar dias para aprovar cada modelo (conte pelo menos uma semana entre a conexão e o Dia D). Se estiver vazia, grave em `onde_parou.modelos_whatsapp` o `pendente_do_cliente`: "aguardando a frente A conectar a conta de destino à WorkSales" e avise o cliente da data-limite.
- Catálogo antigo guardado antes de mexer no número. Caminho recomendado: chave da Meta no campo do plugin (`references/chave-da-meta.md`). Sem ela: sistema antigo, conector oficial da Meta ou a lista passada pelo cliente, nesta ordem. Token nunca no chat. Nunca assuma que os modelos aparecem na WorkSales ao conectar o número: confira. Como fazer cada um em `references/ler-modelos-antigos.md`.
- Lista de automações, cadências e campanhas que dependem de cada template.

## Passo a passo executável
1. **Guardar o catálogo antigo e ler destino (somente leitura):** primeiro salve o catálogo antigo (`references/ler-modelos-antigos.md`); com a chave da Meta, use `meta_contas` e `meta_modelos`. No novo modelo da Meta (23/09/2026), templates ficam na conta de mensagens (separada do número). Consultar `whatsapp_template_catalog_read` (filtros `account_id`, `status`, `query`), `automation_catalog_read` e `campaign_whatsapp_read` na WorkSales.
2. **Montar a planilha e classificar (aba `modelos_whatsapp` da `controle_migracao.xlsx`, colunas em `references/planilha-modelos.md`):** preencher `nome`, `idioma`, `categoria`, `status`, `qualidade`, `motivo_rejeicao`, `texto`, `variaveis`, `botoes`, `categoria_anterior` e `categoria_correta` (quando a Meta trocou ou sugeriu outra categoria). Cruzar com uso real (`usado_em`) e o cliente decide `decisao`: `migra`, `recria` ou `descarta` (duplicados, campanhas antigas, rejeitados sem uso). Gravar o `cenario` (A, B ou C) e fechar gate `templates_whatsapp_auditados`.
3. **Executar o cenário escolhido** (ver `references/cenarios-templates-whatsapp.md`):
   - **Cenário A (mesma conta de mensagens):** conferir na WorkSales via `whatsapp_template_catalog_read`; recriar como rascunho apenas o que faltar ou estiver rejeitado.
   - **Cenário B (entre contas de WhatsApp do mesmo Meta Business):** com a chave da Meta, o cliente copia os elegíveis (aprovados com qualidade verde ou ainda em avaliação) com `meta_modelos_copiar`: primeiro a prévia, depois `confirmar: true` só após o sim. Gravar IDs novos e falhas na planilha; cada falha é corrigida e copiada de novo (`modelo_ids`) ou recriada como rascunho. Explique que a Meta recria (não move), que as cópias têm IDs novos e ficam "em avaliação" de qualidade nas primeiras 24h. Sem a chave, siga como C.
   - **Cenário C (troca de Meta Business ou limpeza de legado):** a cópia da Meta não funciona entre empresas diferentes. A chave, se houver, é criada só no Meta Business de **origem** e só para **ler**; o destino é conferido pela lista de modelos da WorkSales depois da conexão. Filtrar só o que performa e preparar rascunhos. Para cada rejeitado que fica, corrija com o cliente antes de subir:
     - **Variável solta:** o texto não pode começar nem terminar com uma variável (`{{1}}`); ponha uma palavra antes ou depois.
     - **Exemplo para cada variável:** toda variável precisa de um exemplo realista (ex.: `{{1}}` = "Maria"); variáveis em sequência (`{{1}}`, `{{2}}`), sem pular número nem repetir.
     - **Categoria certa:** promoção ou oferta é marketing; lembrete, confirmação e cobrança de algo já combinado é utilidade; código de acesso é autenticação. Grave `categoria_anterior` e `categoria_correta`.
     - **Botões:** no máximo o que a Meta permite por tipo, com texto curto e link que funciona; botão de "parar de receber" em modelos de marketing.
4. **Subir rascunhos na WorkSales (somente após aprovação explícita):** chamar `whatsapp_template_draft_create` (`account_id`, `name`, `language`, `category`, `components`) com prévia e confirmação humana, e reler via `whatsapp_template_catalog_read`.
5. **Revisão do cliente na Meta e validação pré-Dia D:** orientar o cliente a revisar e enviar cada rascunho para a Meta pela WorkSales; onde fica essa opção na tela é **a confirmar com o time WorkSales** (não descreva menu nem botão). O MCP não submete nem aprova na Meta. Acompanhar a coluna `destino_status` da planilha via `whatsapp_template_catalog_read` até 100% dos necessários estarem `approved` (gate `templates_whatsapp_aprovados`).

## Regras invioláveis
- Leitura é livre; **nunca chamar `whatsapp_template_draft_create` nem `meta_modelos_copiar` com `confirmar: true` sem a prévia e o sim do cliente** + releitura.
- O MCP **não envia nem aprova templates na Meta**; nunca afirmar que submeteu um template à Meta.
- Não contar com duplicação automática de templates na migração de número entre parceiros.
- Bloquear `automation_publish` e `campaign_whatsapp_draft_save` **só da automação ou campanha que usa um modelo ainda não aprovado** (coluna `usado_em`). As demais seguem normalmente.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- Aba `modelos_whatsapp` da `controle_migracao.xlsx` completa (origem, decisão e destino) e cenário justificado.
- Todos os `failed_templates` (se cenário B) e rejeitados tratados.
- 100% dos templates usados por automações e disparos confirmados como `approved` em `whatsapp_template_catalog_read` antes do Dia D.

## Próxima skill recomendada
- Diga ao cliente, com as palavras dele: "Os modelos estão prontos. Para liberar as automações que dependem deles, abra uma conversa nova nesta pasta e mande `/worksales-migracao:automacoes`. Para religar os canais, abra outra conversa nova e mande `/worksales-migracao:canais`." Não rode essas etapas aqui.
