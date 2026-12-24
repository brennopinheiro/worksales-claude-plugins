# Pasta do projeto: `migracao_worksales` (v1.0)

Toda a migração fica numa pasta só, no computador do cliente. Todas as skills gravam nos mesmos lugares e na mesma planilha. Se uma skill precisar de um arquivo que não está nesta lista, ela grava na subpasta mais próxima do assunto e anota em `LEIA-ME.md`.

## Usar no computador, não no navegador

A migração roda no assistente instalado no computador (app de desktop ou terminal), porque ele precisa criar e ler arquivos numa pasta da máquina. Pela versão do assistente no navegador ele não consegue: nesse caso, pare e oriente o cliente a instalar a versão de computador antes de seguir. O guia de instalação do plugin mostra qual usar.

## Onde fica

- **Sempre** dentro de Documentos (não há outro lugar).
  - Mac: `/Users/<usuario>/Documents/migracao_worksales`
  - Windows: `C:\Users\<usuario>\Documents\migracao_worksales` (se o Documentos estiver no OneDrive, ela fica em `C:\Users\<usuario>\OneDrive\Documentos\migracao_worksales`)
- **Quem cria a pasta é o cliente**, em Documentos, e abre a conversa dentro dela. O setup confere o caminho, cria as subpastas e os arquivos abaixo e grava o caminho em `estado_do_projeto.yaml` (`pasta_do_projeto`).
- **Para achar o projeto** (retomada, `/worksales-migracao:comecar`, "onde paramos?"), procure sempre pelos caminhos completos acima antes de concluir que não há projeto.
- **Conversa certa:** o caminho da pasta da conversa é igual a `pasta_do_projeto`.
- Nomes de pastas e arquivos: minúsculas, sem acento nem cedilha, com `_` no lugar de espaço.

## O que tem dentro

