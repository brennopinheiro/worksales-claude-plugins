---
name: worksales-geracao-prompt-agente
description: 'Cria ou refaz as instruções de um agente de IA da WorkSales (SDR, Closer, Atendimento, Suporte ou CS) com tom humano de WhatsApp, limites claros e passagem para humano, e prepara os testes no Playground. Use quando o cliente disser "quero criar um agente", "meu prompt está enorme", "o agente parece artificial", "quero um SDR de IA", ou depois que a base de conhecimento estiver pronta.'
---

# WorkSales Migração: Geração de Prompt de Agente de IA (v1.0)

## Como conduzir a conversa
**Onde estamos:** Frente paralela E · Agentes de IA (comportamento).

**Conversa certa:** a Frente E roda na sua própria conversa (comandos `/worksales-migracao:base-conhecimento` e `/worksales-migracao:agente-ia`). Se esta não é a conversa deste tema e já existe `onde_parou.agentes_ia`, responda só a dúvida e indique a conversa certa: "abra a conversa dos agentes de IA (ou uma conversa nova nesta pasta) e mande `/worksales-migracao:agente-ia`".

**Abra assim:** "Agora vamos ensinar o agente a conversar como alguém do seu time: curto, humano e sabendo a hora de chamar uma pessoa. Eu escrevo, você lê e a gente testa antes de ele falar com qualquer cliente."

**Pergunte, uma por vez:**
1. Qual o papel desse agente: qualificar, vender, atender, dar suporte ou acompanhar clientes?
2. Quando ele deve passar para uma pessoa do time?
3. Posso usar conversas reais de vocês como exemplo de tom? (Só com a sua autorização.)

**Quem decide:** O cliente aprova as instruções e o resultado dos testes. O cliente faz os testes de objeção, de pergunta fora do assunto e de passagem para humano, com o roteiro que o assistente prepara.

**Traduza os termos quando aparecerem:**
- **Prompt**: as instruções que dizem ao agente quem ele é e como se comporta.
- **Playground**: o ambiente de teste, onde o agente conversa sem falar com clientes reais.
- **Passagem para humano (handoff)**: o momento em que o agente chama alguém do time.

