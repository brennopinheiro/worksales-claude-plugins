## 05 · “Entrou”, “foi contatado”, “abriu sessão no WhatsApp”

**Status: Existe diferente hoje**. Conversas, inbox e SLA de 1ª resposta existem hoje. Sessão de 24h registrada como evento usa contorno por campo de data/hora + automação.

Três estados que quase sempre viram coluna por engano. Só o primeiro merece.

> **Em resumo:** A sessão do WhatsApp aberta é uma janela de 24 horas que fecha sozinha. Sessão aberta ou fechada não é etapa: é um prazo. Registre a abertura como evento, guarde em campo a hora em que a sessão expira e aja antes de ela fechar.

**[Pode ser coluna]**

### Novo / Entrada

Estado inicial legítimo: o card acabou de nascer e espera a primeira ação. Precisa de SLA curto (ex.: primeiro contato em até 15 min no horário comercial) e tarefa automática de abordagem.

**[Não é coluna]**

### Contatado / Tentativa

Tentativa é esforço do vendedor, e se repete. Mora em:

- Atividade registrada a cada tentativa
- Campo `tentativas_contato` (contador)
- Campo `ultima_tentativa_em` (data/hora)
- Tarefa da próxima tentativa, com cadência definida

A coluna só muda quando há **resposta/qualificação**: ex.: *Em conversa / Qualificando*, com critério claro.

**[Não é coluna]**

### Sessão de WhatsApp aberta

Estado técnico, temporário e reversível, abre e fecha sozinho. Mora em:

- Evento na timeline
- Campo `sessao_expira_em` / `ultima_interacao`
- Automação que age dentro da janela
- Tarefa se a janela estiver fechando sem resposta

Se a sessão virar coluna, o board passa a mostrar o relógio da Meta, não o seu processo comercial.

<a id="evento"></a>
