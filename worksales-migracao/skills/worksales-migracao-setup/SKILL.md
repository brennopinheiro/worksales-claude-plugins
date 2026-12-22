---
name: worksales-migracao-setup
description: 'Prepara e testa tudo que a migração para a WorkSales precisa antes de começar - confere se o assistente está no computador, cria a pasta migracao_worksales em Documentos com a planilha de controle, testa a conexão com a WorkSales e o acesso ao sistema antigo (conector, exportação em planilha ou chave só de leitura) - e responde com sinal verde, amarelo ou vermelho para cada item. Só lê, nunca altera nada. Use quando o cliente disser "testar conexões", "conectar a WorkSales", "conectar meu CRM", "conectar meu sistema", "não está conectando", "acabei de instalar", "puxar meus contatos do HubSpot/RD/Pipedrive", quando colar ou oferecer uma chave, token, API key ou senha no chat, ou no primeiro uso do plugin de migração.'
---

# WorkSales Migração: Setup e Teste de Conexões

## Como conduzir a conversa
**Onde estamos:** Etapa 1 · Preparar e conectar.

**Abra assim:** "Antes de começar, vou criar uma pasta no seu computador para guardar a migração, conferir se consigo falar com a sua WorkSales e ver como vou ler os dados do seu sistema atual. Nos sistemas eu só leio, não mudo nada. Leva uns 5 minutos."

**Pergunte, uma por vez:**
1. Qual sistema você usa hoje para vendas e atendimento? (Ex.: Front, Kommo, Clint, Datacrazy, HubSpot, RD Station, Pipedrive, ActiveCampaign, planilha.)
2. Você tem login de administrador nesse sistema?
3. Além dele, usa formulários, automações ou chatbots em outra ferramenta? (Ex.: Typeform, ManyChat, n8n.)

**Responda sempre com o semáforo, um item por linha:**
- 🟢 **Verde:** conectado e lendo. Pode seguir.
- 🟡 **Amarelo:** conectou, mas falta algo (permissão, pasta, um dado). Diga exatamente o que ajustar, em um passo.
- 🔴 **Vermelho:** não conectou. Diga o caminho mais simples para resolver ou ofereça a exportação em planilha.

**Feche assim:** "Tudo verde, podemos começar. O próximo passo é desenhar como o seu comercial funciona." Depois chame `worksales-migracao-orquestrador`.

**Chave, token ou senha nunca passam pelo chat.** Se o cliente colar uma, não use nem teste: avise que ela ficou exposta, peça para revogar e gerar outra, e ofereça o conector com login (botão Conectar) ou a exportação em planilha. A chave do sistema antigo entra só no campo do plugin (`/plugin configure worksales-migracao@worksales`), nunca no chat nem em arquivo do projeto.

**Regras de conversa:** português simples; uma pergunta por vez; nunca mostrar nome de ferramenta, comando ou código; diga o efeito ("consegui ler seus 3 pipelines").

