# WorkSales Migração

Plugin que guia o cliente, em português simples e uma pergunta por vez, na migração do CRM antigo para a WorkSales. O CS ou especialista da WorkSales pode acompanhar na call de onboarding (modo call).

## Instalar

- **Claude Desktop, aba Code (recomendado), ou Claude Code**, numa pasta só para a migração:
  ```
  /plugin marketplace add brennopinheiro/worksales-claude-plugins
  /plugin install worksales-migracao@worksales
  ```
- **Cowork:** Plugins > Adicionar > Adicionar marketplace > `brennopinheiro/worksales-claude-plugins`, e instale o **worksales-migracao**.
- **Pelo arquivo:** envie `worksales-migracao.zip` (em Releases do repositório) em Plugins > Adicionar > Upload plugin.

## Conectores

- **WorkSales:** `/mcp` > worksales > login (sem chave).
- **Sistema antigo (opcional):** Front, Kommo, Clint, Datacrazy, RD Station CRM ou Pipedrive: `/plugin configure worksales-migracao@worksales` e cole a chave no campo do seu sistema. O conector só lê.

## Como usar

1. Escreva "testar conexões".
2. Depois, "quero começar minha migração para a WorkSales". Para retomar: "onde paramos?". Para levar como está: "quero importar do jeito que está".
3. O andamento fica na pasta `migracao_worksales` (em Documentos), com a planilha `controle_migracao.xlsx` e o `estado_do_projeto.yaml`. Use no computador (Claude Code), não no navegador.

## Jornada

1. Preparar e conectar · 2. Mapear a operação · 3. Fazer o de/para · 4. Montar a WorkSales · 5. Importar os dados (você sobe na tela de importação, aos poucos) · 6. Virar a chave · 7. Primeiras semanas

## Segurança

Nada muda na WorkSales sem prévia e o "sim" do cliente. O sistema antigo é só lido. Chave ou senha nunca passa pelo chat.

Passo a passo completo: [MANUAL-DO-CLIENTE.md](MANUAL-DO-CLIENTE.md).
