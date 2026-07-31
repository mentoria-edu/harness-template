# C4 Model

Este documento representa a arquitetura atual do `harness-template` usando os
três primeiros níveis do C4 Model: contexto, contêineres e componentes.
“Contêiner” significa uma unidade lógica executável ou documental; não indica
necessariamente Docker.

[ARCHITECTURE.md](../../ARCHITECTURE.md) é a fonte de verdade textual das
fronteiras e invariantes. Este modelo oferece uma visualização complementar.
Uma RFC que altere a arquitetura deve atualizar ambos.

## Nível 1 — Contexto do sistema

```mermaid
flowchart LR
    Maintainer[Mantenedor ou agente]
    Template[Harness Template]
    Derived[Projeto Python derivado]
    GitHub[GitHub]
    Registry[Índice de pacotes Python]

    Maintainer -->|consulta padrões e implementa mudanças| Template
    Template -->|é instanciado e personalizado como| Derived
    Maintainer -->|abre e revisa pull requests| GitHub
    GitHub -->|notifica eventos configurados| Maintainer
    Template -->|resolve dependências bloqueadas via uv| Registry
```

O sistema modelado é o template. O projeto derivado é o resultado entregue a
quem usa a base; GitHub e o índice de pacotes são sistemas externos
opcionais durante desenvolvimento e automação.

## Nível 2 — Contêineres

```mermaid
flowchart TD
    Actor[Mantenedor ou agente]

    subgraph Template[Harness Template]
        Guides[Documentação e guides<br/>raiz e docs]
        Product[Pacote do produto<br/>src/project_name]
        Scripts[Ferramentas locais<br/>scripts]
        Sensors[Testes e validadores<br/>tests e scripts/validators]
        Platform[Automação da plataforma<br/>.github]
        Outputs[Artefatos derivados<br/>inventários e relatórios]
    end

    Actor --> Guides
    Guides --> Actor
    Actor --> Product
    Actor --> Scripts
    Scripts --> Outputs
    Sensors --> Product
    Sensors --> Scripts
    Platform --> Actor
    Product -. não depende .-> Scripts
```

| Contêiner lógico | Responsabilidade |
|---|---|
| Documentação e guides | Registrar arquitetura, decisões, planos, regras e padrões. |
| Pacote do produto | Conter o código instalável do projeto derivado. |
| Ferramentas locais | Inspecionar e manter o repositório sem integrar a API do produto. |
| Testes e validadores | Produzir feedback determinístico sobre código e documentos. |
| Automação da plataforma | Reagir a eventos externos sem duplicar regras de produto. |
| Artefatos derivados | Registrar observações produzidas pelo Garbage Collector. |

## Nível 3 — Componentes das ferramentas

```mermaid
flowchart LR
    Entry[__main__.py] --> CLI[cli.py]
    CLI --> Config[configuration.py]
    Config --> Models[models.py]
    CLI --> Scan[scan.py]
    Scan --> Rules[rules.py]
    Scan --> Models
    CLI --> Inventory[inventory.py]
    CLI --> Report[report.py]
    Inventory --> Models
    Report --> Models
    Inventory --> Paths[output_paths.py]
    Report --> Paths
    Paths --> Outputs[docs/garbage_collector<br/>inventory e reports]

    EPValidator[check_exec_plans.py] --> ExecPlans[docs/exec_plans]
    RFCValidator[check_rfcs.py] --> RFCs[docs/rfcs]
    RFCValidator --> ExecPlans
```

O Garbage Collector usa Git para enumerar arquivos, carrega regras e exceções
YAML, classifica candidatos e grava somente nos destinos controlados por
`output_paths.py`. Os validadores leem documentos e retornam mensagens e
códigos de saída; eles não reescrevem os arquivos analisados.

## Fronteiras e fluxos de dados

- `src/project_name/` não importa `scripts/`, `tests/` ou artefatos derivados.
- Testes podem importar produto e scripts.
- Scripts podem ler documentação e configuração do repositório.
- O Garbage Collector só grava inventários e relatórios em
  `docs/garbage_collector/`.
- Inventários e relatórios não substituem regras, exceções, RFCs ou ExecPlans.
- Workflows podem orquestrar ferramentas existentes, mas não concentram regras
  que deveriam ser testáveis localmente.

## Manutenção

Atualize este modelo quando uma mudança alterar:

- atores ou sistemas externos relevantes;
- responsabilidade ou existência de um contêiner lógico;
- componentes, pontos de entrada ou direção de dependências;
- fronteiras de leitura e escrita;
- fluxo entre RFC, ExecPlan, implementação e validação.

Uma proposta ainda em revisão pode incluir diagramas próprios. Depois da
aceitação e implementação, este arquivo deve representar somente o estado
vigente. Decisões históricas permanecem nas RFCs.
