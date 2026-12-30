# Conferir o de/para com os dados (antes de criar qualquer coisa na WorkSales)

O de/para foi feito com a estrutura e uma amostra. Antes de montar a WorkSales, o assistente confere o de/para com **todos** os contatos e oportunidades. Assim, o que só aparece nos dados completos (um valor que não está nas opções, um campo que parecia vazio, uma etiqueta usada só em oportunidades) é resolvido antes de criar a estrutura, e não depois de importar.

Vale nos dois caminhos. Gate: `depara_conferido_com_dados`. Sem ele, nada é criado na WorkSales.

## Quando

Logo depois do "sim" no de/para (`depara_assinado`, ou `depara_simples_aprovado` no caminho "manter como está"). É a primeira vez que se pede dados de pessoas. A WorkSales não precisa estar conectada para esta parte.

## Pedir a exportação

Diga ao cliente: "O de/para está aprovado. Antes de criar qualquer coisa na WorkSales, quero conferir esse de/para com todos os seus contatos e oportunidades, para não descobrir um problema só depois de importar. Exporte do sistema antigo os contatos e as oportunidades (com todos os campos, etiquetas, etapa, situação, responsável e motivo de perda) e salve em `1_sistema_antigo/`, sem mexer nos arquivos."

- Explique onde fica a exportação no sistema dele. Se não souber o caminho exato da tela, diga que não sabe e peça para ele procurar "Exportar" na lista de contatos e na de oportunidades. Não invente menu.
- Conversas ainda não: só se o histórico for levado, e na etapa 5.
- Se a exportação do sistema não trouxer alguma coluna (por exemplo, motivo de perda ou carteira), anote o que faltou e siga com o que veio.

## O que conferir

Leia os arquivos em `1_sistema_antigo/` e compare com as abas `de_para`, `campos`, `tags`, `pipelines`, `motivos_perda` e `times`. Cada ponto abaixo vira uma linha na lista para o cliente.

1. **Pipelines e etapas:** toda combinação pipeline + etapa que tem oportunidade nos dados tem destino no de/para. A contagem por pipeline e etapa bate com o `volume` do inventário (diferença grande: explique o motivo).
2. **Situação:** oportunidades ganhas e perdidas, e as que estão numa etapa que vira resultado (ex.: "Venda", "Perdido"), têm regra no de/para. A oportunidade fechada entra na última etapa de trabalho em que estava; quando a exportação não diz qual (a etapa é o próprio "Perdido"), proponha a primeira etapa do pipeline e diga esse critério ao cliente, nunca uma etapa escolhida sem explicar.
3. **Campos com dado:** todo campo preenchido nos dados está no de/para. Campo marcado para descartar que tem dado: mostre quantos registros perdem o valor e peça confirmação.
3b. **Mesmo campo no contato e na oportunidade:** se um campo existe nos dois com o mesmo sentido (ex.: nível, prazo, cargo), mostre por campo: quantas oportunidades têm resposta, em quantas o contato está vazio, igual ou diferente. Na WorkSales fica um campo só, no lugar decidido no de/para (teste da segunda aplicação). Quando ele fica no contato: o contato vazio recebe a resposta da oportunidade mais recente; quando os dois brigam, vale a do contato, e a da oportunidade fica guardada em `2_importacao_worksales/conferencia/campos_conflito.csv`. Quando fica na oportunidade: cada oportunidade vazia recebe o valor do contato dela. Mostre as contagens ao cliente antes de aplicar.
4. **Valores dos campos de lista:** todo valor usado nos dados existe nas opções do campo na aba `campos` (ou tem regra de troca). Liste os que sobram com a quantidade. Grafias diferentes do mesmo valor viram uma opção só, com o ok do cliente.
5. **Campo de texto que se comporta como lista:** com os dados completos, confirme (ou desfaça) a sugestão de lista. Mostre todos os valores e quantos registros têm cada um.
6. **Formato:** datas, números e moeda que não vão entrar no tipo do campo de destino (ex.: texto num campo de número). Conte e mostre 3 exemplos sem dados de pessoas.
7. **Etiquetas:** toda etiqueta usada nos dados (em contatos e em oportunidades) tem destino; na WorkSales elas ficam só no contato, então diga quantas etiquetas de oportunidade vão para o contato e quantas já estavam lá, inclusive o nome padronizado, se o cliente aprovou padronizar (`worksales-origem-auditoria-depara/references/padronizar-etiquetas.md`). Etiqueta do de/para que não aparece em nenhum registro: pergunte se ainda precisa existir.
8. **Motivos de perda:** todo motivo usado tem destino na aba `motivos_perda`.
   **Perda automática por inatividade:** se um motivo mostra que o próprio sistema fechou a oportunidade (ex.: "Card sem movimentação - marcado automaticamente"), conte quantas, o prazo de hoje (dias entre a criação e a perda, pela mediana), os pipelines e as etapas em que elas estavam. Na WorkSales isso não é automação: cada pipeline tem, nas configurações, um tempo de inatividade; a oportunidade parada esse tempo recebe o motivo de perda de inatividade e é arquivada sozinha. Não vai para a aba `fluxos`. Pergunte uma vez, mostrando o prazo de hoje, em quais pipelines liga e com quantos dias (a escolha é do cliente: 7, 10, 20, 30 dias...), e anote em `inatividade_dias` nas linhas daquele pipeline na aba `pipelines`. Se o prazo de hoje pegou etapas avançadas (ex.: agendado, aguardando pagamento), diga quantas foram perdidas assim. O motivo antigo tem como destino o motivo de inatividade.
