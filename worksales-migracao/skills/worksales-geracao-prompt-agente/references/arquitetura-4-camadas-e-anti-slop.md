# Arquitetura de Indústria em 4 Camadas e Anti-AI Slop (v1.0)

## Princípio (Anthropic, OpenAI e xAI/Grok)
A régua é a boa prática da indústria primeiro; lacunas do motor da WorkSales (carregamento sob demanda de Skills/tools, handoff entre agentes especialistas, orçamento de contexto) são limites atuais do produto: contorne pelo desenho do prompt.

## As 4 camadas + Progressive Disclosure
| Camada | O que mora aqui | Quando entra no contexto |
|---|---|---|
| **System Prompt** | Orquestração curta: papel (2 a 3 linhas), 4 a 6 passos, critérios de decisão, gatilhos da base, tom + 3 a 5 exemplos few-shot | Sempre, em todos os turnos |
| **Skills / Playbooks** | Procedimentos de vários passos e sequência de ferramentas (até 8 Skills revisadas na WorkSales) | Sob demanda, quando a situação aparece |
| **Schema da Tool** | Contrato técnico (parâmetros, limites, quando chamar). Nunca repetir no prompt | Junto das ferramentas disponíveis |
| **Base de Conhecimento (RAG)** | Fatos, detalhes de entrega, políticas e biblioteca de objeções por assunto | Sob demanda, quando a dúvida aparece |

## Especialização de agentes
- Nunca montar super agente com 20 a 30 tools: degrada precisão, sobe custo e latência.
- Dividir por papel (triagem/roteador, SDR, suporte, financeiro) e levar regras fixas para fluxos determinísticos fora do LLM.

## Exemplos de conversa: Prompt x Base (decisão consolidada)
- **System Prompt:** 3 a 5 exemplos curtos de tom de voz, ritmo de WhatsApp e formato anti-AI slop (cumprimento, 1 pergunta por vez, encerramento, handoff), ativos em 100% dos turnos.
- **Base de Conhecimento (via `worksales-preparacao-base-conhecimento`):** biblioteca de objeções e respostas por assunto ("está caro no produto X", "posso parcelar?", "como funciona a garantia?").

## Regras Anti-AI Slop (WhatsApp e Instagram)
- Mensagens curtas de 1 a 3 frases; uma pergunta por vez (nunca interrogatório numerado).
- Zero bullet point, título ou negrito de artigo em papo 1:1.
- Proibido aberturas robóticas ("Excelente pergunta!", "Com certeza!", "Fico à disposição!").
- Pedir concisão explicitamente no prompt e calibrar com exemplos reais.
