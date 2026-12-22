## Apêndice B · Pilotagem de eventos hoje

A WorkSales ainda não tem um módulo nativo de Eventos (capítulo 6). Enquanto isso, dá para operar eventos de lançamento, webinar e imersão com o modelo híbrido, sabendo os limites.

### Receita prática

1. **Identifique a edição** pela sigla de 3 letras e marque a participação com a tag cumulativa `campaign_prd_<sigla>_inscrito`.
2. **Registre cada marco real e confiável** com uma tag cumulativa própria (`goal_prd_<sigla>_*`, `webinar_prd_*`): formulário, pesquisa, checkout, boleto, Pix, compra. Nunca remova.
3. **Guarde o estado atual** em campos de lista fechada no Contato: `campanha_ativa` e `estagio_lancamento` (`Inscrito` → `No grupo` → `Pesquisa respondida` → `Em oferta` → `Comprador`).
4. **Dispare as ações** pelos gatilhos nativos do Flow Builder (formulário respondido, evento da Hotmart, mensagem recebida, tag adicionada) e por webhooks de entrada. Para ligar fluxos, use `automation.continue_flow` (capítulo 9).
5. **Só crie Card** quando houver intenção comercial com dono humano, como na recuperação de carrinho (capítulo 19, lançamento híbrido).
6. **Meça por segmento:** conte contatos por tag de marco e por valor do campo de estágio, e exporte para BI quando precisar cruzar com receita.

### Os 3 limites estruturais dessa emulação

| Limite | O que isso impede hoje | Contorno |
| --- | --- | --- |
| Sem propriedades na ocorrência | A tag não carrega detalhes do fato, como número da aula ou percentual assistido. | Campo de lista fechada ou campo-resumo no Contato, só para o último valor. |
| Sem contagem de repetições | Reaplicar uma tag não conta quantas vezes o fato aconteceu nem o intervalo entre eles. | Campo contador e campo de data atualizados por automação, quando o gatilho permitir. |
| Sem relatório nativo de funil por eventos | Não há funil “inscreveu → assistiu → comprou” pronto na plataforma. | Contagem por segmento ou exportação para BI. |

O desenho do módulo nativo de Eventos (objeto de evento de marketing + stream imutável de eventos de comportamento, linha do tempo e funil por eventos) ainda não existe no produto.
