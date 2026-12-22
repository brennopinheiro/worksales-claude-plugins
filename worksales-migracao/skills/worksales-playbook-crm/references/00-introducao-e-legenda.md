WorkSales · Guia v5 · Nivelamento, Migração de CRM, Formulários, Automações e Templates

# Pipeline sem confusão: coluna, tag, campo e tarefa no lugar certo

Pipeline bagunçado quase nunca é problema da ferramenta. É problema de **guardar cada coisa no lugar errado**: tag virando etapa, tarefa virando etapa, evento virando etapa. Este guia ensina onde cada coisa mora, com exemplos simples, modelos prontos por tipo de funil e um teste para treinar o time.

> **A tese central:** cada objeto do CRM responde **uma** pergunta. Se você sabe qual pergunta está fazendo, sabe onde a informação mora, e ninguém precisa “achar” nada.

- **Etapa / coluna:** Mostra em que ponto do processo o card está. O card fica em uma etapa por vez.
- **Tag:** Rótulo de agrupamento. Um contato ou card pode ter várias tags ao mesmo tempo.
- **Campo:** Guarda o valor atual de um atributo. Ao atualizar, o valor anterior é substituído.
- **Tarefa:** Ação futura com dono e prazo: “Ligar para a Maria amanhã às 10h.”
- **Evento:** Registro histórico do que já aconteceu: “14h, Maria faltou na call.” Não se edita.
- **Ciclo de vida:** Maior marco que a pessoa já atingiu: Lead → MQL → SQL → Oportunidade → Cliente. É da pessoa e só avança.
- **Segmento:** Filtro salvo que mostra só quem atende a critérios de tag, campo, etapa ou evento.
- **Automação:** Reage a um gatilho e executa ações sozinha: aplica tag, cria tarefa, move o card, envia mensagem.

**Campo é a foto de agora; evento é o filme inteiro. Tarefa é o que falta fazer; evento é o que já aconteceu.** Guarde essas duas frases e metade da confusão some.

Para fixar, duas comparações de apoio: a tag funciona como uma etiqueta que você aplica em vários contatos ao mesmo tempo, sem mudar a etapa de nenhum deles; e a tarefa é um lembrete do que ainda falta fazer, enquanto o evento é o registro do que já aconteceu.

**Status na WorkSales (v1.5.0):**

- **[Existe hoje]** pronto na plataforma
- **[Existe diferente]** recurso existe com comportamento diferente do ideal (veja nota)
- **[Proposta + contorno hoje]** desenho futuro com substituto operacional aplicável hoje

## Índice

- [1 · Os 7 objetos](#objetos)
- [2 · Teste rápido](#teste)
- [3 · Regras das colunas](#regras)
- [4 · Caso reunião](#reuniao)
- [5 · Contatado & WhatsApp](#whatsapp)
- [6 · Evento](#evento)
- [7 · Ciclo de vida](#ciclo)
- [8 · Contato × card](#campos)
- [9 · Plano de tags](#tags)
- [10 · Modelos prontos](#modelos)
- [Mapa de arquitetura de pipeline](#mapa)
- [Catálogo de templates além de vendas](#catalogo)
- [11 · Quantas pipelines?](#quantas)
- [12 · Anti-padrões](#antipadroes)
- [13 · Métricas & governança](#metricas)
- [14 · Checklist](#checklist)
- [15 · Migração de CRM](#migracao)
- [16 · Canais & opt-in](#canais)
- [17 · Formulários](#formularios)
- [18 · Automações & chatbots](#automacoes)
- [19 · Biblioteca de templates](#templates)
- [Glossário](#glossario)
- [Fontes](#fontes)
- [Apêndice B · Pilotagem de eventos hoje](#apendice-b)

<a id="objetos"></a>

