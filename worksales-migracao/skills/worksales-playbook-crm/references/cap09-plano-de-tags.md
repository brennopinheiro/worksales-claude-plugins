> **Neste arquivo:** As 6 categorias de tags cumulativas na WorkSales · Errado × Certo: migrando de stack fragmentado (ManyChat + Beehiiv/ActiveCampaign + CRM) para a WorkSales · Tags de origem × tracking nativo: não duplique origem em tag · Caso real de atribuição: “veio de anúncio, aplicou, depois chegou por post orgânico. Sobrescrevo a origem?” · Regras de ouro das tags · Roteamento entre automações e tags auxiliares · Governança

## 09 · Plano de tags para uma operação de negócios digitais

**Status: Existe hoje**. Tags e categorias existem no painel e na importação em massa (nota MCP v1.5.0: listagem detalhada por nome/cor ainda é parcial via MCP, mas o recurso existe na plataforma).

Tag é para marcar marcos que aconteceram, não para guardar estado atual nem representar progresso. O plano abaixo segue o padrão *plano de campos e tags v4* do Brenno, adaptado à WorkSales, que já integra CRM, Inbox, Flow Builder, e-mail e formulários no mesmo lugar.

> **Em resumo:** Estado atual mora em campo, que sobrescreve. Marco que aconteceu mora em tag, que só é adicionada e nunca removida. Tag não indica progresso e não substitui campo, segmento, ciclo de vida nem origem nativa.

> **Princípio fundamental:**
>
> - **CAMPO** = valor único, **sobrescreve**: estado atual, métricas, checkpoints, status de cliente, status de checkout, RFM, scores.
> - **TAG** = cumulativa, **só adiciona e nunca remove**: marcos, compras, lead magnets, interesses, eventos, campanhas.
>
> **Regra de ouro: “Estado atual = Campo. Evento ou marco que aconteceu = Tag.”**

**Nomenclatura padrão:** `categoria_prd_subcategoria_detalhes`. Em `snake_case`, minúsculas, sigla do produto com 3 letras (`prd`, ex.: `wpc`, `mnt`), separador `_`, sem acento, no máximo 50 caracteres.

### As 6 categorias de tags cumulativas na WorkSales

| # | Categoria | O que registra | Exemplos | Regra |
| --- | --- | --- | --- | --- |
| 1 | `cliente_prd` | Comprou o produto | `cliente_wpc` · `cliente_mnt` | Aplicada pelo pagamento confirmado no gateway. Nunca remove. |
| 2 | `goal_prd_*` | Marcos irreversíveis de conversão | `goal_wpc_comprou` · `goal_mnt_agendou_call` · `goal_wpc_completou_onboarding` | Um marco atingido não deixa de ter acontecido. Só adiciona. |
| 3 | `lm_prd_*` | Lead magnets consumidos | `lm_wpc_ebook_automacao` · `lm_wpc_checklist_lancamento` | Acumula todos os materiais que a pessoa pegou. |
| 4 | `topic_prd_*` | Interesses demonstrados | `topic_wpc_automacao` · `topic_mnt_gestao` | Interesse demonstrado fica registrado, mesmo que mude depois. |
| 5 | `webinar_prd_*` | Marcos de webinar evergreen | `webinar_wpc_registrado` · `webinar_wpc_assistiu_completo` · `webinar_wpc_nao_compareceu` | Cada marco é uma tag nova; não remove a anterior. |
| 6 | `campaign_prd_*` | Participação em campanhas pontuais e lançamentos | `campaign_wpc_blackfriday_2026_inscrito` · `campaign_wpc_lancamento_q1_comprou` | Marca participação na campanha sem criar pipeline nova (capítulo 11). |

**Nota:** `action_prd_*` entra de forma enxuta, só para toques assistidos de alto sinal sem UTM limpa (ex.: `action_wpc_direct_palavra_chave`, `engajou_post_reels`). Consentimento e opt-out usam o recurso nativo de privacidade da WorkSales (`crm_contact_privacy`: descadastro de marketing ou de canal, registrado na linha do tempo do contato), não tag.

### Errado × Certo: migrando de stack fragmentado (ManyChat + Beehiiv/ActiveCampaign + CRM) para a WorkSales

No stack fragmentado, muita coisa virava tag ou campo de cola só para cruzar a mesma pessoa entre ferramentas diferentes. Na WorkSales, CRM, Inbox, Flow Builder, e-mail e formulários estão no mesmo banco, então parte disso morre, parte muda de objeto e parte fica no contato.

