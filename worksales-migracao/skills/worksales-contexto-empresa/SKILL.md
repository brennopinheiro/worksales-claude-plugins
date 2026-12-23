---
name: worksales-contexto-empresa
description: 'Preenche o Contexto da WorkSales (dados da empresa, produtos e ofertas com preço, expert, públicos, links e regras) aproveitando o que já existe: o que a WorkSales já tem, a memória e os arquivos do próprio assistente, um prompt pronto para o cliente colar no outro assistente que ele usa, o site e o Instagram, e o CRM de origem. Monta uma ficha única, mostra de onde veio cada item, e só grava com o "sim" do cliente. Use logo depois do teste de conexões, ou quando o cliente disser "cadastrar minha empresa", "preencher o contexto", "cadastrar produtos", "cadastrar público", "dados da empresa", "o agente não sabe nada da minha empresa".'
---

# WorkSales Migração: Contexto da Empresa (v1.0)

## Como conduzir a conversa
**Onde estamos:** Etapa 2 · Mapear a empresa e a operação. Esta é a primeira parte: contar à WorkSales quem é a empresa.

**Abra assim:** "Agora vou cadastrar na WorkSales quem é a sua empresa: o que vocês vendem, por quanto, para quem e como falam com o cliente. É isso que a equipe, as automações e os agentes de IA usam em toda conversa. Quase tudo eu consigo juntar sozinho; você só confere e completa."

**Junte antes de perguntar.** O cliente leigo não deve preencher formulário. Siga as fontes nesta ordem e só pergunte o que faltar no fim:
1. **O que a WorkSales já tem** (só leitura): as 6 seções do Contexto e o catálogo de produtos. Nada é apagado nem duplicado.
2. **O que você já sabe do cliente:** memória da conta, projetos, instruções e arquivos desta conversa ou da pasta. Use só o que estiver de fato lá; marque como "suposição" o que for dedução.
3. **O outro assistente que ele usa:** pergunte "Você usa outro assistente de IA (ChatGPT, Claude, Gemini) há bastante tempo, com conversas sobre a sua empresa?". Se sim, entregue o prompt de `references/prompt-exportar-contexto.md` num bloco fácil de copiar, explique em 3 passos (copiar, colar lá, colar a resposta aqui) e espere a resposta.
4. **Site e redes:** peça o site e o Instagram e leia as páginas públicas (início, sobre, página de vendas, preços, perguntas frequentes). Se não conseguir abrir (por exemplo, assistente sem acesso à internet), peça para o cliente colar aqui o texto das páginas "sobre" e "preços" e a bio do Instagram.
5. **Sistema antigo:** se o conector de origem estiver ligado, use `origem_produtos`, `origem_ofertas`, `origem_entradas` e `origem_motivos_perda` (motivos de perda viram objeções do público). Sem conector, não procure produtos em negócios nem peça export: peça só a lista de produtos e preços (o cadastro de produtos do sistema, se houver, ou a descrição do cliente).

**Monte a ficha** no formato de `references/ficha-contexto.md`, em português simples, com a fonte de cada item entre colchetes ([WorkSales], [memória], [outro assistente], [site], [sistema antigo], [você disse]). Destaque os **conflitos** (ex.: dois preços para o mesmo produto) e as **lacunas**.

**Pergunte, uma por vez, só o que faltar ou estiver em conflito.** Prioridade: produtos e preços > público principal > dados da empresa > expert > regras > links. Nunca invente preço, parcelamento, garantia, CNPJ ou link: pergunte.

**Aprovação em blocos pequenos.** Mostre a ficha por partes (empresa; produtos; expert; públicos; links; regras) e peça o "sim" de cada parte. Ao gravar, a WorkSales mostra uma prévia; o "sim" do cliente nela basta.

**Feche assim:** diga o que foi cadastrado e onde fica na WorkSales (Contexto e Catálogo), o que ficou pendente e quem vai responder. Próximo passo: no caminho "reorganizar (de/para)", desenhar o processo comercial nesta mesma conversa com `/worksales-migracao:processo`; no caminho "manter como está", "Esta parte acabou. Abra uma conversa nova nesta mesma pasta e mande `/worksales-migracao:importacao-rapida`."