## Base no playbook
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap15-migracao.md`, `references/cap16-canais-consentimento.md`. Se um resumo desta skill divergir do playbook, vale o playbook.

## Segurança (inviolável)
- **Nunca peça nem aceite chave, token ou senha no chat.** Se o cliente colar uma, avise que ela ficou exposta, peça para revogar no sistema de origem e gerar outra, e não use a que foi colada.
- Prefira sempre o conector com login (botão Conectar). Sem conector, use exportação em planilha. A chave do sistema antigo entra só no campo do plugin (`/plugin configure worksales-migracao@worksales`), nunca no chat nem em arquivo do projeto; o conector de origem só lê.
- No sistema antigo, use só permissão de leitura. Esta skill nunca altera nada em nenhum sistema.

## Passo a passo executável
0. **Conferir que está no computador:** a migração precisa criar e ler arquivos numa pasta da máquina. Se você não consegue gravar arquivos (assistente aberto no navegador), pare aqui: 🔴, explique que a migração roda no assistente instalado no computador (app de desktop ou terminal) e aponte o guia de instalação do plugin. Não siga com a versão do navegador.
1. **Criar a pasta do projeto** (mapa completo em `references/pasta-do-projeto.md`):
   - Diga ao cliente: "Vou criar a pasta `migracao_worksales` dentro de Documentos, em `<caminho completo>`. Tudo da migração fica nela. Pode ser aí ou prefere outro lugar?" Mostre o caminho completo do sistema dele (Mac: `/Users/<usuario>/Documents/migracao_worksales`; Windows: `C:\Users\<usuario>\Documents\migracao_worksales`, ou dentro de `OneDrive\Documentos` se for o caso).
   - Se o assistente só grava na pasta liberada pelo cliente, peça para ele criar `migracao_worksales` em Documentos e liberar essa pasta.
   - Crie as subpastas do mapa e copie de `assets/pasta-projeto/` o `LEIA-ME.md` e a `controle_migracao.xlsx`. Se a pasta já existe, só leia o `estado_do_projeto.yaml` e o `LEIA-ME.md` e continue de onde parou; nunca apague nada.
   - Confirme: "Pasta criada em `<caminho>`. Quando baixar arquivos do sistema antigo, salve em `1_sistema_antigo`." 🟢
2. **Testar a WorkSales (somente leitura):** chamar `worksales_contexto` e `onboarding_status_read`.
   - Responde com a empresa e a função da pessoa: 🟢. Confirme o nome da empresa com o cliente.
   - Ferramentas da WorkSales indisponíveis: 🔴. Oriente a conectar o conector WorkSales (no Cowork: página do plugin ou Personalizar > Conectores > Conectar; no Claude Code: comando `/mcp` e login no navegador). Detalhes no manual de setup.
   - Erro de permissão: 🟡. Explique o que a função não permite e quem na empresa pode dar acesso.
3. **Testar o sistema antigo:** consultar `references/conectores-por-sistema.md` e escolher o caminho:
   - **Front, Kommo, Clint, Datacrazy, RD Station CRM ou Pipedrive:** o conector de origem já vem no plugin. Siga `references/origem-por-chave.md`: o cliente coloca a chave no campo do plugin (nunca no chat) e você testa com `origem_conexao` e `origem_resumo`.
   - **A · Conector com login:** se as ferramentas do conector estiverem disponíveis, fazer uma leitura pequena (ex.: contar contatos ou listar pipelines). Leu: 🟢.
   - **C · Planilha:** pedir os exports listados na referência, que o cliente salva em `1_sistema_antigo/`, e conferir se abrem e têm cabeçalho. Arquivos ok: 🟢.
   - **B · Chave só de leitura:** só no assistente de terminal, com a chave numa variável de ambiente que o próprio cliente cria; confirmar que a variável de ambiente existe sem nunca imprimir o valor.
4. **Ferramentas extras** (formulários, automações, WhatsApp oficial): só registrar quais existem e qual caminho cada uma vai usar. O teste completo acontece na frente paralela de cada uma.
5. **Registrar:** criar ou atualizar `estado_do_projeto.yaml` na pasta do projeto (modelo na skill orquestradora) com `pasta_do_projeto`, `crm_origem`, caminho de acesso por sistema e o gate `conexoes_testadas` (fechado só com WorkSales e pasta em verde e o sistema antigo em verde por conector ou planilha).

## Critérios de aceite (Definition of Done)
- Pasta `migracao_worksales` criada no caminho que o cliente confirmou, com `LEIA-ME.md`, `controle_migracao.xlsx` e as subpastas do mapa.
- Semáforo entregue ao cliente com WorkSales, pasta e sistema antigo.
- Nenhuma chave ou senha passou pelo chat nem foi gravada em arquivo.
- `estado_do_projeto.yaml` com `conexoes_testadas` registrado (quem, data e caminho de acesso por sistema).

## Próxima skill recomendada
- `worksales-migracao-orquestrador` (0), que mostra o mapa da jornada e inicia o desenho da casa nova.
