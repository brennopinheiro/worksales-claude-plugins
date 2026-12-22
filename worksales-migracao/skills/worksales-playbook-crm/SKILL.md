---
name: worksales-playbook-crm
description: 'Fonte de conhecimento do Playbook de CRM WorkSales v6 (Brenno Pinheiro), completo e dividido por capítulo: os 7 objetos do CRM, onde cada informação mora, regras de colunas, no-show, evento, ciclo de vida, campo de Contato × Card, plano de tags, modelos e catálogo de pipelines, quantas pipelines, anti-padrões, métricas, checklist de implantação, migração, canais, formulários, automações e agentes de IA, templates, glossário e fontes. Use sempre que uma etapa da migração precisar de uma regra, definição, exemplo ou template do playbook, e quando o cliente perguntar "por que", "o que é", "onde isso fica no CRM", "isso é coluna, tag ou campo?", ou pedir um conceito de CRM explicado.'
---

# Playbook de CRM WorkSales (v6) · consulta

O conteúdo integral do playbook está em `references/`, um arquivo por capítulo. Não resuma de memória: abra o capítulo da dúvida e responda com base nele. Arquivos longos começam com a lista de seções ("Neste arquivo"); use-a ou `grep` para ir direto ao trecho.

## Como responder ao cliente
- Traduza a regra para o caso dele, em português simples, com um exemplo do negócio dele. Cite o capítulo só se ajudar ("isso está no capítulo 9 do playbook").
- Respeite a legenda de status do playbook (`00-introducao-e-legenda.md`): o que é **[FATO]** existe hoje na WorkSales; o que é **[Proposta + contorno hoje]** não existe ainda, então explique o contorno de hoje e não prometa o recurso.
- Em conflito entre uma skill de fase e o playbook, vale o playbook; avise o CS.

## Índice: onde está cada assunto
| Assunto / pergunta do cliente | Arquivo |
| --- | --- |
| Tese central e legenda de status | `00-introducao-e-legenda.md` |
| O que é etapa, tag, campo, tarefa, evento, ciclo de vida, Card | `cap01-sete-objetos.md` |
| "Isso é coluna, tag ou campo?" (árvore de decisão e 30 casos) | `cap02-onde-isso-mora.md` |
| Como nomear e desenhar colunas, probabilidade, critérios | `cap03-regras-colunas.md` |
| Reunião, no-show, reagendamento | `cap04-reuniao-no-show.md` |
| "Entrou", "foi contatado", sessão de WhatsApp | `cap05-entrou-contatado-whatsapp.md` |
| Evento, histórico do que aconteceu, contornos de hoje | `cap06-evento.md` |
| Lead, MQL, SQL, oportunidade, cliente, `journey_stage` | `cap07-ciclo-de-vida.md` |
| Campo no Contato ou no Card (teste da segunda aplicação) | `cap08-campo-contato-card.md` |
| Plano de tags, prefixos, marco × estado, passagem entre fluxos | `cap09-plano-de-tags.md` |
| Modelos por tipo de funil (checkout, WhatsApp, high ticket, mentoria, lançamento) | `cap10-modelos-por-funil.md` |
| Mapa de arquitetura em 6 faixas | `cap10b-mapa-6-faixas.md` |
| Pipelines além de vendas (onboarding, CS, suporte, cobrança, renovação…) | `cap10c-catalogo-alem-de-vendas.md` |
| Quantas pipelines criar (teste das 6 coisas), campanha × pipeline | `cap11-quantas-pipelines.md` |
| Erros comuns e como corrigir | `cap12-anti-padroes.md` |
| Métricas, SLA, ritual de governança | `cap13-metricas-governanca.md` |
| Ordem de implantação | `cap14-checklist-implantacao.md` |
| Migração completa: fases, de/para, limpeza, carga, Go/No-Go, pós-virada 360 | `cap15-migracao.md` |
| WhatsApp, Instagram, e-mail, histórico, consentimento | `cap16-canais-consentimento.md` |
| Formulários externos | `cap17-formularios.md` |
| Automações, chatbots, agentes de IA, Flow Builder | `cap18-automacoes-chatbots-ia.md` |
| Templates prontos: pipelines, tags, campos, motivos de perda | `cap19-biblioteca-templates.md` |
| Conteúdo integral dos CSVs (para gerar arquivos) | `anexo-a-csvs.md` |
| Operar eventos de lançamento/webinar hoje | `apendice-b-eventos-hoje.md` |
| Termos em português claro | `glossario.md` |
| Referências oficiais (HubSpot, Pipedrive, Salesforce, Meta…) | `fontes.md` |
