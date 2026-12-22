# Anti-Padrões e Regras de Transformação (v1.0)

## Colunas obrigatórias da aba `de_para` da `controle_migracao.xlsx`
`objeto_antigo;tipo_antigo;volume;decisao;objeto_novo;tipo_novo;regra_transformacao;exemplo;dono_aprovador;status;status_existencia;substituto_hoje`

## Transformações padrão obrigatórias
| Origem (anti-padrão) | Destino correto na WorkSales |
|---|---|
| Coluna "No-show" / "Reagendou" | Mantém na coluna anterior + tarefa de remarcação + campo `qtd_no_shows` no Card |
| Coluna "Follow-up" / "Aguardando" | Tarefa com data/hora e SLA (nunca coluna de espera) |
| Coluna "MQL" / "SQL" / "Cliente" | Mapeamento `journey_stage` nas 3 camadas (nunca nome de coluna) |
| Coluna "Em pagamento" como lifecycle | Etapa operacional do Card + campo `checkout_status_prd` (nunca `journey_stage: pagamento`) |
| Coluna "Perdido - preço" | Status `lost` + motivo de perda em lista fechada (`preço`) |
| Pipeline por lançamento / campanha / Black Friday | Modelo Híbrido: Contato + `campanha_ativa` + `estagio_lancamento` + tag `campaign_prd_<sigla>*` |
| Pipeline por vendedor | 1 pipeline por processo + campo `owner` (responsável) |
| Tag de estado (`cliente_ativo`, `inadimplente`, `pix_gerado`) | Campo de lista fechada (`status_cliente_prd`, `checkout_status_prd`) |
| Tag de perfil/VIP (`nicho_saude`, `vip`) | Campo personalizado do Contato + Segmento |
| Tag de origem/UTM (`meta_ads`, `origem_google`) | Campos nativos de origem e UTM do Contato e do Card |
| Tag de opt-out (`optout`, `nao-perturbar`) | Privacidade nativa `crm_contact_privacy` |
| Tag disparadora interna entre fluxos | Ação nativa `automation.continue_flow` + `automation.cancel_related_runs` |
| IDs de cola (`manychat_id`, `crm_id`) | Descartar (contato, conversa e Card já vivem no mesmo banco); guardar só `external_id` para migração |
