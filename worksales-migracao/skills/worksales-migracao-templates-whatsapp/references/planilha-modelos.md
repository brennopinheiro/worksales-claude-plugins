# Planilha de modelos (v1.0)

Onde fica: aba `modelos_whatsapp` da `controle_migracao.xlsx`, uma linha por modelo. É o registro da migração: o assistente cria, o cliente decide, e a cada passo a mesma linha é atualizada. Mostre ao cliente um resumo (quantos ficam, quantos copiados, quantos aprovados), não a planilha inteira.

## Colunas

**Origem** (preenchida pela leitura: `meta_modelos` e `meta_contas`, ou sistema antigo ou texto copiado pelo cliente)
`origem_business_id`, `origem_business_nome`, `origem_conta_whatsapp_id`, `origem_numero`, `modelo_id`, `nome`, `idioma`, `categoria` (marketing, utilidade, autenticação), `categoria_anterior` e `categoria_correta` (quando a Meta trocou a categoria ou o motivo de rejeição aponta categoria errada), `status`, `qualidade` (verde, amarela, vermelha, em avaliação), `motivo_rejeicao`, `texto`, `variaveis`, `botoes`, `elegivel_para_copia` (sim/não). Grave sempre em português; a leitura da Meta vem em inglês (MARKETING, UTILITY, AUTHENTICATION; GREEN, YELLOW, RED, UNKNOWN) e nunca é mostrada assim ao cliente.

**Decisão** (o cliente)
`cenario` (A, B ou C), `decisao` (migra, recria, descarta), `motivo_decisao`, `usado_em` (automações, cadências, campanhas; é por ela que se trava só a campanha ou automação que usa um modelo ainda não aprovado), `aprovado_por`, `aprovado_em`.

**Destino**
`destino_business_id`, `destino_conta_whatsapp_id`, `destino_numero`, `mesmo_business` (sim = Cenário B; não = Cenário C), `como_foi` (cópia da Meta, rascunho na WorkSales, já existia), `destino_modelo_id`, `destino_status`, `falha_motivo`, `falha_o_que_fazer`, `atualizado_em`.

## Como preencher

1. Ler a aba `canais` (`business_destino`, `conta_whatsapp_destino`, `data_conexao_worksales`, preenchidos pela frente A) e `meta_contas`, e anotar origem e destino. Se a conta de destino for a mesma da origem, é Cenário A: só conferir. Se o Meta Business de destino for outro, é Cenário C: a chave lê só a origem e o destino é conferido pela lista de modelos da WorkSales.
2. Ler `meta_modelos` da origem: uma linha por modelo. Sem chave e sem sistema antigo, o cliente passa primeiro só a lista de nomes e onde cada um é usado; o texto vem depois, só dos que ficam (`ler-modelos-antigos.md`, caminho 3).
3. O cliente decide cada linha. Sugira descartar duplicados, campanhas encerradas e rejeitados sem uso.
4. Cenário B: copiar os elegíveis com `migra` e gravar os IDs novos e as falhas. Cenário C, falhas que o cliente prefere recriar e não elegíveis com `migra`: rascunho na WorkSales.
5. Cenário A e B: reler `meta_modelos` do destino e a lista de modelos da WorkSales. Cenário C: só a lista de modelos da WorkSales. Repita até `destino_status` = aprovado em tudo que é usado.
