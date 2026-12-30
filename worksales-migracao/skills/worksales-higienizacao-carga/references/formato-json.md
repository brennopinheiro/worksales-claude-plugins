# Importação em JSON (contatos, oportunidades e conversas)

A planilha continua valendo. O JSON é um segundo formato para contatos, oportunidades e conversas, e só se usa quando a importação da conta do cliente aceitar arquivo JSON. Se não souber, gere a planilha e pergunte ao cliente se a tela de importação dele aceita JSON (ou peça para ele confirmar com o time WorkSales). Nunca gere só JSON sem essa confirmação. Campos e tags continuam em planilha (`01_campos.csv`, `02_tags.csv`).

O que o JSON leva e a planilha não: **notas internas** (com data e autor), **Instagram** e **campos personalizados pelo nome**, sem passo de Mapeamento. Ofereça ao cliente levar as notas do sistema antigo quando escolher o JSON.

## Modelos

Ficam em `assets/modelos-importacao/`: `modelo-contacts.json`, `modelo-deals.json` e `modelo-messages.json`. O arquivo é uma lista de objetos:

- **O primeiro objeto é `_instrucoes` e é ignorado na subida.** Ele explica cada chave e, no modelo que a WorkSales gera para uma conta, lista o que já existe nela: `tags_existentes`, `campos_existentes` (nome, `de` contato ou oportunidade, tipo) e, nas oportunidades, `pipelines` com as `stages`. Gere sempre os arquivos com esse primeiro objeto (copie o do modelo da conta, ou monte um com as pipelines, etapas e campos da estrutura criada): sem ele, o primeiro contato do arquivo seria tratado como instrução e ficaria de fora.
- Cada objeto seguinte é um registro. Chave que não usar: apague ou deixe vazia.

**Contatos:** `external_id`, `full_name` (obrigatório), `email`, `phone_e164`, `instagram` (usuário `@perfil` ou link; vazio não muda nada), `company`, `owner_email`, `created_at`, `tags` (lista de nomes; tag que não existe é criada), `opt_out` (`1` = não contatar; `0` ou vazio não muda nada), `internal_note`, `campos_personalizados`.

**Oportunidades:** `source_pipeline`, `source_stage`, `status` (`open`, `won` ou `lost`), `owner_source` (e-mail do dono, o mesmo do `owner_email`), `external_id`, `contact_external_id` (o `external_id` do contato) ou `contact_phone`, `title`, `amount` (`1500.00`), `currency` (`BRL`), `created_at`, `closed_at`, `tags` (vão para o contato: oportunidade não tem tag própria), `internal_note`, `campos_personalizados`.

**Conversas:** cada objeto é uma mensagem de texto: `external_id` (obrigatório e único), `contact_external_id` (o `external_id` do contato) ou, sem ele, `contact_phone` com +DDI, `conversation_external_id` (obrigatório: mensagens com o mesmo valor ficam na mesma conversa), `deal_external_id` (opcional), `body` (obrigatório), `direction` (`inbound` recebida ou `outbound` enviada, obrigatório), `sent_at` (data e hora com fuso, como `2026-01-01T10:00:00-03:00`, obrigatório) e `sender_name` (opcional). Anexos não são transferidos: mensagem só de anexo, sem texto, fica de fora (conte e avise o cliente). O canal é escolhido na tela, na hora da subida. Os contatos precisam estar importados antes.

Para gerar as partes a partir das mensagens exportadas do sistema antigo (`atividades.csv`), use `scripts/conversas_json.py` desta skill: ele troca o contato perdedor pelo sobrevivente do `mapa_merge.csv`, deixa de fora mensagem só de anexo e de contato que não está nos arquivos de contatos, põe o fuso de Brasília e corta nas partes.

**Troca de telefone não acontece nas conversas.** O `contact_phone` só localiza o contato e não altera o cadastro. Para trocar o número de alguém, importe de novo Contatos com o mesmo `external_id` e o `phone_e164` novo, escolhendo na tela atualizar os contatos que já existem; depois suba as conversas.

**Notas (`internal_note`):** lista de `{texto, data_criacao, autor}`. Só o texto é obrigatório. `data_criacao` em `AAAA-MM-DD` (pode ter hora); vazio = data da importação. `autor` = e-mail de alguém do time; vazio = sem autor; se não for do time, o nome fica escrito no fim da nota. Nota só com espaços ou quebras de linha não entra.

**Campos personalizados (`campos_personalizados`):** objeto `{"nome do campo": "valor"}`, com o nome exato do campo na WorkSales. O campo precisa existir antes da subida. Nas oportunidades, o objeto aceita campo de contato e de oportunidade (o modelo diz de qual é cada um em `campos_existentes`). Campo de lista recebe o texto da opção, igual ao da WorkSales.

As mesmas regras da planilha valem para o resto: telefone E.164, datas ISO com fuso, dedup antes, opt-out em todos os cadastros da mesma pessoa, etiquetas só no contato e sem repetir, nome obrigatório (sem nome, o e-mail ou o telefone, com o ok do cliente), motivo de perda sem chave no modelo (não prometa que entra).

## Arquivos, partes e ordem

- Mesmos nomes e mesma ordem, com `.json`: `00_teste_contatos.json`, `00_teste_oportunidades.json`, `piloto_contatos.json`, `piloto_oportunidades.json`, `03_contatos_parteNN.json`, `04_oportunidades_parteNN.json`, `05_conversas_parteNN.json`. Contatos sempre antes das oportunidades e das conversas.
- Teste e piloto saem das partes finais, como na planilha.
- Partes: o mesmo corte da planilha, **19.000 registros ou 9,5 MB**, no que vier primeiro, medido no arquivo final (o `_instrucoes` não conta como registro). Se o modelo da conta disser outro limite, vale o do modelo.
- Grave um registro por linha (`[`, um objeto JSON por linha separado por vírgula, `]`), em UTF-8. Fica pequeno e dá para medir o tamanho na hora de cortar.
- Cada arquivo vira uma linha na aba `importacoes`, com o formato (`json`) na observação.

## Conferir antes de entregar

Rode `scripts/conferir_json.py` desta skill em todos os arquivos juntos (contatos primeiro), por exemplo:

`python3 scripts/conferir_json.py 2_importacao_worksales/03_contatos_parte*.json 2_importacao_worksales/04_oportunidades_parte*.json 2_importacao_worksales/05_conversas_parte*.json`

Ele confere: JSON válido com `_instrucoes` primeiro, `external_id` presente e sem repetir, nome em todo contato, telefone E.164, `opt_out` 0 ou 1, datas no formato, notas com texto, campo personalizado que não está em `campos_existentes`, etapa que não está nas `pipelines`, `status`, `amount`, mensagem sem conversa, sem texto, sem direção válida ou sem data e hora com fuso, conversa com mais de um contato, oportunidade ou mensagem sem contato ou com contato que não está nos arquivos de contatos, e partes acima de 19.000 registros ou 9,5 MB. Mostra só contagens e códigos. Corrija todo ERRO antes de entregar. A conferência pela ferramenta de prévia da importação ainda não lê notas nem campos personalizados do JSON: conte só com este script e com o teste pequeno.