**Feche assim:** Mostre 3 trechos de conversa de teste e o resultado de cada teste (passou ou ajustar). Peça a aprovação antes de qualquer ligação real.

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

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave no `estado_do_projeto.yaml` só a entrada `onde_parou.agentes_ia` (relendo o arquivo na hora e trocando só essa entrada; nunca salve a partir de uma cópia lida antes) com skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Base no playbook
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap18-automacoes-chatbots-ia.md`. Se um resumo desta skill divergir do playbook, vale o playbook, exceto nas regras do plugin: ordem dos dados (estrutura antes, contatos e oportunidades só na etapa 5), importação feita pelo cliente na tela, nunca pedir print e nunca chave no chat. Nessas, vale o plugin.

## Objetivo e quando usar
Criar do zero ou refatorar um prompt gigante legado para agentes de SDR, Closer, Atendimento, Suporte ou CS na WorkSales, garantindo prompt enxuto, conversa humanizada (anti-AI slop) e separação limpa na arquitetura de indústria em 4 camadas (**System Prompt x Skills x Schema da Tool x Base de Conhecimento**). Use na Frente E, depois da preparação da base (`worksales-preparacao-base-conhecimento`) e antes do Playground.

## Pré-requisitos e entradas
- Papel e objetivo do agente (SDR, Closer, Atendimento, Suporte ou CS) e prompt legado, quando houver.
- Temas da base e triagem Contexto x Base (`3_documentos/base_conhecimento/triagem_contexto_x_base.csv`).
- Linhas com `balde` = 2 na aba `fluxos` da `controle_migracao.xlsx`, quando houver.
- Aba `agentes_ia` da `controle_migracao.xlsx` (`agente`, `objetivo`, `canal`, `base_conhecimento`, `prompt_arquivo`, `teste_playground`, `situacao`): uma linha por agente; esta skill preenche `objetivo`, `canal`, `prompt_arquivo`, `teste_playground` e `situacao`.
- Todos os arquivos do agente ficam em `3_documentos/agentes_ia/<agente>/`.
- Consentimento explícito do cliente se for usar amostra de tom do WhatsApp ou conversas reais.

## Passo a passo executável
1. **Ler contexto e estado do agente (somente leitura):** chamar `context_read` (principalmente `regras`), `ai_agent_lifecycle_read` (Skills, bases, times e `publish_blockers`) e `ai_agent_design_context_read` (amostra de tom do WhatsApp só com consentimento explícito). Se houver prompt legado, gerar `3_documentos/agentes_ia/<agente>/diagnostico_prompt_legado.md` separando o que vai para `Contexto > Regras`, Skills, Base e System Prompt.
2. **Validar especialização e 4 camadas (`3_documentos/agentes_ia/<agente>/mapa_camadas_e_tools.md`):** conferir se o agente tem escopo especialista e poucas tools essenciais (ver `references/arquitetura-4-camadas-e-anti-slop.md`). Nunca montar super agente com 20 a 30 tools nem repetir manual de tool no prompt; se acumular papéis ou procedimentos demais (além das 8 Skills revisadas), propor divisão por papel ou fluxo determinístico.
3. **Escrever `3_documentos/agentes_ia/<agente>/system_prompt.md` enxuto** (grave o caminho em `prompt_arquivo` na aba `agentes_ia`):
   - Papel e objetivo em 2 a 3 linhas.
   - Máquina de estados curta em 4 a 6 passos (abertura -> descoberta/qualificação -> resposta/direcionamento -> próximo passo ou handoff).
   - Critérios de decisão e handoff remetendo a `handoff_rules` e `Contexto > Regras` sem duplicar.
   - Restrições críticas (o que nunca inventar ou prometer).
   - Gatilhos de consulta à Base de Conhecimento (quando consultar e o que fazer se não achar: avisar que vai confirmar com o time, nunca improvisar; listar temas da base sem acoplar nome de arquivo).
   - **3 a 5 exemplos curtos (few-shot) de tom de voz, ritmo de WhatsApp e formato anti-AI slop** no próprio System Prompt (`3_documentos/agentes_ia/<agente>/exemplos_few_shot.md`): 1 a 3 frases, uma pergunta por vez, sem bullet/negrito de artigo, sem aberturas robóticas e com pedido explícito de concisão. A biblioteca de objeções por assunto fica na Base de Conhecimento (`worksales-preparacao-base-conhecimento`).
4. **Definir comportamento e limites (`3_documentos/agentes_ia/<agente>/comportamento.yaml`):** `guardrails`, `handoff_rules`, `handoff_message`, `handoff_squad_name`, Skills (até 8, só revisadas) e `tool_grants` (começar restrito). Validar zero contradição com `Contexto > Regras`.
5. **Montar bateria de testes (`3_documentos/agentes_ia/<agente>/bateria_testes_playground.md`):** cobrir fluxo feliz, objeção real, pergunta fora do escopo (anti-alucinação), gatilho de handoff e teste de tom anti-AI slop.
6. **Submeter para aprovação e seguir escada de autonomia:** fechar gate `prompt_agente_aprovado`; somente após aprovação explícita propor `ai_agent_create`, `ai_agent_draft_save`, `ai_agent_behavior_save` e `ai_agent_skills_save` (com prévia e confirmação), reler via `ai_agent_lifecycle_read`, rodar bateria no Playground (`ai_agent_test_prepare`, gate `agente_playground_validado`) e registrar o resultado em `teste_playground` e `situacao` na aba `agentes_ia`. A publicação e a escada `publicar -> shadow -> suggest -> autonomous` ficam com a Frente D (automações).

## Regras invioláveis
- Leitura e arquivos são livres; **nunca chamar `ai_agent_create`, `ai_agent_draft_save`, `ai_agent_behavior_save`, `ai_agent_skills_save`, `ai_agent_publish` ou `ai_agent_channel_connect` sem aprovação explícita** + releitura pelo MCP.
- Amostra de tom e conversas reais só com consentimento explícito e dados pessoais anonimizados.
- Nunca copiar prompt legado monolítico, manuais de tools ou preços/FAQ da base para o `system_prompt`.
- Testes sempre no Playground; nunca pular `shadow` e `suggest` para ir direto a `autonomous`.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- Em `3_documentos/agentes_ia/<agente>/`: `diagnostico_prompt_legado.md` (se houver prompt antigo), `mapa_camadas_e_tools.md`, `system_prompt.md`, `comportamento.yaml`, `exemplos_few_shot.md` e `bateria_testes_playground.md` aprovados.
- Linha do agente na aba `agentes_ia` completa.
- Zero contradição com `Contexto > Regras`, zero manual de tool repetido no prompt e 0 padrões de AI slop nos testes do Playground.
- Gates `prompt_agente_aprovado` e `agente_playground_validado` fechados.

## Próxima skill recomendada
Diga ao cliente o que fazer, sem rodar aqui: "O agente passou nos testes. Para publicar e ligar aos poucos (observando, sugerindo e só depois respondendo sozinho), abra uma conversa nova nesta pasta e mande `/worksales-migracao:automacoes`."
