# Regras de Deduplicação e Layouts de Carga (v1.0)

## Normalização de identidade (Brasil)
- **Telefone (E.164):**
  1. Tirar tudo que não é dígito, lembrando se o original começava com `+` ou `00`.
  2. DDI de outro país (começa com `+` ou `00` e não é 55): estrangeiro, mantém o DDI como veio.
  3. `+55` só quando o tamanho bate com número brasileiro: 10 ou 11 dígitos (DDD + número) ou 12 ou 13 já com o 55.
  4. Sem DDD (8 ou 9 dígitos) ou tamanho que não bate: não adivinhar; vai para `2_importacao_worksales/conferencia/conflitos.csv` com motivo `sem_ddd` ou `tamanho_invalido`.
  5. **9º dígito só para celular:** depois do DDD, 8 dígitos começando com 6 a 9 é celular antigo e ganha o 9; começando com 2 a 5 é fixo e fica com 8 dígitos.
  6. Contar e mostrar: normalizados, estrangeiros, enviados para conflitos e descartados, por motivo.
- **Dedup:** celular com e sem o 9º dígito é o mesmo quando DDD e os 8 dígitos finais batem. Chave principal: telefone normalizado; segunda: e-mail.
- **E-mail:** `trim()` + minúsculas.
- **Chave externa:** preservar `external_id` original em todo contato, oportunidade e conversa para rastreabilidade e rollback.

## Regra de sobrevivência
0. **Consentimento primeiro:** se qualquer cadastro do grupo de duplicados tem opt-out, o sobrevivente fica com opt-out.
1. Registro com compra confirmada ou contrato ativo ganha.
2. Em empate, registro com mais campos preenchidos ganha.
3. Em empate, registro atualizado mais recentemente ganha.
4. Conflito de significado (ex.: donos diferentes em oportunidades abertas) vai para `2_importacao_worksales/conferencia/conflitos.csv` com decisão humana.

**Motivo de perda:** o modelo de oportunidades não tem coluna de motivo de perda. Siga a escolha do cliente anotada no de/para (só no arquivo exportado, ou um campo de lista na oportunidade); nunca crie esse campo sem o ok dele.

**Mapa de merge:** cada perdedor vira uma linha em `2_importacao_worksales/conferencia/mapa_merge.csv` (`external_id_perdedor;external_id_sobrevivente;chave;motivo`). Antes de dividir em partes, troque o `contact_external_id` dos arquivos 04 e 05 pelo id do sobrevivente e confira que nenhuma linha aponta para um perdedor.

**Opt-out:** entra pela coluna `opt_out` do modelo de contatos (`1` = não contatar; vazio ou `0` não muda nada, e o arquivo nunca reativa ninguém). Todo cadastro da lista vai com `opt_out = 1`, e também os outros cadastros com o mesmo telefone ou o mesmo e-mail, mesmo quando não viram um só (diga ao cliente quantos foram marcados a mais). A lista completa fica também em `2_importacao_worksales/conferencia/consentimento.csv`, inclusive quem fica fora da carga. Nunca vira etiqueta comum.

## Modelos oficiais da tela de importação [FATO]
Os modelos ficam em `assets/modelos-importacao/` desta skill. **Gere sempre com o cabeçalho exato do modelo, na mesma ordem.** Não invente colunas nem renomeie.

| Arquivo | Tipo na tela | Colunas (nesta ordem) |
| --- | --- | --- |
| `modelo-fields.csv` | Campos personalizados | `nome;entidade;tipo;opcoes;grupo;pipelines;etapas;obrigatorio_em` |
| `modelo-tags.csv` | Tags | `nome;pasta;cor` |
| `modelo-contacts.csv` | Contatos | `external_id;full_name;email;phone_e164;company;owner_email;created_at;tags;opt_out` |
| `modelo-deals.csv` | Oportunidades | `source_pipeline;source_stage;status;owner_source;external_id;contact_external_id;contact_phone;title;amount;currency;created_at;closed_at` |
| `modelo-messages.csv` | Conversas | `external_id;contact_external_id;contact_phone;conversation_external_id;deal_external_id;body;direction;sent_at;sender_name` |

Contatos, oportunidades e conversas também podem sair em JSON (`modelo-contacts.json`, `modelo-deals.json` e `modelo-messages.json`), quando a importação da conta aceitar: regras em `references/formato-json.md`. O resto desta página vale para os dois formatos, salvo o que é só de planilha (separador, aspas, aba Importar, coluna extra e Mapeamento).

**Regras do sistema de origem:** ao montar as planilhas, aplique as regras do sistema antigo em `worksales-migracao-setup/references/origem-por-chave.md`. Na Front: `BLOCKED` vira `opt_out` = `1`, `company` vazio, `currency` = `BRL`, `closed_at` aproximado pela última alteração do card fechado, o primeiro contato do card é o principal e as UTMs vão para os campos de origem que o cliente aprovou no de/para.

