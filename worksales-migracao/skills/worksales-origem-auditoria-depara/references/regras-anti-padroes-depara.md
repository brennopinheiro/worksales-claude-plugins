# Anti-Padrões e Regras de Transformação (v1.0)

## Colunas obrigatórias da aba `de_para` da `controle_migracao.xlsx`
`objeto_antigo;tipo_antigo;pipeline_antigo;volume;decisao;objeto_novo;tipo_novo;regra_transformacao;exemplo;dono_aprovador;status;status_existencia;substituto_hoje`

- Uma linha por par origem → destino. `decisao`: `migrar como está`, `transformar`, `juntar com`, `arquivar` ou `descartar`.
- `objeto_novo`: nome exato de uma linha das abas `pipelines`, `campos`, `tags`, `motivos_perda` ou `times` (etapa como "Vendas › Proposta enviada"); vazio se arquivar ou descartar. `tipo_novo`: a categoria.
- Destino fora das abas (privacidade do contato, situação da oportunidade, tarefa): `objeto_novo` vazio e o destino descrito em `regra_transformacao`.
- `exemplo`: valor de lista ou ilustrativo, nunca dado de pessoa.

## Transformações padrão obrigatórias
| Origem (anti-padrão) | Destino correto na WorkSales |
|---|---|
| Etapa "No-show" / "Reagendou" | Mantém na etapa anterior + tarefa de remarcação + campo `qtd_no_shows` na Oportunidade |
| Etapa "Follow-up" / "Aguardando" | Tarefa com data/hora e prazo (nunca etapa de espera) |
| Etapa "MQL" / "SQL" / "Cliente" | Coluna `estagio_jornada` da aba `pipelines` nas 3 camadas (nunca nome de etapa); "Cliente" vira a etapa de tipo `ganho` |
| Etapa "Em pagamento" como ciclo de vida | Etapa operacional da Oportunidade + campo `checkout_status_prd` (nunca `estagio_jornada` = `pagamento`) |
| Etapa "Perdido - preço" | Etapa de tipo `perdido` + motivo na aba `motivos_perda` (`preco_fora_orcamento`) |
| Pipeline por lançamento / campanha / Black Friday | Modelo Híbrido: Contato + `campanha_ativa` + `estagio_lancamento` + tag `campaign_prd_<sigla>*` |
| Pipeline por vendedor | 1 pipeline por processo + responsável da Oportunidade (pessoa da aba `times`) |
| Tag de estado (`cliente_ativo`, `inadimplente`, `pix_gerado`) | Campo de lista fechada (`status_cliente_prd`, `checkout_status_prd`) |
| Tag de perfil/VIP (`nicho_saude`, `vip`) | Campo personalizado do Contato + Segmento |
| Tag de origem/UTM (`meta_ads`, `origem_google`) | Campos nativos de origem e UTM do Contato e da Oportunidade |
| Tag de opt-out (`optout`, `nao-perturbar`) | Privacidade do contato, nunca etiqueta (na importação, entra pela coluna `opt_out` da planilha de contatos) |
| Tag disparadora interna entre fluxos | Ação nativa `automation.continue_flow` + `automation.cancel_related_runs` |
| IDs de cola (`manychat_id`, `crm_id`) | Descartar (contato, conversa e Oportunidade já vivem no mesmo banco); guardar só `external_id` para migração |