### Regras de conversa (valem em toda a jornada)
- **Chave, token ou senha nunca passam pelo chat.** Se o cliente colar uma, não use nem teste: avise que ela ficou exposta, peça para revogar e gerar outra, e peça para gerar outra chave e colocá-la no campo do plugin. Se não der, siga com a estrutura (pipelines, etapas, campos, etiquetas) passada pelo cliente; contatos, oportunidades e conversas só na etapa 5. A chave do sistema antigo entra só no campo do plugin (`/plugin configure worksales-migracao@worksales`), nunca no chat nem em arquivo do projeto.
- **Para o sistema antigo, só as ferramentas de leitura do plugin** (as que começam com `origem_`). Nunca use outro conector do sistema antigo que esteja instalado. Erro de permissão numa leitura não se repete: diga ao cliente o que não deu para ler e siga sem. Se precisar de algo que uma ferramenta já devolveu (por exemplo, depois que a conversa foi resumida), leia de novo com a ferramenta ou use a aba `inventario_origem`; nunca leia os arquivos internos da conversa.
- **Decisão do projeto fica na pasta do projeto** (planilha, `estado_do_projeto.yaml` ou `3_documentos/`), nunca na memória do assistente: outra conversa ou outra pessoa do time precisa achar ali. Ex.: o padrão de escrita das etiquetas fica na aba `tags` e no `LEIA-ME.md`.
- Fale com o cliente em português simples, como um consultor paciente. Explique o porquê de cada passo em uma frase.
- Faça uma pergunta por vez e dê um exemplo de resposta. Se a pessoa não souber, ofereça a opção mais comum e siga.
- Nunca mostre nome de ferramenta, código interno ou nome de gate. Os comandos que o cliente digita (`/worksales-migracao:...`) podem e devem ser mostrados.
- Antes de qualquer mudança na WorkSales, mostre a prévia em palavras simples e espere um "sim" claro para aquela prévia.
- Registre cada aprovação do cliente no estado do projeto com nome e data. Aprovação é a pessoa dizer, por escrito no chat, que concorda.

**Onde salvar:** tudo fica na pasta `migracao_worksales` do cliente (mapa em `worksales-migracao-setup/references/pasta-do-projeto.md`). **Trava:** antes de qualquer leitura ou pergunta, confira se a pasta existe e se o `estado_do_projeto.yaml` tem o gate `conexoes_testadas`. Se faltar qualquer um, pare e chame `worksales-migracao-setup`, mesmo que o pedido seja direto. Nunca grave em pasta temporária, de notas ou de outro projeto. **Onde parou:** depois de cada passo concluído ou resposta do cliente que muda o rumo, regrave no `estado_do_projeto.yaml` só a entrada `onde_parou.empresa_operacao` (relendo o arquivo na hora e trocando só essa entrada; nunca salve a partir de uma cópia lida antes) com skill, passo, feito, próximo, pendente do cliente, data e hora). É ele que deixa o cliente parar a qualquer momento e voltar com `/worksales-migracao:onde-paramos` exatamente do mesmo ponto. Nunca peça print de tela ao cliente: use a leitura do conector, a exportação do sistema ou peça para ele descrever em poucas palavras. O que a leitura não traz (chatbots, sequências, automações, regras de distribuição) não se pede no raio-x: fica para a etapa de automações (`worksales-migracao-fluxos-ia`). Tabelas de decisão vão na aba desta etapa da `controle_migracao.xlsx`, nunca numa planilha solta, e sem nome, telefone ou e-mail de leads. No fim da etapa, atualize o `LEIA-ME.md` (onde estamos e próximo passo) e lembre o cliente de atualizar a planilha no Google Drive compartilhado com o time WorkSales.