**Formato do arquivo**
- CSV em UTF-8, separador **ponto e vírgula** (`;`), todos os valores entre aspas duplas, uma linha de cabeçalho. Vazio é `""`.
- Se entregar em Excel (.xlsx), os dados vão numa aba chamada **Importar**; só essa aba é selecionada na tela.
- Datas em texto ISO com fuso: `2026-01-01T10:00:00-03:00`.
- Telefone em `phone_e164`: `+55` + DDD + número (ex.: `+5511987654321`).
- Valores: `amount` com ponto decimal (`1500.00`), `currency` = `BRL`. `status` = `open`, `won` ou `lost`. Oportunidade sem valor na origem (ou valor zero) vai com `amount` vazio, nunca com um valor inventado ou médio; conta inteira sem valor (sistema antigo que não tinha o recurso) também segue, com `amount` vazio e um aviso de uma linha ao cliente.
- `source_pipeline` e `source_stage` usam o **nome exato** do pipeline e da etapa já criados na WorkSales.
- Em campos, `entidade` = `contato` ou `oportunidade`; listas em `opcoes`, `pipelines`, `etapas` e `obrigatorio_em` separadas por `; ` dentro da mesma célula.
- **Identidade:** mantenha os mesmos `external_id` da origem em todas as planilhas relacionadas. É o que liga a oportunidade e a conversa ao contato certo.
- Campo personalizado sem coluna no modelo: acrescente uma coluna com o nome do campo no fim do arquivo e avise o cliente que ela é ligada ao campo no passo **Mapeamento** da tela. O campo precisa existir na WorkSales **antes** da subida: a importação recusa campo que não encontra. Confira no teste pequeno antes do piloto que o valor apareceu no campo (coluna que a tela não liga a nada pode ser ignorada sem aviso). A coluna extra vale **só para campo personalizado**.
- **Nome obrigatório:** `full_name` não pode ficar vazio. Contato com e-mail ou telefone mas sem nome: proponha usar o e-mail (ou o telefone) como nome, com o ok do cliente.
- **Contato sem telefone e sem e-mail:** não há como falar com ele, e quase sempre também não tem nome. Conte logo (quantos, e quantos também sem nome) e proponha deixar de fora, sem decidir sozinho; a lista fica só com os códigos em `2_importacao_worksales/conferencia/contatos_fora.csv`. Quem está na lista de opt-out continua no `consentimento.csv`.
- **Etiquetas ficam só no contato na WorkSales.** As etiquetas das oportunidades vão para a coluna `tags` do contato dono delas, já com o nome padronizado e sem repetir as que ele tem (no sistema antigo era comum a mesma etiqueta estar no contato e no card). Etiqueta de oportunidade de pipeline que fica de fora também é da pessoa: pergunte se entra.
- Motivo de perda: o modelo de oportunidades não tem coluna para ele. Não prometa que entra nem diga que você vai confirmar: diga ao cliente que isso ainda está em aberto e que ele pode perguntar ao time WorkSales.
- Linhas repetidas pelo mesmo e-mail ou telefone dentro do mesmo arquivo são puladas. Deduplique antes.

**Nome, pasta e divisão dos arquivos**
- Tudo em `2_importacao_worksales/`, numerado na ordem de subida: `01_campos.csv`, `02_tags.csv`, `03_contatos_parteNN.csv`, `04_oportunidades_parteNN.csv`, `05_conversas_parteNN.csv`, `06_delta_<tipo>.csv`. Teste pequeno: `00_teste_<tipo>.csv`. Piloto: `piloto_<tipo>.csv`.
- **Teste e piloto saem das partes finais:** gere o teste e o piloto primeiro e depois as partes **sem os `external_id` já usados neles**, para nada subir duas vezes. Registre isso na aba `importacoes`.
- **Corte no que vier primeiro: 19.000 linhas ou 9,5 MB**, medido no arquivo final (com aspas e cabeçalho). Nunca mais de 19.950 linhas nem 10 MB (o limite da tela é 20 mil linhas e 10 MB). Ao cliente, fale sempre em partes de até 19 mil linhas, nunca "20 mil por arquivo". Mesmo cabeçalho em todas as partes. Divida contatos e oportunidades na mesma ordem (por data de criação), para cada oportunidade entrar depois do contato dela. Anote o `tamanho_mb` de cada parte na aba `importacoes`.
- **Avise o volume:** diga ao cliente quantas subidas são no total. Se o histórico de conversas for gigante, ofereça deixar as conversas antigas fora da WorkSales, guardadas no backup.
- Onde subir: WorkSales, **Contatos › Importações**, um arquivo por vez, na ordem dos números. Cada arquivo vira uma linha na aba `importacoes` da `controle_migracao.xlsx`.
- **Contatos com arquivo 04:** se existe arquivo de oportunidades, os contatos sobem **sempre** como **Só contatos**; senão cada contato vira uma oportunidade e elas ficam em dobro.

**Ordem única:** 01 campos → 02 tags → 03 contatos → 04 oportunidades → 05 conversas → 06 delta. Campos e tags entram por um caminho só: pela ferramenta na montagem (Etapa 4) **ou** pelos arquivos 01 e 02 na tela, nunca os dois. Empresas e tarefas não têm modelo de importação e não são lote: tarefas futuras entram depois, como próxima tarefa da oportunidade.

**Delta da virada (`06_delta_<tipo>.csv`)**
- Momento: no Dia D, depois do go assinado. O cliente congela a origem (ninguém cria nem edita mais nada lá) e anota a hora; esse é o corte final.
- O delta é tudo com `updated_at` entre a exportação principal e o congelamento, não só o que foi criado: registros novos, registros já importados que mudaram e opt-outs novos.
- Passa pelas mesmas regras (telefone, dedup com o `mapa_merge.csv`, consentimento). Registros novos vão em `06_delta_contatos.csv`, `06_delta_oportunidades.csv` e `06_delta_conversas.csv`, na mesma ordem. Opt-outs novos entram no `consentimento.csv`, com a mesma regra acima.
- Registros já importados que mudaram: como a tela trata um `external_id` repetido (atualiza, ignora ou duplica) está (a confirmar com o time WorkSales). Teste com uma linha antes; se a tela não atualizar, liste os ids em `2_importacao_worksales/conferencia/delta_alterados.csv` para o cliente ajustar na tela.
- Cada arquivo de delta vira uma linha na aba `importacoes` e tem reconciliação própria na aba `reconciliacao` (objeto "delta").
