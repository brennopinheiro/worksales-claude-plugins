# Decisão: manter a operação como está ou reorganizar (de/para)

É a decisão que define todo o resto do projeto. Quem decide é o cliente. O assistente faz a pergunta uma vez, no fim da conversa de setup, grava a resposta e daí em diante toda skill lê `caminho` no `estado_do_projeto.yaml` antes de agir.

## Como perguntar (use este texto quase igual)

> Antes de seguir, uma decisão que é sua: como você quer levar a operação para a WorkSales?
>
> **1. Manter a operação como está.** Levo as pipelines, etapas, campos e etiquetas de hoje, com os mesmos nomes. É mais rápido e o time não estranha nada. Vocês melhoram depois, quando quiserem.
>
> **2. Reorganizar antes de importar (fazer o de/para).** Antes de importar, a gente revisa pipelines, campos e etiquetas com as boas práticas do Playbook de CRM e decide para onde vai cada coisa. Leva mais conversas, e a WorkSales já começa no formato novo.
>
> Nos dois casos os seus contatos, oportunidades e conversas vão para a WorkSales. Dá para trocar de ideia depois.

Mostre como duas opções de igual peso (botões, se a interface tiver). Nada antes nem depois da pergunta puxando para um lado.

## Regras

- **Não recomende.** Não diga "recomendo", "sugiro", "o ideal é" nem use os números da origem (quantidade de negócios, etiquetas, pipelines) para empurrar uma opção. Se o cliente pedir a sua opinião, diga em duas linhas o que cada opção dá e o que custa, e devolva a decisão para ele.
- **Use os nomes do cliente.** Para ele, as opções se chamam "manter a operação como está" e "reorganizar antes de importar (de/para)". Nunca "caminho completo", "caminho rápido", `completo` ou `importar_como_esta`.
- **Grave na hora:** `caminho: importar_como_esta` (opção 1) ou `caminho: completo` (opção 2) no `estado_do_projeto.yaml`, e uma linha no topo do `LEIA-ME.md`: "Decisão: manter a operação como está" ou "Decisão: reorganizar antes de importar (de/para)", com a data.
- **Toda conversa segue a decisão gravada.** Com `caminho` preenchido, não pergunte de novo nem reabra o assunto. Nunca sugira trocar nem diga que a outra opção "costuma valer a pena", nem quando o cliente pedir algo que só existe no outro caminho: diga o que existe no caminho dele e siga. A troca só acontece se o cliente pedir (seção "Mudar de caminho ou de ideia depois" de `worksales-nivelamento-processo`).
- **Manter como está** não tem desenho novo: nada de propor pipelines, cortar campos ou juntar etiquetas. A exceção é a pergunta opcional de padronizar a escrita das etiquetas (e juntar as que são a mesma coisa escrita diferente), em `worksales-origem-auditoria-depara/references/padronizar-etiquetas.md`. No máximo 3 sugestões, uma linha cada, como dica para depois (regra de `worksales-importacao-direta`).