9. **Responsáveis e carteiras:** todo responsável e toda carteira usados nos dados estão na aba `times`. Responsável que não está mais na empresa: pergunte para quem vão as oportunidades dele.
10. **Contatos sem oportunidade e oportunidades sem contato:** só as contagens, para o cliente saber o que vai entrar.
11. **Caminho dos contatos entre pipelines** (se a auditoria já mostrou o mapa pelo conector, aqui só confirme com todos os registros): para cada contato com oportunidades em mais de um pipeline, ordene as oportunidades pela data de criação e conte as passagens de um pipeline para outro (ex.: "1 Funil Vendas → 4 Acomp +3 Meses: 120 contatos"). Para cada passagem, diga:
    - em quantas a oportunidade anterior já estava fechada (ganha ou perdida) quando a nova foi criada, e em quantas as duas ficaram abertas ao mesmo tempo (duplicidade);
    - o motivo de perda mais comum da anterior, quando houver (ex.: "Movido para +3 meses");
    - o tempo médio entre uma e outra.
    Mostre ao cliente as passagens com mais contatos (até 10) e pergunte se esse caminho é de propósito. Isso ajuda a decidir se na WorkSales a passagem vira uma automação (perdeu com tal motivo, cria oportunidade no outro pipeline), se os dois pipelines viram um só ou se as duplicadas abertas precisam ser fechadas antes de importar. No caminho "manter como está", só mostre e anote: não proponha juntar pipelines. Grave só as contagens em `4_registros/caminho_entre_pipelines.md`, sem dados de pessoas.

## Como mostrar e gravar

- Para o cliente: uma lista curta só com o que precisa de decisão, uma pergunta por vez, com a quantidade de registros de cada ponto. O que bateu vira uma linha só ("pipelines, etapas e motivos de perda: tudo com destino").
- Cada decisão atualiza a aba da planilha certa (`de_para`, `campos`, `tags`, `motivos_perda` ou `times`). Na `de_para`, anote em `regra_transformacao` "conferido com os dados em <data>".
- Na planilha de controle, só contagens. A lista de registros com problema (com nome, telefone ou e-mail) fica em `2_importacao_worksales/conferencia/conferencia_depara.csv`.
- No fim, peça um "sim" para o de/para conferido e grave o gate `depara_conferido_com_dados` (quem, data e um resumo: quantos pontos, quantos resolvidos).

No fim, atualize o resumo visual (`references/relatorio-html.md`) com uma seção "Conferência com os dados" e os números completos.

## Depois

A montagem da WorkSales (`/worksales-migracao:montar`, ou o passo de montar da importação rápida) só começa com esse gate fechado. A preparação das planilhas usa a mesma exportação: não peça de novo, a menos que ela tenha mais de 48 horas (o sistema antigo continua recebendo contatos e oportunidades, e o que entrou depois se perderia). Nesse caso, peça uma exportação nova, salve ao lado da anterior com a data no nome e repita só os pontos 1, 4, 7 e 9.
