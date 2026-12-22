## Glossário em português claro

Todo termo técnico deste guia, traduzido. Se alguém usar uma palavra que não está aqui, peça para traduzir, provavelmente dá para dizer mais simples.

**Pipeline**: o conjunto ordenado de etapas por onde um card passa, do início ao desfecho do processo. Serve para vendas, atendimento, CS, onboarding e conteúdo. Uma por processo, não por produto ou campanha. Na HubSpot, a *Deal Pipeline* é um recorte operacional dentro do funil, orientado ao processo do time sobre um Card. **Pipeline não é funil de marketing** (veja [capítulo 3](#funil-pipeline)).

**Funil de marketing / aquisição**: o caminho de atração, nutrição e elevação de consciência antes da negociação (páginas, anúncios, e-mail, Flow Builder). Roda no Contato, com `checkpoint_*` e tags cumulativas, sem criar Card. Na HubSpot, é a visão holística ponta a ponta do Lifecycle (Visitante → Lead → MQL → SQL → Oportunidade → Cliente). Pipeline não é funil: “Toda pipeline pode ser lida como um gráfico de funil, mas nem todo funil de marketing deve virar uma pipeline.” Veja o [capítulo 3](#funil-pipeline).

**Processo comercial / motion**: o caminho completo de um tipo de venda: etapas, time, ritmo, campos obrigatórios e o que conta como ganho. É a unidade certa da pipeline: processo novo, pipeline nova; mesmo processo, mesma pipeline.

**Campanha**: ação com público definido (segmento), oferta, janela de tempo, sequência de mensagens e medição própria. Reativação, lançamento e Black Friday são campanhas, quem demonstra interesse ganha card na pipeline normal, marcado com a campanha. Nunca crie uma pipeline por lançamento: o funil do lançamento roda no Contato (modelo híbrido, capítulo 19). Só se houver recuperação humana na janela de carrinho, use a pipeline única e opcional *[Vendas] Recuperação de Carrinho de Lançamentos (Opcional)* (capítulo 19), diferenciando cada edição pela tag `campaign_prd_*` e pelo campo `campanha_ativa`.

**Reativação / win-back**: chamar de volta quem já comprou ou esfriou. Como ação com janela, é campanha. Só vira pipeline se for operação permanente, com time, processo e prazos próprios.

**Teste das 6 coisas**: a régua para criar pipeline nova: colunas/portões, time/dono, prazo/ciclo, campos obrigatórios, definição de ganho e permissão. Separar só se pelo menos 3 mudarem, e houver volume para gerir.

**Coluna / estágio**: uma etapa da pipeline. O card está em uma etapa só, e a etapa tem critério claro de entrada e saída.

**Card**: o objeto genérico que anda no pipeline. Representa uma instância do processo daquele pipeline: uma negociação em vendas, um chamado em atendimento, uma implantação em onboarding, uma peça em conteúdo. A mesma pessoa pode ter vários cards. “Oportunidade” não é o nome do card: é o estágio comercial do ciclo de vida do contato.

**Tag / label**: rótulo de agrupamento. Várias ao mesmo tempo, sem ordem, para agrupar e disparar mensagens.

**Campo personalizado**: valor atual de um atributo (“valor: R$ 12.000”). Ao atualizar, o valor antigo é substituído.

**Tarefa / atividade**: ação futura com dono e prazo: o que ainda falta fazer.

**Evento**: registro histórico de algo que já aconteceu, com data e hora, que ninguém edita nem apaga.

**Campo-resumo / campo derivado**: resumo calculado automaticamente a partir dos eventos: quantas vezes aconteceu, quando foi a última vez.

**Ciclo de vida / jornada**: o nível da pessoa na relação com a empresa: Lead → MQL → SQL → Oportunidade → Cliente. Só sobe, e vale para a empresa inteira.

**MQL**: pessoa que o marketing aprovou como pronta para vendas (ex.: formulário de qualificação aprovado).

**SQL**: pessoa que vendas aceitou e qualificou pelo critério comercial escrito (fit, dor, intenção). É uma decisão de vendas, não um evento de agenda: o comprovante varia por modelo (call agendada, call realizada, triagem do SDR ou conversa no WhatsApp).

**Lead Status**: o detalhe dentro do SQL: tentando contato, conectado, momento ruim, desqualificado.

**Oportunidade**: estágio do ciclo de vida do Contato em que existe negociação comercial real em aberto, com escopo ou oferta, valor e previsão (ex.: proposta apresentada). Não é o **Card**: o Card é o objeto genérico que anda na pipeline e pode nascer antes ou depois de a pessoa virar Oportunidade. Na WorkSales hoje, o `journey_stage` nativo ainda não tem `oportunidade`.

**Segmento**: filtro salvo que mostra só quem atende a certos critérios de tag, campo, ciclo de vida ou evento.

**Automação**: regra que, quando algo acontece, executa ações sozinha (aplica tag, cria tarefa, move o card, envia mensagem).

**No-show**: a pessoa marcou a call e não apareceu.

**SLA / rotting**: prazo máximo que o card pode ficar parado numa etapa antes de acender o alerta (“apodrecendo”).

**Probabilidade**: chance estimada de fechar a partir daquela etapa. Serve para prever receita; calibre com o seu histórico.

**Forecast**: previsão de receita: valor das vendas em aberto multiplicado pela probabilidade de cada etapa.

**Append-only**: só adiciona linha nova, nunca apaga nem sobrescreve. É assim que o histórico de eventos deve funcionar.

**Metadado**: detalhe que vai junto com o acontecimento (produto, valor, canal).

**Idempotência**: se o aviso repetir, não duplica: o mesmo pagamento avisado duas vezes conta uma vez só.

**Webhook**: mensagem automática que um sistema manda para o outro quando algo acontece (ex.: gateway avisa “pagamento aprovado”).

**Opt-in / opt-out**: permissão para receber mensagens / pedido para sair. Opt-out se respeita sempre, sem exceção.

**De-para (matriz de migração)**: o mapeamento de cada objeto da migração: o que era no CRM de origem, o que vira no CRM novo, e a regra da tradução. Aprovado por gente antes de transportar qualquer coisa.

**MCP**: a porta que permite a um agente de IA ler (e, quando autorizado, ajustar) a estrutura do CRM: pipelines, campos, tags e amostras. Ótimo para explorar e conferir; não é ferramenta de carga em massa.

**API / importação em lote**: a carga em massa: transporta muitos registros de uma vez, do mesmo jeito sempre, com registro do que foi transportado.

**ID externo**: o número de série que cada registro tinha no CRM antigo. Viaja junto para o sistema reconhecer “esse já veio” e não duplicar se rodar de novo.

**Ensaio (dry-run)**: rodar a mudança de mentirinha, sem gravar nada, só para ver o que aconteceria e onde daria erro.

**Lift-and-shift**: copiar o CRM de origem do jeito que está para o CRM novo. Muda o endereço, não a bagunça. É o que este capítulo ensina a não fazer.

**Reconciliação**: conferir a mudança contando os registros: quantos contatos, cards e reais havia antes e quantos há depois, por pipeline, coluna, tag e responsável.

**Virada (cutover) e delta**: o momento de trocar de sistema de verdade; o delta é só o que mudou no sistema antigo depois da carga principal, transportado na virada para nada se perder.

**Rollback**: o plano de voltar atrás se a virada der errado: como retornar ao sistema antigo sem perder o que foi feito no caminho.

**Governança**: quem pode criar etapa, tag e campo, e a revisão periódica para arquivar o que ninguém usa.

**External ID (`external_id`)**: o número de série que o registro tinha no CRM antigo, carregado junto no novo para rastrear origem, vincular contato ↔ deal ↔ conversa e auditar reconciliação.

**Regra de sobrevivência**: critério objetivo de qual dado vence quando dois registros duplicados trazem valores diferentes (ex.: registro com compra vence; mais recente vence; opt-out sempre vence opt-in).

**Go/No-Go**: decisão formal com dono nomeado, baseada em critérios objetivos de aceite, que autoriza (ou segura) a virada para o CRM novo.

**Coexistence (WhatsApp)**: modo suportado por parceiros da Meta em que o app WhatsApp Business e a Cloud API funcionam juntos no mesmo número sem perder o histórico do aparelho.

**Conversation Routing**: configuração no Meta Business Suite que define qual parceiro/app recebe e responde às conversas de WhatsApp ou Instagram quando há mais de um conectado.

**SLA de 1ª resposta × SLA de etapa**: o primeiro mede tempo até o primeiro retorno no inbox; o segundo mede quanto tempo um card pode ficar parado na mesma coluna antes de alertar.

**Coexistência (Coexistence)**: conectar à Cloud API um número que continua no app WhatsApp Business. Compartilha até 180 dias de mensagens 1:1 e mídias só dos últimos 14 dias, se o cliente aceitar e a sincronização começar em até 24h.

**Compartilhamento de número**: no novo modelo de contas da Meta, o cliente compartilha a conta WhatsApp com o novo parceiro em vez de migrar o número. É aditivo: o parceiro antigo só sai por decisão do cliente.

**JSON intermediário**: formato padronizado entre a extração da origem (API, export ou navegador) e a criação do rascunho na WorkSales, usado para formulários, fluxos e agentes.

**Nível de extração**: 1 = JSON completo por API ou arquivo; 2 = híbrido de API pública + navegador na interface normal (ManyChat); 3 = sem API e sem exportação, reconstrução pelas regras que o cliente descreve.

**Triagem em 4 baldes**: classificar cada automação ou chatbot da origem em migra 1:1, reescreve como agente de IA, mantém fora via webhook ou descarta.

**Rascunho (draft)**: versão salva e não publicada de formulário, automação ou agente na WorkSales. Toda recriação de migração fica em rascunho até a aprovação do cliente.

<a id="fontes"></a>
