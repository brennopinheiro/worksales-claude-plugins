# Regras de Deduplicação e Layouts de Carga (v1.0)

## Normalização de identidade (Brasil)
- **Telefone:** E.164 (`+55` + DDD 2 dígitos + 9 dígitos para celular). Unificar variantes com e sem o 9º dígito antes de deduplicar para não criar 2 contatos da mesma pessoa.
- **E-mail:** `trim()` + minúsculas.
- **Chave externa:** preservar `external_id` original em todo contato, Card e conversa para rastreabilidade e rollback.

## Regra de sobrevivência de campo
1. Registro com compra confirmada ou contrato ativo ganha.
2. Em empate, registro com mais campos preenchidos ganha.
3. Em empate, registro atualizado mais recentemente ganha.
4. Conflito de significado (ex.: donos diferentes em Cards ativos) vai para `2_importacao_worksales/conferencia/conflitos.csv` com decisão humana.

## Modelos oficiais da tela de importação [FATO]
Os modelos ficam em `assets/modelos-importacao/` desta skill. **Gere sempre com o cabeçalho exato do modelo, na mesma ordem.** Não invente colunas nem renomeie.

| Arquivo | Tipo na tela | Colunas (nesta ordem) |
| --- | --- | --- |
| `modelo-fields.csv` | Campos personalizados | `nome;entidade;tipo;opcoes;grupo;pipelines;etapas;obrigatorio_em` |
| `modelo-tags.csv` | Tags | `nome;pasta;cor` |
| `modelo-contacts.csv` | Contatos | `external_id;full_name;email;phone_e164;company;owner_email;created_at;tags` |
| `modelo-deals.csv` | Oportunidades | `source_pipeline;source_stage;status;owner_source;external_id;contact_external_id;contact_phone;title;amount;currency;created_at;closed_at` |
| `modelo-messages.csv` | Conversas | `external_id;contact_external_id;contact_phone;conversation_external_id;deal_external_id;body;direction;sent_at;sender_name` |

**Formato do arquivo**
- CSV em UTF-8, separador **ponto e vírgula** (`;`), todos os valores entre aspas duplas, uma linha de cabeçalho. Vazio é `""`.
- Se entregar em Excel (.xlsx), os dados vão numa aba chamada **Importar**; só essa aba é selecionada na tela.
- Datas em texto ISO com fuso: `2026-01-01T10:00:00-03:00`.
- Telefone em `phone_e164`: `+55` + DDD + número (ex.: `+5511987654321`).
- Valores: `amount` com ponto decimal (`1500.00`), `currency` = `BRL`. `status` = `open`, `won` ou `lost`.
- `source_pipeline` e `source_stage` usam o **nome exato** do pipeline e da etapa já criados na WorkSales.
- Em campos, `entidade` = `contato` ou `oportunidade`; listas em `opcoes`, `pipelines`, `etapas` e `obrigatorio_em` separadas por `; ` dentro da mesma célula.
- **Identidade:** mantenha os mesmos `external_id` da origem em todas as planilhas relacionadas. É o que liga a oportunidade e a conversa ao contato certo.
- Campo personalizado sem coluna no modelo: acrescente uma coluna com o nome do campo no fim do arquivo e avise o cliente que ela é ligada ao campo no passo **Mapeamento** da tela. Confira no teste pequeno antes do piloto.
- Linhas repetidas pelo mesmo e-mail ou telefone dentro do mesmo arquivo são puladas. Deduplique antes.

**Nome, pasta e divisão dos arquivos**
- Tudo em `2_importacao_worksales/`, numerado na ordem de subida: `01_campos.csv`, `02_tags.csv`, `03_contatos_parte01.csv`, `04_oportunidades_parte01.csv`, `05_conversas_parte01.csv`. Teste pequeno: `00_teste_<tipo>.csv`. Piloto: `piloto_<tipo>.csv`.
- **Partes de 19 mil linhas e até 10 MB por arquivo** (sem contar o cabeçalho; nunca mais de 19.950 linhas). O limite da tela de importação da WorkSales é 20 mil linhas e 10 MB; os 19 mil são margem de segurança, com o mesmo cabeçalho em todas as partes. Confira o tamanho de cada parte: se passar de 10 MB ou a tela recusar, refaça em partes menores. Divida contatos e oportunidades na mesma ordem (por data de criação), para cada oportunidade entrar depois do contato dela.
- Onde subir: WorkSales, **Contatos › Importações**, um arquivo por vez, na ordem dos números. Cada arquivo vira uma linha na aba `importacoes` da `controle_migracao.xlsx`.

**Ordem:** Campos personalizados e Tags (se forem importados pela tela) → Contatos → Oportunidades → Conversas. Tarefas futuras não têm modelo de importação: entram depois, pela estrutura de tarefas, ou viram próxima tarefa do card.