```
migracao_worksales/
  LEIA-ME.md                    onde estamos e o próximo passo, em linguagem simples
  controle_migracao.xlsx        a planilha única do projeto (abas abaixo)
  estado_do_projeto.yaml        etapas e aprovações (uso do assistente)
  1_sistema_antigo/             o cliente salva aqui tudo o que baixou do sistema antigo, sem mexer
  2_importacao_worksales/       planilhas prontas para subir na WorkSales, na ordem dos números
    conferencia/                conflitos, consentimento e regras de duplicados (têm dados de pessoas)
  3_documentos/
    contexto_empresa/           ficha da empresa, fontes e discovery
    raio_x/                     resumo visual do sistema antigo (raio_x.html), só contagens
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

| Aba                 | Quem preenche                         | Para que serve                                                                                                |
| ------------------- | ------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `leia_me`           | vem pronta                            | uma linha por aba e um glossário curto das colunas que confundem                                              |
| `resumo`            | trilha principal                      | etapa, situação, quem aprovou, data e próximo passo                                                           |
| `inventario_origem` | setup e raio-x                        | a estrutura do sistema antigo, sem dados de pessoas (onde fica: Contato, Oportunidade, Empresa ou -)          |
| `pipelines`         | desenho da operação e modelos prontos | a estrutura nova: uma linha por etapa, com tipo (aberta, ganho, perdido), prazo em horas e estágio da jornada |
| `campos`            | desenho da operação e modelos prontos | cada campo, nas colunas do modelo oficial de campos (contato ou oportunidade), com status de existência       |
| `tags`              | desenho da operação e modelos prontos | cada etiqueta (nome, pasta e cor do modelo oficial), o que marca, quem aplica, pipeline e etapa               |
| `motivos_perda`     | desenho da operação e modelos prontos | a lista fechada de motivos de perda de cada pipeline                                                          |
| `times`             | desenho da operação                   | quem é quem: papel, time, pipelines e de onde recebe leads                                                    |
| `de_para`           | raio-x e de/para, importação direta   | cada item antigo e para onde vai na WorkSales, uma linha por par origem → destino                             |
| `importacoes`       | montar e importar                     | cada arquivo de importação, linhas, tamanho, situação e linhas ignoradas                                      |
| `canais`            | canais                                | canais, números (oficial ou não), destino e comportamento combinado                                           |
| `modelos_whatsapp`  | modelos do WhatsApp                   | origem, cenário, categoria, decisão e destino de cada modelo                                                  |
| `formularios`       | formulários                           | catálogo dos formulários e situação                                                                           |
| `fluxos`            | automações e chatbots                 | inventário das automações e chatbots e para onde vão                                                          |
| `agentes_ia`        | agentes de IA                         | cada agente: objetivo, canal, base de conhecimento, prompt e teste                                            |
| `reconciliacao`     | validação                             | contagem e valores por pipeline e etapa: origem, depois da limpeza e WorkSales                                |

**Nunca grave nome, telefone ou e-mail de leads na planilha de controle.** Ela é compartilhada. Dados de pessoas ficam só em `1_sistema_antigo/`, `2_importacao_worksales/` e `conferencia/`.

Cada conversa grava só a sua aba, abrindo o arquivo de novo na hora. Se o ambiente não conseguir editar `.xlsx` (ou o arquivo estiver aberto no Excel), grave a aba como `controle_migracao_<aba>.csv` na raiz da pasta (um arquivo por aba, nunca sobrescrevendo o de outra aba) e avise o cliente. A próxima conversa que conseguir abrir a planilha junta esses CSVs, cada um na sua aba, e apaga os CSVs.

## Planilhas de importação

1. **Exportação, logo depois do de/para:** com o de/para assinado (no caminho "manter como está", `depara_simples_aprovado`), o cliente exporta contatos e oportunidades do sistema antigo e salva em `1_sistema_antigo/`. O assistente confere o de/para com esses dados antes de criar qualquer coisa na WorkSales (gate `depara_conferido_com_dados`, em `worksales-origem-auditoria-depara/references/conferencia-com-dados.md`), e a mesma exportação serve para as planilhas. Conversas, se for levar, só na etapa 5. Nunca peça exportação antes do de/para aprovado.
2. **Preparar:** o assistente gera os arquivos no modelo oficial (`worksales-higienizacao-carga/assets/modelos-importacao/`), em `2_importacao_worksales/`, na ordem única de subida:
   - `01_campos.csv`, `02_tags.csv` (só se campos e tags não foram criados pela ferramenta na montagem; nunca os dois caminhos)
   - `03_contatos_parte01.csv`, `03_contatos_parte02.csv`…
   - `04_oportunidades_parte01.csv`…
   - `05_conversas_parte01.csv`…
   - `06_delta_<tipo>.csv` no Dia D, depois do go
   - contatos e oportunidades podem sair em `.json` com os mesmos nomes, quando a importação da conta aceitar (`worksales-higienizacao-carga/references/formato-json.md`)
   - `00_teste_<tipo>.csv` para o teste pequeno e `piloto_<tipo>.csv` para o piloto, tirados das partes finais (as partes saem sem os `external_id` já usados neles).
   - Sem Empresas nem Tarefas como lote (não têm modelo).
3. **Dividir:** corte cada parte no que vier primeiro, **19.000 linhas ou 9,5 MB**, medido no arquivo final (com aspas e cabeçalho); nunca mais de **19.950** linhas nem 10 MB (limite da tela: 20 mil linhas e 10 MB). Cabeçalho repetido em todas as partes. Contatos de uma oportunidade sempre entram antes dela. Diga ao cliente quantas subidas são; se o histórico de conversas for gigante, ofereça deixar as conversas antigas fora, guardadas no backup.
4. **Onde importar:** na WorkSales, menu **Contatos › Importações**. O cliente sobe um arquivo por vez, na ordem dos números, confere o resultado e só então sobe o próximo. Se existe arquivo 04, os contatos sobem sempre como **Só contatos**.
5. **Registrar:** cada arquivo vira uma linha na aba `importacoes` (arquivo, tipo, linhas, `tamanho_mb`, data, situação, linhas ignoradas e motivo).
6. **Dados de pessoas na conferência:** conflitos, mapa de merge, consentimento, backup do destino e linhas ignoradas ficam em `2_importacao_worksales/conferencia/`. Em `4_registros/` e na planilha de controle, só contagens.

## Compartilhar com o time WorkSales

No fim de cada etapa, lembre o cliente de atualizar a `controle_migracao.xlsx` no Google Drive (subir de novo ou substituir o arquivo) e de compartilhar com o e-mail que o time WorkSales passou. Só a planilha de controle é compartilhada; as pastas com dados de pessoas ficam no computador.

## `LEIA-ME.md`

Modelo em `assets/pasta-projeto/LEIA-ME.md`. Tem uma seção por conversa; cada conversa atualiza só a sua (onde parou e próximo passo), relendo o arquivo na hora. O caminho escolhido (manter como está ou reorganizar (de/para)) fica no topo.
