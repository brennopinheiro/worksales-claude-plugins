# Cenários A, B e C de Migração de Templates WhatsApp (v1.1)

Quem executa cada passo é o cliente, com o assistente guiando. Tudo é registrado em `planilha-modelos.md`.

## Regra de ouro [FATO]

- `automation_publish` bloqueia automações com template não aprovado pela Meta.
- `campaign_whatsapp_draft_save` exige template `approved`.
- `whatsapp_template_draft_create` cria apenas **rascunho** no editor oficial; revisão e envio à Meta são feitos pelo cliente na tela do canal.

## Cenário A: Mesma conta de mensagens

1. Confirmar com `meta_contas` (ou com o cliente) que a conta de WhatsApp conectada à WorkSales é a mesma que guarda os modelos.
2. Conferir via `whatsapp_template_catalog_read`; recriar via `whatsapp_template_draft_create` apenas ausentes ou rejeitados.

## Cenário B: Duas contas de WhatsApp no mesmo Meta Business

Exige a chave da Meta no plugin (`chave-da-meta.md`), com o usuário do sistema ligado às duas contas.

**Explique ao cliente antes:** "A Meta faz cópias dos seus modelos aprovados na conta nova. Os originais continuam onde estão. As cópias ganham IDs novos, podem passar por nova checagem de categoria e começam com qualidade em avaliação. Só são copiados os aprovados sem alerta de qualidade; os outros, se ainda fizerem falta, viram rascunho."

1. Conferir no destino o limite de modelos e a forma de pagamento (sem ela, a conta não envia modelos).
2. Prévia: `meta_modelos_copiar` sem `confirmar` mostra o que vai e o que não entra. Mostre ao cliente em palavras simples e espere o sim.
3. Cópia: `meta_modelos_copiar` com `confirmar: true`. Mais de 500 modelos: um pedido por bloco (`pagina` 0, 1...). Se demorar e der erro de tempo, reduza `quantidade`.
4. Falhas: cada uma vem com motivo e o que fazer. "Incorrect category": acertar a categoria. "Formatting error - dangling parameter": variável solta no começo ou no fim do texto. O cliente escolhe corrigir e copiar de novo só esses (`modelo_ids`) ou recriar como rascunho na WorkSales.
5. Gravar IDs novos e falhas na planilha. Acompanhar a rechecagem de categoria (rejeitado) e a qualidade "em avaliação" nas primeiras 24h.
6. Automações e disparos que usavam o modelo antigo passam a usar o novo, só depois de aprovado. Só fica travada a automação ou campanha cujo modelo ainda não foi aprovado.

## Cenário C: Troca de Meta Business ou limpeza de legado

A cópia da Meta não funciona entre empresas diferentes: os modelos são recriados e passam por nova aprovação. Se houver chave da Meta, ela é criada só no Meta Business de **origem** e só para **ler**; o destino é conferido pela lista de modelos da WorkSales (`whatsapp_template_catalog_read`) depois que a frente A conectar a conta (`data_conexao_worksales` na aba `canais`).

1. Guardar o catálogo antigo antes de perder acesso (`ler-modelos-antigos.md`).
2. Descartar duplicados, campanhas encerradas e rejeitados antigos.
3. **Como corrigir um rejeitado** antes de recriar:
   - variável solta no começo ou no fim do texto: ponha uma palavra antes ou depois de `{{1}}`;
   - cada variável com um exemplo realista e numeração em sequência, sem pular nem repetir;
   - categoria certa (marketing = promoção; utilidade = lembrete, confirmação, cobrança do que já foi combinado; autenticação = código); grave `categoria_anterior` e `categoria_correta`;
   - botões dentro do limite da Meta, com texto curto e links que funcionam; opção de parar de receber nos de marketing.
4. Subir rascunhos via `whatsapp_template_draft_create` (1 por modelo, com prévia e sim do cliente). O cliente envia cada um para a Meta pela WorkSales (onde fica essa opção: a confirmar com o time WorkSales).
