---
name: worksales-templates-biblioteca
description: 'Oferece modelos prontos de pipeline (vendas, onboarding, CS, cobrança, suporte e outros), plano de tags, campos de Contato e de Card, motivos de perda e prazos, e adapta ao cliente. Use quando o cliente pedir "um modelo pronto", "um exemplo de pipeline", "como outras empresas organizam", "quais tags eu crio", ou quando o desenho da operação precisar de um ponto de partida.'
---

# WorkSales Migração: Biblioteca de Templates (v1.0)

## Como conduzir a conversa
**Onde estamos:** Etapa 2 · Mapear a operação (apoio).

**Abra assim:** "Tenho modelos prontos que funcionam para operações parecidas com a sua. Vou te mostrar o mais próximo e a gente ajusta ao seu jeito, em vez de começar do zero."

**Pergunte, uma por vez:**
1. Qual destes parece mais com você: venda direta no checkout, venda no WhatsApp, aplicação com call, mentoria com seleção, recorrência/assinatura?
2. Além de vender, quais rotinas você quer acompanhar (onboarding, suporte, cobrança, renovação)?
3. Qual nome as pessoas do time usam para cada etapa hoje? (Mantemos o vocabulário de vocês quando não for um problema.)

**Quem decide:** O cliente escolhe o modelo e aprova os ajustes. Antes de aprovar, o assistente confere se os ajustes não quebram as regras do guia (etapa por marco, estado em campo, lançamento como campanha) e explica ao cliente.

**Traduza os termos quando aparecerem:**
- **Modelo**: um desenho de pipeline pronto para adaptar, não algo que já vai para a conta.
- **Motivo de perda**: lista fechada do porquê não fechou, para aprender com as perdas.
- **Prazo da etapa (SLA)**: quanto tempo um Card pode ficar parado ali antes de virar alerta.

**Feche assim:** Apresente o modelo adaptado lado a lado com o original, destaque o que mudou e devolva para a etapa de desenho fechar a aprovação.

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
As regras completas, exemplos e exceções estão na skill `worksales-playbook-crm`. Antes de decidir ou explicar algo desta etapa, abra nela: `references/cap10-modelos-por-funil.md`, `references/cap10b-mapa-6-faixas.md`, `references/cap10c-catalogo-alem-de-vendas.md`, `references/cap19-biblioteca-templates.md`, `references/anexo-a-csvs.md`. Se um resumo desta skill divergir do playbook, vale o playbook.

## Objetivo e quando usar
Fornecer e instanciar modelos padronizados de pipelines (vendas e além de vendas), tags cumulativas, campos Contato x Card, motivos de perda, SLAs, mapas de 6 faixas e matrizes de/para. Use durante o nivelamento (2.1), no de/para (2.3) ou ao especificar templates nativos para o time de produto da WorkSales.

## Pré-requisitos e entradas
- Arquétipo do cliente (High ticket consultivo, B2B outbound/inbound, SaaS/recorrência, Lançamento/infoproduto, Onboarding/CS).
- Processos identificados (comerciais e não comerciais: onboarding, mentoria, suporte, renovação, cobrança, eventos, parcerias, conteúdo, recrutamento).
- Opcional: leitura da conta de destino via `crm_pipeline_setup_read` para comparar com o que já existe.

## Passo a passo executável
1. **Selecionar o arquétipo e os processos:** cruzar o discovery com os 6 modelos comerciais e os 9 templates holísticos em `references/catalogo-templates-v5.md`.
2. **Instanciar cópia para o cliente:** copiar e adaptar os templates selecionados para `3_documentos/planta_casa_nova/`, nunca editando o padrão global.
3. **Aplicar o contrato mínimo em cada template:**
   - Nome no padrão `[Área] Processo` e definição clara do que o **Card** representa.
   - Etapas por marco (nunca por tempo), critério de entrada/saída, SLA da etapa (em horas, até 120h em `crm_pipeline_stages_propose`) e `journey_stage` (sem `pagamento`, intermediárias em `mantem`). Pipelines não comerciais não usam probabilidade de ganho.
   - Campos de Contato e de Card separados pelo Teste da segunda aplicação, com `status_existencia` (`existe`, `existe_diferente`, `proposto`) e tipo aceito por `crm_custom_field_create`.
   - Tags cumulativas permanentes (Cap. 9), nunca tags temporárias ou de estado.
   - Automações sugeridas sempre desligadas até aprovação.
   - Mapa de arquitetura em 6 faixas (jornada do contato, etapa, eventos, tarefas, campos, tags e automações).
4. **Aplicar regra especial de Lançamento e Inadimplência:**
   - Lançamento: Modelo Híbrido (pré-pipeline no Contato + pipeline de recuperação de carrinho opcional sem colunas de Inscrito/Engajado).
   - Inadimplência: ao regularizar, atualizar campo `status_cliente_prd` de `inadimplente` para `ativo`, nunca remover tag cumulativa.
5. **Gerar artefatos finais:** passar o modelo adaptado para as abas `pipelines`, `campos` e `tags` da `controle_migracao.xlsx` (é a versão que o cliente lê e aprova). Detalhes longos ficam em `3_documentos/planta_casa_nova/`.

## Regras invioláveis
- Esta skill trabalha **somente com arquivos** (e leitura opcional via `crm_pipeline_setup_read`). Nunca aplica template direto na WorkSales.
- Qualquer escrita real na WorkSales acontece apenas na fase 2.5 após prévia e aprovação explícita + releitura pelo MCP.
- Nunca incluir tags com expiração, tags de opt-out, tags de perfil/VIP ou tags de origem nos templates.
- Toda mudança na biblioteca padrão global deve ser versionada e aprovada pelo dono da estrutura.

## Critérios de aceite (Definition of Done)
- Cliente recebeu o resumo desta etapa em linguagem simples e sabe qual é o próximo passo.
- Todos os templates necessários nas abas `pipelines`, `campos` e `tags` da `controle_migracao.xlsx`, com ajustes do cliente registrados.
- Zero violação do Cap. 9 (tags cumulativas) e do Cap. 7 (lifecycle em 3 camadas).
- Todos os campos classificados em Contato ou Card com `status_existencia`.
- Mapa de 6 faixas gerado para cada pipeline escolhida.

## Próxima skill recomendada
- Devolver os templates instanciados para `worksales-nivelamento-processo` (2.1) fechar o aceite.
- Para estruturar de/para a partir dos destinos padrão: `worksales-origem-auditoria-depara` (2.3).
