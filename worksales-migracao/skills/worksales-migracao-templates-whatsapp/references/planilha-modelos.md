# Planilha de modelos (v1.0)

Onde fica: aba `modelos_whatsapp` da `controle_migracao.xlsx`, uma linha por modelo. É o registro da migração: o assistente cria, o cliente decide, e a cada passo a mesma linha é atualizada. Mostre ao cliente um resumo (quantos ficam, quantos copiados, quantos aprovados), não a planilha inteira.

## Colunas

**Origem** (preenchida pela leitura: `meta_modelos` e `meta_contas`, ou sistema antigo ou texto copiado pelo cliente)
`origem_business_id`, `origem_business_nome`, `origem_conta_whatsapp_id`, `origem_numero`, `modelo_id`, `nome`, `idioma`, `categoria` (MARKETING, UTILITY = utilidade, AUTHENTICATION = autenticação), `status`, `qualidade` (GREEN, YELLOW, RED, UNKNOWN), `motivo_rejeicao`, `texto`, `variaveis`, `botoes`, `elegivel_para_copia` (sim/não).

**Decisão** (o cliente)
`decisao` (migra, recria, descarta), `motivo_decisao`, `usado_em` (automações, cadências, campanhas), `aprovado_por`, `aprovado_em`.

**Destino**
`destino_business_id`, `destino_conta_whatsapp_id`, `destino_numero`, `mesmo_business` (sim = Cenário B; não = Cenário C), `como_foi` (cópia da Meta, rascunho na WorkSales, já existia), `destino_modelo_id`, `destino_status`, `falha_motivo`, `falha_o_que_fazer`, `atualizado_em`.

## Como preencher

1. Ler `meta_contas` e anotar origem e destino. Se a conta de destino for a mesma da origem, é Cenário A: só conferir.
2. Ler `meta_modelos` da origem: uma linha por modelo.
3. O cliente decide cada linha. Sugira descartar duplicados, campanhas encerradas e rejeitados sem uso.
4. Cenário B: copiar os elegíveis com `migra` e gravar os IDs novos e as falhas. Cenário C, falhas que o cliente prefere recriar e não elegíveis com `migra`: rascunho na WorkSales.
5. Reler `meta_modelos` do destino e a lista de modelos da WorkSales até `destino_status` = aprovado em tudo que é usado.
