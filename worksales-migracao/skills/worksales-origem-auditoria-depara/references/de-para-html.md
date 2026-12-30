# De/para em HTML

Uma página com a identidade da WorkSales onde o cliente decide o de/para no navegador: a decisão de cada item, o nome na WorkSales, uma observação e o **produto de cada pipeline**. A página não escreve na planilha: ela salva um arquivo, e o assistente grava esse arquivo na `controle_migracao.xlsx`. A planilha continua sendo o registro oficial, nos dois caminhos.

Só estrutura: nenhum dado de contatos entra na página.

## Passo a passo

1. Com a aba `de_para` montada (e a aba `pipelines`, quando já existir), gere a página:
   `python3 scripts/depara_html.py gerar <pasta do projeto>` (desta skill). Ela fica em `3_documentos/raio_x/de_para.html`. Abra para o cliente (`open` no Mac, `start` no Windows).
2. Diga ao cliente: "Abri o de/para no navegador. Em cada linha, escolha o que acontece com o item e, no alto, o produto de cada pipeline de vendas (vazio no atendimento). Quando terminar, clique em **Salvar decisões** e me avise." O que ele muda fica guardado no navegador até salvar.
3. O botão baixa `depara_decisoes.json` para a pasta de downloads. Quando o cliente avisar, grave:
   `python3 scripts/depara_html.py gravar <pasta do projeto>`. O script procura o arquivo em `3_documentos/raio_x/depara_decisoes.json` e, se não achar, o mais recente em Downloads (ou passe o caminho como terceiro argumento). Ele só muda o que o cliente mudou e diz quantas linhas gravou.
4. Mostre em uma linha o que mudou e peça o "sim" do de/para como sempre (o gate não muda). Se o cliente quiser ajustar de novo, gere a página outra vez (passo 1).

Sem Python ou sem navegador, siga como antes: mostre o de/para em tabela e pergunte as decisões na conversa.