| Grupo | Item | Errado (como era no stack fragmentado) | Certo na WorkSales |
| --- | --- | --- | --- |
| **Morre** | IDs de cola `manychat_id` e `crm_id` | Guardar o ID de cada ferramenta para juntar o mesmo contato | Não precisa: contato, conversa e card já estão ligados nativamente. `beehiiv_id` só fica se o Beehiiv continuar em paralelo para newsletter. |
| **Morre** | Tags `source_prd_*` | Origem duplicada em tag | Origem e UTMs nativas do Contato e do Card (bloco de atribuição abaixo) |
| **Morre** | `stage_prd` e `canal_prd` no Contato | Estágio e canal da negociação copiados para o contato, porque ManyChat e Beehiiv não enxergavam cards | Estágio é a coluna do Card; canal/origem da negociação mora no Card |
| **Morre** | Tags de perfil / segmento | `nicho_saude`, `faturamento_10-50k` como tags | Campos de Contato + Segmentos (filtros salvos sobre esses campos) |
| **Morre** | Tags de ciclo de vida | `lead`, `cliente`, `ex-cliente` como tags | Ciclo de vida: `lifecycle_prd` / `journey_stage` (capítulo 7). Compra do produto continua como `cliente_prd`, que é marco, não estado. |
| **Morre** | Micro-tags `action_` para cada abertura/clique de e-mail | Uma tag por abertura ou clique | E-mail e fluxo nativos registram isso; `action_` só para toque assistido de alto sinal |
| **Morre** | Criar e remover tags transitórias | `tags_remove: status_wpc_pix_gerado` | Vira campo `checkout_status_prd`, que sobrescreve o estado atual |
| **Muda para o Card** | `checkout_status_prd` e `checkout_falha_motivo_prd` | No contato | No Card: cada tentativa de compra/recuperação é um card, e o histórico da 2ª tentativa não se perde |
| **Muda para o Card** | `sck_prd` e `converting_source/medium/campaign_prd` | No contato | No Card: a atribuição da conversão pertence ao card fechado |
| **Muda para o Card** | `lead_temperature` comercial | Quente/Morno/Frio no contato | No Card: é a temperatura daquela oferta (capítulo 8). No contato ficam `engagement_recency`, `engagement_frequency` e `lead_score` global com a marca |
| **Fica no Contato** | Cadastro e perfil / ICP | Às vezes em tag | `documento`, `doc_type`, `ig_username`, `ig_verificado`, `ig_seguidores`, `perfil_produto` |
| **Fica no Contato** | RFM completo | Recalculado fora e copiado entre ferramentas | `total_purchases`, `total_spent`, `avg_ticket`, `days_since_purchase`, `rfm_recency`, `rfm_frequency`, `rfm_monetary`, `rfm_score`, `rfm_segment` |
| **Fica no Contato** | Status de cliente por produto | Tags de estado como `cliente_wpc_ativo` | `tipo_acesso_prd` (`vitalicio` / `assinatura`) e `status_cliente_prd` (`ativo` / `inadimplente` / `cancelado` / `reembolsado`) |
| **Fica no Contato** | Ciclo de vida por produto | Tags de estágio | `lifecycle_prd`, bom contorno enquanto o `journey_stage` nativo estiver preso à coluna |
| **Fica no Contato** | Primeira origem | Tag de origem | `first_touch_*`, nunca sobrescrito |
| **Fica no Contato** | Engajamento global com a marca | Misturado com temperatura comercial | `engagement_recency`, `engagement_frequency`, `lead_score` |
| **Fica no Contato** | Checkpoints de fluxos pré-pipeline | Uma tag por pergunta do fluxo | `checkpoint_qualificacao_prd`, `checkpoint_webinar_prd`, `checkpoint_onboarding_prd` (capítulo 18) |

### Tags de origem × tracking nativo: não duplique origem em tag

> **Regra prática: não duplique origem/UTM em tag.** **[FATO]** Na WorkSales, pelo MCP v1.5.0, tanto o Contato quanto o Card já guardam origem estruturada: fonte, grupo de campanhas, campanha da Meta, conjunto, anúncio e UTMs. `crm_opportunity_list` devolve a primeira origem do contato e a origem do card, e `crm_metrics_read` agrupa por `origin` e `campaign` e filtra por UTM, escolhendo o toque com `origin_scope` (`first` = primeira origem do contato; `card` = origem do card).
>
> Criar uma tag para cada anúncio, fonte ou UTM polui o plano de tags e gera retrabalho. A origem reportável mora nos campos nativos de origem.

**Quando a tag faz sentido nessa camada:** só para **toques assistidos / eventos** (ex.: `direct_palavra_chave`, `participou_live_dez`, `engajou_post_reels`) ou, só em último caso, como gatilho técnico de um fluxo quando o sinal vem de fora do Flow Builder e não há evento nativo nem UTM limpa (veja “Roteamento entre automações e tags auxiliares” abaixo). O motivo: um campo guarda 1 valor por vez, enquanto as tags acumulam o histórico de interações sem mexer na atribuição.

### Caso real de atribuição: “veio de anúncio, aplicou, depois chegou por post orgânico. Sobrescrevo a origem?”

Cenário passo a passo:

