# Pasta do projeto: `migracao_worksales` (v1.0)

Toda a migração fica numa pasta só, no computador do cliente. Todas as skills gravam nos mesmos lugares e na mesma planilha. Se uma skill precisar de um arquivo que não está nesta lista, ela grava na subpasta mais próxima do assunto e anota em `LEIA-ME.md`.

## Usar no computador, não no navegador

A migração roda no assistente instalado no computador (app de desktop ou terminal), porque ele precisa criar e ler arquivos numa pasta da máquina. Pela versão do assistente no navegador ele não consegue: nesse caso, pare e oriente o cliente a instalar a versão de computador antes de seguir. O guia de instalação do plugin mostra qual usar.

## Onde fica

- **Padrão:** dentro de Documentos.
  - Mac: `/Users/<usuario>/Documents/migracao_worksales`
  - Windows: `C:\Users\<usuario>\Documents\migracao_worksales` (se o Documentos estiver no OneDrive, ela fica em `C:\Users\<usuario>\OneDrive\Documentos\migracao_worksales`)
- Mostre o caminho completo ao cliente e pergunte se pode criar ali ou se ele prefere outro lugar. Grave o caminho escolhido em `estado_do_projeto.yaml` (`pasta_do_projeto`).
- Se o assistente só consegue gravar na pasta que o cliente liberou, peça para ele criar `migracao_worksales` em Documentos e liberar essa pasta.
- Nomes de pastas e arquivos: minúsculas, sem acento nem cedilha, com `_` no lugar de espaço.

## O que tem dentro

```
migracao_worksales/
  LEIA-ME.md                    onde estamos e o próximo passo, em linguagem simples
  controle_migracao.xlsx        a planilha única do projeto (abas abaixo)
  estado_do_projeto.yaml        etapas e aprovações (uso do assistente)
  1_sistema_antigo/             o cliente salva aqui tudo o que baixou do sistema antigo, sem mexer
    leitura/                    o que o assistente leu do sistema antigo (pelo conector ou pelos arquivos)
  2_importacao_worksales/       planilhas prontas para subir na WorkSales, na ordem dos números
    conferencia/                conflitos, consentimento e regras de duplicados (têm dados de pessoas)
  3_documentos/
    contexto_empresa/           ficha da empresa, fontes e discovery
    planta_casa_nova/           desenho da operação na WorkSales
    base_conhecimento/          bruto/, extraido/, final/ e a triagem
    agentes_ia/                 uma subpasta por agente (prompt, comportamento, testes)
    formularios/                perguntas e versão intermediária de cada formulário
    fluxos/                     triagem e pendências das automações
    canais/                     inventário de canais
    validacao/                  go/no-go, rollback e pos_virada/
  4_registros/                  diário da execução e checkpoints/ (uso do assistente)
```

## A planilha única: `controle_migracao.xlsx`

O modelo vem em `assets/pasta-projeto/controle_migracao.xlsx` desta skill. Cada skill preenche a sua aba, sem apagar as outras. Linha 1 é o cabeçalho; não renomeie nem reordene colunas. Se uma skill precisar de mais colunas (formulários e automações costumam precisar), acrescente no fim da aba.

| Aba                 | Quem preenche                       | Para que serve                                                  |
| ------------------- | ----------------------------------- | --------------------------------------------------------------- |
| `leia_me`           | vem pronta                          | o que cada aba mostra, quem preenche e quando, com exemplo      |
| `resumo`            | todas                               | etapa, situação, quem aprovou, data e próximo passo             |
| `inventario_origem` | setup, origem e de/para             | a estrutura do sistema antigo (sem dados de pessoas)            |
| `pipelines`         | nivelamento e modelos prontos       | a estrutura nova: uma linha por etapa de cada pipeline          |
| `campos`            | nivelamento e modelos prontos       | cada campo: Contato ou Oportunidade, tipo, pipelines e etapa    |
| `tags`              | nivelamento e modelos prontos       | cada etiqueta: o que marca, quem aplica, pipeline e etapa       |
| `de_para`           | origem e de/para, importação direta | cada item antigo e para onde vai na WorkSales                   |
| `importacoes`       | limpeza e carga, execução           | cada arquivo de importação, linhas, situação e linhas ignoradas |
| `modelos_whatsapp`  | modelos do WhatsApp                 | origem, decisão e destino de cada modelo                        |
| `formularios`       | formulários                         | catálogo dos formulários e situação                             |
| `fluxos`            | automações e IA                     | inventário das automações e para onde vão                       |
| `canais`            | canais                              | canais, números e comportamento combinado                       |
| `reconciliacao`     | validação                           | contagem origem × WorkSales                                     |

**Nunca grave nome, telefone ou e-mail de leads na planilha de controle.** Ela é compartilhada. Dados de pessoas ficam só em `1_sistema_antigo/`, `2_importacao_worksales/` e `conferencia/`.

Se o ambiente não conseguir editar `.xlsx`, grave a aba como `controle_migracao_<aba>.csv` na raiz da pasta, avise o cliente e copie para a planilha assim que puder.

## Planilhas de importação

1. **Antes, só na etapa 5:** com a estrutura aprovada e o de/para assinado, o cliente exporta contatos, oportunidades e (se for levar) conversas do sistema antigo e salva em `1_sistema_antigo/`. O conector lê só a estrutura, não esses dados. Nunca peça essa exportação antes.
2. **Preparar:** o assistente gera os arquivos no modelo oficial (`worksales-higienizacao-carga/assets/modelos-importacao/`), em `2_importacao_worksales/`, com número na ordem de subida:
   - `01_campos.csv`, `02_tags.csv`
   - `03_contatos_parte01.csv`, `03_contatos_parte02.csv`…
   - `04_oportunidades_parte01.csv`…
   - `05_conversas_parte01.csv`…
   - `00_teste_contatos.csv` e `00_teste_oportunidades.csv` para o teste pequeno; `piloto_*` para o piloto.
3. **Dividir:** cada arquivo com **19 mil linhas** (sem contar o cabeçalho; nunca mais de **19.950**) e até **10 MB**. O limite da tela de importação da WorkSales é 20 mil linhas e 10 MB; os 19 mil deixam margem de segurança e contas redondas, com o cabeçalho repetido em todas as partes. Se passar de 10 MB (muitas colunas ou textos longos) ou a tela recusar, divida em partes menores. Contatos de uma oportunidade sempre entram antes dela.
4. **Onde importar:** na WorkSales, menu **Contatos › Importações**. O cliente sobe um arquivo por vez, na ordem dos números, confere o resultado e só então sobe o próximo.
5. **Registrar:** cada arquivo vira uma linha na aba `importacoes` (arquivo, tipo, linhas, data, situação, linhas ignoradas e motivo).

## Compartilhar com o time WorkSales

No fim de cada etapa, lembre o cliente de atualizar a `controle_migracao.xlsx` no Google Drive (subir de novo ou substituir o arquivo) e de compartilhar com o e-mail que o time WorkSales passou. Só a planilha de controle é compartilhada; as pastas com dados de pessoas ficam no computador.

## `LEIA-ME.md`

Modelo em `assets/pasta-projeto/LEIA-ME.md`. Atualize as seções "Onde estamos" e "Próximo passo" ao fim de cada etapa.