## Base no playbook
Antes de decidir o que é Contexto e o que é Base de Conhecimento, abra em `worksales-playbook-crm`: `references/cap18-automacoes-chatbots-ia.md` e, para produtos e ofertas, `references/cap15-migracao.md`. A divisão detalhada está em `worksales-preparacao-base-conhecimento/references/contexto-vs-base-e-padrao-qa.md`: preço, parcelamento, links e limites comerciais moram no Contexto e no Catálogo, nunca na Base. Se um resumo desta skill divergir do playbook, vale o playbook, exceto nas regras do plugin: ordem dos dados (estrutura antes, contatos e oportunidades só na etapa 5), importação feita pelo cliente na tela, nunca pedir print e nunca chave no chat. Nessas, vale o plugin.

## Objetivo e quando usar
Deixar o Contexto e o Catálogo da WorkSales preenchidos e aprovados no começo do projeto, com o mínimo de esforço do cliente, para que pipelines, automações, formulários e agentes de IA usem os mesmos nomes de produto e o mesmo público. Use depois de `worksales-migracao-setup` e antes do desenho do processo; volte a ela sempre que um produto, preço ou público mudar.

## Passo a passo executável
1. **Ler (somente leitura):** `context_read` em `empresa`, `experts`, `publicos`, `links`, `variaveis` e `regras`; catálogo de produtos (`crm_account_catalog_read`); `onboarding_status_read` para fontes já enviadas.
2. **Coletar** das fontes 2 a 5 acima. Guarde as respostas cruas em `3_documentos/contexto_empresa/fontes/` (a resposta do outro assistente em `outro-assistente.md`, sem editar).
3. **Montar** `3_documentos/contexto_empresa/ficha_contexto.md` com fonte, conflitos e lacunas. Se o site for público, ofereça registrar a URL como fonte do onboarding (`onboarding_source_url_add`, com prévia).
4. **Perguntar** só lacunas e conflitos; atualizar a ficha a cada resposta.
5. **Gravar, nesta ordem, parte por parte e só depois do "sim":**
   1. Empresa: `context_company_save` (institucional, perfil, tom, cadastro, modelos).
   2. Produtos e ofertas: `crm_product_save` (até 5 ofertas por produto; preço em reais; um produto por chamada). Produtos vêm antes porque expert, públicos e links citam o produto pelo nome.
   3. Expert, se a empresa usa: `context_expert_save`.
   4. Públicos: `context_audience_save` (quem é, desejos, dores, objeções, produtos). Só marque como principal um público confirmado pelo cliente.
   5. Links por produto: `context_link_save` (página de vendas, checkout, WhatsApp).
   6. Regras: `context_rule_save` (texto até 280 caracteres; limites comerciais: desconto até 50%, parcelas até 24, garantia até 90 dias).
   7. Variáveis, só se o cliente usar em mensagens: `context_variable_save`.
6. **Conferir:** reler com `context_read` e o catálogo; marcar o que entrou na ficha. Registrar em `estado_do_projeto.yaml`: `contexto_aprovado` com nome e data, e as pendências.

## Regras invioláveis
- Nunca gravar sem o "sim" do cliente na parte correspondente. Nunca inventar preço, condição, garantia, CNPJ ou link.
- Antes de criar, leia: produto, público ou expert com o mesmo nome é editado, não duplicado.
- O que veio da memória ou do outro assistente é evidência, não verdade: o cliente confirma.
- Gateway de pagamento (Hotmart, Kiwify, Eduzz, Asaas): se o cliente tiver a lista de produtos e preços de lá, peça o export da lista de produtos; nunca a senha ou a chave no chat.
- Conteúdo longo (FAQ, objeções detalhadas, políticas, cronograma de entrega) não entra aqui: vai para a Base de Conhecimento (`worksales-preparacao-base-conhecimento`).

## Critérios de aceite (Definition of Done)
- Empresa com nome, site, WhatsApp, "sobre", diferenciais, modelo de negócio e tom preenchidos.
- Todo produto vendido hoje no Catálogo, com ao menos uma oferta com preço e forma de cobrança confirmados.
- Um público principal confirmado, com dores, desejos e objeções.
- Ficha com fonte de cada item, 0 conflitos sem decisão e pendências com dono.

## Próxima skill recomendada
- `worksales-nivelamento-processo` (desenho do processo comercial, nesta mesma conversa), ou `worksales-importacao-direta` no caminho "manter como está" (conversa nova, `/worksales-migracao:importacao-rapida`).