1. A pessoa vê um anúncio da Meta e chega ao formulário.
2. Aplica no formulário. O card nasce com a origem do anúncio.
3. Não abre a conversa no WhatsApp.
4. Depois vê um post, começa a seguir o perfil no Instagram.
5. Chama pelo direct a partir de um post orgânico.

**Resposta direta: não sobrescreva a origem que abriu o card.**

| Onde | O que fazer | Por quê |
| --- | --- | --- |
| **Card aberto** (a mesma negociação) | **Não sobrescreve** a origem que abriu o card (Anúncio Meta). O post orgânico entra como **toque assistido**: tag enxuta de evento/interação (ex.: `engajou_post_reels`) ou histórico da conversa. | Se sobrescrever, você apaga o anúncio que pagou pela aplicação e distorce o ROAS e o CAC. |
| **Contato** | A **Primeira Origem (First-Touch)** nunca é sobrescrita. Se a operação quiser medir o último toque, use um campo separado de **Último Toque (Last-Touch)**, que atualiza a cada nova interação. | A primeira origem mostra quem trouxe o lead para a base; o último toque mostra o que gerou a interação mais recente. São perguntas diferentes. |
| **Novo Card** (novo ciclo) | A origem de card só “muda” quando nasce um **novo card**. Ex.: o Card 1 foi perdido e, meses depois, a pessoa volta por um post orgânico e abre o Card 2, com origem orgânica. | O histórico completo do Card 1 fica preservado, e cada ciclo comercial mantém a sua própria atribuição. |

> **[A CONFIRMAR] Comportamento da origem do card:** no MCP, o filtro `origin_scope: "card"` é descrito como “origem do card (último toque)”. Ainda não verificamos se um toque posterior, como o post orgânico do exemplo, atualiza sozinho a origem do card aberto. A regra recomendada acima é a boa prática de atribuição; antes de confiar no relatório por origem do card, confirme com a software house se a origem do card fica travada na abertura ou acompanha o último toque.

### Regras de ouro das tags

- Tag **não é estágio**: nada de `em-negociacao` duplicando a coluna.
- Tag **não é tarefa**: `ligar-amanha` é tarefa com prazo.
- Não duplicar tag e campo com o mesmo significado sem decidir **qual é a fonte da verdade**. Para origem, a fonte da verdade são os campos nativos de origem, não a tag.
- Tag cumulativa só é adicionada, nunca removida. Estado que muda (checkout, status de cliente, checkpoint) vai para campo.
- Nomenclatura: `categoria_prd_subcategoria_detalhes`, minúsculas, sem acento, separador `_`, sigla do produto com 3 letras, até 50 caracteres.

### Roteamento entre automações e tags auxiliares

**[FATO]** Conectar fluxos na WorkSales **não precisa de tag auxiliar**: o Flow Builder já tem as ações nativas **Continuar em outro fluxo** (`automation.continue_flow`) e **Encerrar outras execuções relacionadas** (`automation.cancel_related_runs`), verificado no catálogo de ações do MCP. É o mesmo padrão do HubSpot (“Go to workflow”) e da ActiveCampaign (“Start an automation” / “End another automation”).

| Necessidade | Onde mora na WorkSales | Por quê |
| --- | --- | --- |
| Mover o contato de um fluxo para outro | Ação `automation.continue_flow`; se o fluxo anterior não deve continuar rodando, `automation.cancel_related_runs` | A passagem é explícita no próprio fluxo, sem tag de cola e sem risco de dois fluxos rodando ao mesmo tempo. |
| Saber em que estágio da automação o contato está agora | Campo de lista fechada no Contato (ex.: `estagio_automacao_prd`) | Estado atual sobrescreve: um valor por vez, pronto para filtro e segmento. |
| Guardar o caminho que a pessoa já percorreu | Tag cumulativa de marco (`goal_prd_*`, `campaign_prd_*`, `webinar_prd_*`) | Histórico: só adiciona, nunca remove, e acumula todos os marcos atingidos. |
| Usar tag como gatilho técnico | Só em último caso: quando o sinal vem de fora do Flow Builder e não existe evento nativo para ele | A tag **nunca é removida**. Na ActiveCampaign, disparar o mesmo fluxo de novo pela mesma tag exige remover e reaplicar a tag, o que conflita com a regra de tag cumulativa deste capítulo. |

**Limite atual do Flow Builder:** hoje os campos personalizados ainda não aparecem no gatilho “Campo alterado” nem nas ações de atualização de contato ou card. Contorno temporário: registrar o estágio em nota ou atividade padronizada e atualizar o campo por formulário, importação ou operação, nunca com tag removível.

### Governança

- Quem cria tag/campo/coluna: **admin/ops**: não cada vendedor por conta própria.
- Revisão trimestral: tag sem uso em 90 dias é arquivada.
- Arquivar em vez de deletar quando há histórico.
- Limite prático: se a lista de tags não cabe numa página de referência, ela já perdeu o controle.

<a id="modelos"></a>
