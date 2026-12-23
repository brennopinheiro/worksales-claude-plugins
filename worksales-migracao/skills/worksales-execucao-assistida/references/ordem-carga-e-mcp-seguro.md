# Ordem de Carga e Mapa Seguro de MCP (v1.0)

## Sequência rígida de execução
1. Provar automações desligadas (`list_automations`). Se a conta já tiver dados, backup do destino em `2_importacao_worksales/conferencia/backup_destino/`; em `4_registros/` só contagens.
2. Estrutura: usuários/times -> pastas e pipelines -> etapas (`journey_stage` crescente, sem `pagamento`) -> motivos de perda -> campos Contato e Oportunidade -> tags. Campos e tags por **um** caminho só: pela ferramenta aqui **ou** pelos arquivos 01 e 02 na tela, nunca os dois.
3. Releitura de prova pelo MCP (`crm_pipeline_read`, `crm_pipeline_setup_read`, `crm_account_catalog_read`, `field_catalog_context`).
4. Times, canais e modelos de mensagem prontos.
5. **Daqui em diante, quem importa é o cliente, na tela de importação (Contatos › Importações).** Teste pequeno (1 contato + 1 oportunidade completa).
6. Piloto de 50 a 200 registros com casos de borda. Teste e piloto já saíram das partes finais.
7. Restante em lotes, na ordem única: 01 campos -> 02 tags -> 03 contatos (sempre **Só contatos** quando há arquivo 04) -> 04 oportunidades -> 05 conversas. Sem Empresas nem Tarefas como lote. Opt-outs não são lote à parte: entram na planilha de contatos, coluna `opt_out` = 1 (a lista completa fica também em `2_importacao_worksales/conferencia/consentimento.csv`).
8. Carga completa conferida (totais do `crm_import_read` × aba `importacoes`).
9. No Dia D, depois do go: congelar a origem e subir o delta (`06_delta_<tipo>.csv`).

## Ferramentas de estrutura (todas devolvem prévia + `approval_id`)
- `crm_pipeline_folder_save`, `crm_pipeline_structure_save`, `crm_pipeline_stages_propose`
- `crm_loss_reason_create` (só dono/admin)
- `crm_custom_field_create` (`entity_type: "contact"` ou `"deal"`), `crm_custom_field_save`
- `crm_distribution_pipeline_save`, `crm_distribution_team_rules_save`
- Confirmação: `worksales_confirmar` (somente após ok explícito do usuário).

## Dados em lote: importação feita pelo cliente
- O cliente (Dono ou Admin) sobe as planilhas no módulo de importação da WorkSales: campos, tags, contatos, oportunidades e conversas.
- O assistente só **lê** o andamento: `crm_import_read` (lista das importações, erros e avisos por linha).
- **Não usar** `crm_import_contacts_start`, escrita do painel `crm_import` nem `crm_contact_privacy` em lote. `crm_import_contacts_start` existe, mas recebe as linhas pela conversa (até 1.000 por chamada) e não substitui a tela: a decisão é que os dados entrem pelo módulo, pelas mãos do cliente.

## Bloqueios de segurança
- Jamais passar `command` de escrita para `worksales_painel_consultar` em `tag_organization`, `tag_categories`, `tag_naming`, `form_themes` ou `form_folders`.
- Jamais usar `remove_unlisted: true` sem autorização explícita.
