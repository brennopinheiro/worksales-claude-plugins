# Fases, Gates e Estrutura de Pastas (v1.0)

## Mapa da jornada para o cliente
| Etapa que o cliente vê | Skill | Aprovação (gate no estado) |
| --- | --- | --- |
| 1. Preparar e conectar | `worksales-migracao-setup` | `conexoes_testadas` |
| 2. Mapear a empresa e a operação | `worksales-contexto-empresa` (primeiro), depois `worksales-nivelamento-processo` + `worksales-templates-biblioteca` | `contexto_aprovado`, `planta_aprovada` |
| 3. Fazer o de/para | `worksales-origem-auditoria-depara` | `depara_assinado` |
| 4. Montar a WorkSales | `worksales-execucao-assistida` (estrutura) + frentes A e B | `estrutura_criada` |
| 5. Importar os dados (feito pelo cliente, na tela de importação) | `worksales-higienizacao-carga` (planilhas) + `worksales-execucao-assistida` (acompanha e confere) | `regras_limpeza_aprovadas`, `piloto_aprovado` |
| 6. Virar a chave | `worksales-validacao-golive` | `go_nogo`, `hipercare_encerrado` |
| 7. Primeiras semanas | `worksales-validacao-golive` | `receita_liquida_definida`, `renovacao_expansao_configurada`, `governanca_semanas_1_4_cumprida`, `crm_antigo_desligavel` |
| A. Canais e WhatsApp | `worksales-canais-coexistencia` | `historico_mensagens_decidido` |
| B. Modelos de mensagem do WhatsApp | `worksales-migracao-templates-whatsapp` | `templates_whatsapp_auditados`, `templates_whatsapp_aprovados` |
| C. Formulários | `worksales-migracao-formularios` | `formularios_catalogados`, `formularios_triados`, `rascunhos_formularios_aprovados` |
| D. Automações e robôs | `worksales-migracao-fluxos-ia` | `fluxos_inventariados`, `fluxos_triados_4_baldes`, `rascunhos_fluxos_aprovados` |
| E. Agentes de IA | `worksales-preparacao-base-conhecimento` + `worksales-geracao-prompt-agente` | `base_conhecimento_aprovada`, `contexto_proposto_aprovado`, `prompt_agente_aprovado`, `agente_playground_validado` |

## Caminho rápido (importar como está)
| Etapa que o cliente vê | Skill | Aprovação |
| --- | --- | --- |
| 1. Preparar e conectar | `worksales-migracao-setup` | `conexoes_testadas` |
| 2. De/para simplificado | `worksales-importacao-direta` | `depara_simples_aprovado` |
| 3. Montar igual na WorkSales | `worksales-importacao-direta` | `estrutura_criada` |
| 4. Importar os dados (feito pelo cliente) | `worksales-importacao-direta` + `worksales-execucao-assistida` | `piloto_aprovado` |
| 5. Virar a chave | `worksales-validacao-golive` | `go_nogo` |

## Fluxo principal e frentes paralelas
0. **F0 `worksales-contexto-empresa`** (nos dois caminhos, logo depois do setup) -> gate: `contexto_aprovado`.
1. **F1 `worksales-nivelamento-processo`** (usa **F2 `worksales-templates-biblioteca`**) -> gate: `planta_aprovada`.
2. **F3 `worksales-origem-auditoria-depara`** -> gate: `depara_assinado`.
3. **F5 `worksales-execucao-assistida` (montar)** -> gate: `estrutura_criada`. Times, canais e modelos de mensagem (F6 e F11) prontos antes da importação.
4. **F4 `worksales-higienizacao-carga`** (pode começar junto com a montagem) -> gate: `regras_limpeza_aprovadas`.
5. **F5 `worksales-execucao-assistida` (importar)** -> gate: `piloto_aprovado`. Quem importa é o cliente, no módulo de importação; o assistente prepara as planilhas e confere cada lote.
6. **F7 `worksales-validacao-golive`** -> gates: `go_nogo`, `hipercare_encerrado`, `receita_liquida_definida`, `renovacao_expansao_configurada`, `governanca_semanas_1_4_cumprida`, `crm_antigo_desligavel`.

