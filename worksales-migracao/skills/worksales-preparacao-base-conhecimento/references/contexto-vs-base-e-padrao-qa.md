# Contexto x Base de Conhecimento e Padrão Q&A (v1.0)

## As 6 seções do Contexto (`context_read`) [FATO]
1. `empresa`: perfil, processos, tom, cadastro, marca e dados institucionais (`{{empresa.*}}`).
2. `experts`: quem fala pela marca (`{{expert.*}}`).
3. `publicos`: `who_is`, `desires`, `pains`, `objections`, vinculados a produtos e critérios em campos reais.
4. `links`: links oficiais por produto (Página de vendas, Checkout, Captura, Entrega, Área de membros, Suporte etc.).
5. `variaveis`: `{{workspace.chave}}` para mensagens e automações.
6. `regras`: tipos `prometer`, `fazer`, `sempre`, `pessoa`, `comercial` (desconto até 50, parcelas até 24, garantia até 90 dias), `escopo` e `dados` (até 280 chars).

## Padrão de preparo de fontes (`ai_knowledge_base_save`)
- Aceita até 5 fontes (`text` ou `url`) por chamada; fontes entram em fila de leitura antes de o agente usar.
- **Tamanho por arquivo temático:** 5 a 20 mil caracteres (ex.: `01_faq_e_objecoes_qa.md`, `02_fichas_produtos_e_entrega.md`, `03_politicas_e_suporte.md`).
- **Blocos Q&A:** 100 a 300 palavras, autocontidos, repetindo o nome do produto/plano dentro do bloco (evita perda de contexto no chunking semântico).
- **Exemplos de conversa:** 3 a 5 exemplos de tom/ritmo ficam no System Prompt (skill `worksales-geracao-prompt-agente`); a biblioteca de objeções por assunto fica aqui na Base de Conhecimento.
