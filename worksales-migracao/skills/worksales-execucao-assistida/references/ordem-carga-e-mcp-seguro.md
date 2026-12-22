# Ordem de Carga e Mapa Seguro de MCP (v1.0)

## Sequência rígida de execução
1. Backup do destino + provar automações desligadas (`list_automations`).
2. Estrutura: usuários/times -> pastas e pipelines -> etapas (`journey_stage` crescente, sem `pagamento`) -> motivos de perda -> campos Contato e Card -> tags.
3. Releitura de prova pelo MCP (`crm_pipeline_read`, `crm_pipeline_setup_read`, `crm_account_catalog_read`, `field_catalog_context`).
4. Times, canais e modelos de mensagem prontos.
5. **Daqui em diante, quem importa é o cliente, na tela de importação (menu Importações).** Teste pequeno (1 contato + 1 Card completo).
6. Piloto de 50 a 200 registros com casos de borda.
7. Restante em lotes: Contatos -> Opt-outs (privacidade nativa) -> Cards -> Tarefas futuras -> Histórico/Mensagens.
8. Delta da virada.

## Ferramentas de estrutura (todas devolvem prévia + `approval_id`)
- `crm_pipeline_folder_save`, `crm_pipeline_structure_save`, `crm_pipeline_stages_propose`
- `crm_loss_reason_create` (só dono/admin)
- `crm_custom_field_create` (`entity_type: "contact"` ou `"deal"`), `crm_custom_field_save`
- `crm_distribution_pipeline_save`, `crm_distribution_team_rules_save`
- Confirmação: `worksales_confirmar` (somente após ok explícito do usuário).

## Dados em lote: importação feita pelo cliente
- O cliente (Dono ou Admin) sobe as planilhas no módulo de importação da WorkSales: contatos, cards, mensagens, campos e tags.
- O assistente só **lê** o andamento: `crm_import_read` (lista das importações, erros e avisos por linha).
- **Não usar** `crm_import_contacts_start` nem escrita do painel `crm_import`. A ferramenta existe, mas recebe as linhas pela conversa (até 1.000 por chamada) e não substitui a tela: a decisão é que os dados entrem pelo módulo, pelas mãos do cliente.

## Bloqueios de segurança
- Jamais passar `command` de escrita para `worksales_painel_consultar` em `tag_organization`, `tag_categories`, `tag_naming`, `form_themes` ou `form_folders`.
- Jamais usar `remove_unlisted: true` sem autorização explícita.