### Frentes paralelas
- **F6 `worksales-canais-coexistencia`:** inventário cedo, religamento por último. Gate: `historico_mensagens_decidido`.
- **F8 `worksales-migracao-formularios`:** catálogo cedo, rascunho depois da estrutura. Gates: `formularios_catalogados`, `formularios_triados`, `rascunhos_formularios_aprovados`.
- **F9 `worksales-migracao-fluxos-ia`:** inventário cedo, tradução em rascunho, religar por último. Gates: `fluxos_inventariados`, `fluxos_triados_4_baldes`, `rascunhos_fluxos_aprovados`.
- **F10 `worksales-preparacao-base-conhecimento`:** preparação cedo; sobe só após aprovação e antes do Playground. Gates: `base_conhecimento_aprovada`, `contexto_proposto_aprovado`.
- **F11 `worksales-migracao-templates-whatsapp`:** auditoria cedo; todos `approved` na Meta antes do Dia D. Gates: `templates_whatsapp_auditados`, `templates_whatsapp_aprovados`.
- **F12 `worksales-geracao-prompt-agente`:** depois da base (F10); rascunho aprovado antes do Playground. Gates: `prompt_agente_aprovado`, `agente_playground_validado`.

## Modelo de `00-estado.yaml`
```yaml
cliente: "<slug-do-cliente>"
crm_origem: "<origem>"
escopo: "nivelamento_e_migracao" # ou "so_nivelamento"
caminho: "completo" # ou "importar_como_esta" (skill worksales-importacao-direta)
dono_migracao: "<nome>"
aprovadores:
  negocio: "<nome>"
  lgpd: "<nome>"
  go_nogo: "<nome>"
fase_atual: "F1"
cs_responsavel: "<nome ou null>"
gates:
  conexoes_testadas: { status: aberto, por: null, data: null }
  contexto_aprovado: { status: aberto, por: null, data: null }
  planta_aprovada: { status: aberto, por: null, data: null }
  depara_assinado: { status: aberto, por: null, data: null }
  depara_simples_aprovado: { status: aberto, por: null, data: null } # só no caminho rápido
  regras_limpeza_aprovadas: { status: aberto, por: null, data: null }
  estrutura_criada: { status: aberto, por: null, data: null }
  piloto_aprovado: { status: aberto, por: null, data: null }
  go_nogo: { status: aberto, por: null, data: null }
  hipercare_encerrado: { status: aberto, por: null, data: null }
  historico_mensagens_decidido: { status: aberto, por: null, data: null }
  formularios_catalogados: { status: aberto, por: null, data: null }
  formularios_triados: { status: aberto, por: null, data: null }
  rascunhos_formularios_aprovados: { status: aberto, por: null, data: null }
  fluxos_inventariados: { status: aberto, por: null, data: null }
  fluxos_triados_4_baldes: { status: aberto, por: null, data: null }
  rascunhos_fluxos_aprovados: { status: aberto, por: null, data: null }
  base_conhecimento_aprovada: { status: aberto, por: null, data: null }
  contexto_proposto_aprovado: { status: aberto, por: null, data: null }
  templates_whatsapp_auditados: { status: aberto, por: null, data: null }
  templates_whatsapp_aprovados: { status: aberto, por: null, data: null }
  prompt_agente_aprovado: { status: aberto, por: null, data: null }
  agente_playground_validado: { status: aberto, por: null, data: null }
  receita_liquida_definida: { status: aberto, por: null, data: null }
  renovacao_expansao_configurada: { status: aberto, por: null, data: null }
  governanca_semanas_1_4_cumprida: { status: aberto, por: null, data: null }
  crm_antigo_desligavel: { status: aberto, por: null, data: null }
```

## Pasta do cliente
- `01-contexto/` (ficha de contexto e fontes), `01-discovery.md`, `01-planta-casa-nova/`
- `02-origem/`, `03-depara.csv`
- `04-limpeza/`, `04-carga/`, `05-execucao/`
- `06-canais-comportamento/` (inclui `historico-mensagens/` e `templates-whatsapp/`)
- `07-validacao/` (inclui `pos-virada/`)
- `formularios/`, `fluxos/`, `agentes-ia/base-conhecimento/`, `agentes-ia/prompt/<agente>/`
