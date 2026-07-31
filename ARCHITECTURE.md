# Arquitetura

Este documento descreve a arquitetura de alto nível do **`harness-template`**.

Ele funciona como um mapa do repositório: apresenta os principais componentes, suas relações e as invariantes que devem ser preservadas. Detalhes operacionais permanecem nos `README.md` de cada área.

Documentos relacionados:

- [`README.md`](./README.md): instalação e uso;
- [`AGENTS.md`](./AGENTS.md): ponto de entrada para agentes;
- [`PLAN.md`](./PLAN.md): padrão para planos de execução;
- [`RFC.md`](./RFC.md): padrão para propostas de mudanças;
- [`docs/business_rules/`](./docs/business_rules/): regras de negócio;
- [`docs/c4_model/`](./docs/c4_model/): modelo visual da arquitetura atual;
- [`docs/standards/`](./docs/standards/): padrões técnicos;
- [`docs/exec_plans/`](./docs/exec_plans/): planos ativos e concluídos;
- [`docs/rfcs/`](./docs/rfcs/): propostas concretas;
- [`docs/garbage_collector/`](./docs/garbage_collector/): regras, exceções, inventários e relatórios do coletor.

> Este documento descreve o estado atual do sistema. Regras de negócio completas, propostas futuras e procedimentos detalhados pertencem aos documentos específicos.

## Visão geral

O `harness-template` fornece uma base para projetos desenvolvidos com apoio de agentes de programação.

A arquitetura combina três grupos:

1. **Guides:** orientam o agente antes e durante o trabalho;
2. **Implementação:** contém o produto e as ferramentas auxiliares;
3. **Sensors:** verificam código, documentos e estrutura.

```mermaid
flowchart LR
    H[Intenção humana] --> G[Guides]
    G --> A[Agente]
    A --> I[Implementação]
    I --> S[Sensors]
    S --> F[Feedback]
    F --> A

    G --> D[docs e arquivos raiz]
    I --> P[src/project_name]
    I --> T[scripts]
    S --> Q[tests, validators e CI]
```

### Guides

Os principais controles de orientação são:

- `AGENTS.md`;
- `ARCHITECTURE.md`;
- `PLAN.md`;
- `RFC.md`;
- regras de negócio;
- padrões;
- RFCs;
- planos de execução.

### Sensors

Os principais mecanismos de feedback são:

- testes automatizados;
- validadores de RFCs e ExecPlans;
- Ruff, mypy e demais ferramentas do `pyproject.toml`;
- inventários e relatórios do garbage collector;
- workflows de automação da plataforma, quando configurados;
- revisão humana, com responsáveis definidos em `CODEOWNERS` pelo projeto
  derivado.

### Estado de origem e estado derivado

**Estado de origem:**

- código;
- documentos;
- regras;
- exceções;
- configurações;
- RFCs;
- ExecPlans.

**Estado derivado:**

- inventários;
- relatórios;
- resultados de testes;
- resultados de linters;
- notificações de CI.

**Invariante arquitetural:** artefatos derivados não substituem os documentos ou configurações que os originaram.

## Mapa do código

```text
harness-template/
├── .github/
│   ├── workflows/
│   └── CODEOWNERS
├── docs/
│   ├── business_rules/
│   ├── c4_model/
│   ├── exec_plans/
│   ├── garbage_collector/
│   ├── rfcs/
│   └── standards/
├── scripts/
│   ├── garbage_collector/
│   └── validators/
├── src/
│   └── project_name/
├── tests/
│   ├── garbage_collector/
│   └── unit/
├── AGENTS.md
├── ARCHITECTURE.md
├── PLAN.md
├── README.md
├── RFC.md
├── estrutura-execplans.md
├── estrutura_sugerida.md
├── pyproject.toml
└── uv.lock
```

Preste atenção às seções de **Invariante arquitetural**. Elas registram relações que não devem ser quebradas.

## `.github/`

Contém automações e regras de governança da plataforma.

### `.github/workflows/notify.yml`

Orquestra notificações relacionadas ao repositório quando o secret necessário
está configurado.

**Invariante arquitetural:** workflows podem chamar comandos disponíveis em
`scripts/`, `tests/` ou ferramentas configuradas no projeto, mas regras
importantes não devem existir apenas dentro do YAML.

### `.github/CODEOWNERS`

Define os responsáveis por revisar áreas sensíveis do repositório.

O template contém apenas um exemplo comentado. Cada projeto derivado deve
configurar seus responsáveis antes de depender desse mecanismo.

**Fronteira humana:** depois da configuração, alterações em arquitetura,
regras, padrões, RFCs, ferramentas e automações da plataforma devem passar
pelos responsáveis definidos.

## `docs/`

É o sistema de registro do projeto.

**Invariante arquitetural:** `AGENTS.md` funciona como índice. O conhecimento detalhado permanece em `docs/`.

**Invariante arquitetural:** uma regra deve possuir uma fonte de verdade clara e não ser mantida de forma independente em vários documentos.

### `docs/business_rules/`

Contém as regras de negócio e os comportamentos esperados do produto.

**Fronteira de domínio:** regras funcionais pertencem a esta área e à implementação correspondente em `src/`. Elas não pertencem ao garbage collector, aos validadores ou aos workflows.

**Invariante arquitetural:** mudanças em regras de negócio devem produzir ou atualizar testes.

### `docs/c4_model/`

Contém a representação visual da arquitetura atual nos níveis de contexto,
contêineres e componentes do C4 Model.

**Invariante arquitetural:** `ARCHITECTURE.md` descreve as fronteiras em
texto e `docs/c4_model/README.md` as representa visualmente; mudanças
arquiteturais aceitas mantêm os dois documentos sincronizados.

### `docs/exec_plans/`

Armazena os planos concretos de execução.

```text
docs/exec_plans/
├── src/
│   └── <package>/
│       ├── active/
│       └── completed/
├── tests/{active,completed}/
├── docs/{active,completed}/
├── scripts/{active,completed}/
├── config/{active,completed}/
├── ci/{active,completed}/
├── dependencies/{active,completed}/
└── README.md
```

- `src/<package>/`: planos do código instalável, separados pelo pacote;
- as outras categorias representam sua área principal de mudança;
- `active/`: mudanças em andamento em cada categoria;
- `completed/`: histórico de planos concluídos em cada categoria;
- `README.md`: convenções locais da área.

Os arquivos usam identificadores compostos, como
`EP-0007-01-rfc-structural-validation.md`. A localização, o vínculo opcional
com RFC e o ciclo de vida completo são definidos em `PLAN.md` e resumidos em
`estrutura-execplans.md`.

**Invariante arquitetural:** `PLAN.md` define o padrão; `docs/exec_plans/` armazena as instâncias.

**Invariante arquitetural:** planos concluídos são movidos para `completed/`, não apagados.

### `docs/rfcs/`

Armazena propostas de mudanças arquiteturais, estruturais ou operacionais relevantes.

Neste projeto, RFC é o mecanismo oficial para propostas relevantes.

Uma RFC responde:

> O que deve mudar, por que deve mudar e quais são as consequências?

Um ExecPlan responde:

> Como a mudança aprovada será implementada, acompanhada e verificada?

```text
RFC aprovada
    ↓
ExecPlan
    ↓
Implementação
    ↓
Testes e revisão
```

**Invariante arquitetural:** `RFC.md` define o padrão; `docs/rfcs/` contém as propostas concretas.

**Invariante arquitetural:** RFCs rejeitadas ou substituídas permanecem no histórico com seu estado explícito.

### `docs/standards/`

Contém padrões transversais do projeto.

```text
docs/standards/
├── code_style.md
├── documentation.md
├── logging.md
└── testing.md
```

- `code_style.md`: convenções de implementação;
- `documentation.md`: estrutura e manutenção dos documentos;
- `logging.md`: formato e conteúdo dos logs;
- `testing.md`: estratégia e categorias de testes.

**Invariante arquitetural:** padrões devem possuir sensores automáticos sempre que puderem ser expressos como regras determinísticas.

## `docs/garbage_collector/`

Contém configuração, documentação e artefatos produzidos pelo garbage collector.

A implementação executável permanece em `scripts/garbage_collector/`.

```text
docs/garbage_collector/
├── exceptions/
│   └── active_exceptions.yml
├── inventory/
│   └── history/
├── reports/
├── rules/
│   └── default_rules.yml
├── README.md
└── schedule.md
```

### `rules/default_rules.yml`

Define as regras padrão usadas para identificar possíveis arquivos obsoletos, redundantes ou fora das convenções.

As regras classificam candidatos. Elas não autorizam exclusão.

### `exceptions/active_exceptions.yml`

Registra exceções ativas às regras.

Uma exceção deve informar, quando aplicável:

- `path`: caminho excluído da varredura;
- `reason`: justificativa;
- `owner`: responsável;
- `removal_condition`: condição para remover a exceção.

**Invariante arquitetural:** exceções configuráveis permanecem no YAML e não são codificadas diretamente no scanner.

### `inventory/` e `inventory/history/`

`inventory/inventory.yml`, quando gerado, contém o estado observado na
execução atual e pode ser substituído de forma atômica por uma nova execução.

`inventory/history/` preserva inventários anteriores para comparação e auditoria.

**Invariante arquitetural:** inventários históricos são criados sem
sobrescrita; o inventário atual é a única fotografia substituível.

### `reports/`

Contém relatórios produzidos a partir do scan, das regras e das exceções.

Um relatório deve apresentar evidências suficientes para revisão humana.

**Fronteira humana:** o relatório recomenda uma ação, mas não executa exclusões.

### `schedule.md`

Documenta frequência, gatilhos e responsáveis pela execução.

**Invariante arquitetural:** uma execução agendada continua limitada a analisar, inventariar e reportar.

## `scripts/`

Contém ferramentas auxiliares do harness.

**Invariante arquitetural:** `src/project_name/` não depende de `scripts/`.

**Invariante arquitetural:** scripts não contêm regras de negócio do produto.

**Invariante arquitetural:** validadores e scanners são somente leitura por padrão.

## `scripts/garbage_collector/`

Implementa o fluxo do garbage collector.

### Responsabilidades dos módulos

| Módulo | Responsabilidade |
|---|---|
| `__main__.py` | Delegar a execução de `python -m` para a CLI. |
| `cli.py` | Interpretar argumentos, orquestrar o fluxo e apresentar resultados. |
| `configuration.py` | Carregar e validar configurações. |
| `models.py` | Definir estruturas compartilhadas. |
| `rules.py` | Interpretar e aplicar regras. |
| `scan.py` | Percorrer o repositório e coletar evidências. |
| `inventory.py` | Construir inventários consistentes. |
| `report.py` | Produzir relatórios para revisão. |
| `output_paths.py` | Centralizar caminhos de saída permitidos. |
| `__init__.py` | Identificar o diretório como pacote Python. |

### Fluxo interno

```mermaid
flowchart LR
    C[configuration] --> CLI[cli]
    CLI --> S[scan]
    R[rules] --> S
    S --> CLI
    CLI --> I[inventory]
    CLI --> P[report]
    O[output_paths] --> I
    O --> P
```

**Invariante arquitetural:** `cli.py` não implementa regras de classificação.

**Invariante arquitetural:** `models.py` não realiza entrada ou saída.

**Invariante arquitetural:** `scan.py` não exclui, move ou modifica arquivos.

**Invariante arquitetural:** o garbage collector somente grava nos diretórios definidos para inventários e relatórios.

**Invariante arquitetural:** toda recomendação deve indicar a regra e as evidências que produziram a classificação.

## `scripts/validators/`

Contém sensores determinísticos para documentos e estrutura.

### `check_exec_plans.py`

Verifica se os ExecPlans seguem `PLAN.md` e `docs/exec_plans/README.md`.

### `check_rfcs.py`

Verifica se as RFCs seguem `RFC.md` e `docs/rfcs/README.md`.

**Invariante arquitetural:** validadores reportam violações, mas não reescrevem documentos silenciosamente.

**Invariante arquitetural:** mensagens de erro devem informar arquivo, regra violada e correção esperada.

## `src/project_name/`

Contém a lógica principal do produto criado a partir do template.

`project_name` é um marcador e deve ser substituído pelo nome real do pacote.

A estrutura interna do pacote deve ser registrada neste documento quando módulos estáveis e fronteiras reais surgirem.

**Fronteira do produto:** comportamento necessário para executar a aplicação pertence a `src/project_name/`.

**Invariante arquitetural:** o produto pode ser executado e testado sem depender de inventários, relatórios ou workflows do harness.

**Invariante arquitetural:** ferramentas do harness podem observar o produto, mas o produto não conhece o harness.

## `tests/`

Contém os sensores automatizados.

### `tests/garbage_collector/`

Testa o garbage collector e os validadores relacionados.

| Arquivo | Responsabilidade |
|---|---|
| `helpers.py` | Fixtures e utilitários compartilhados. |
| `test_cli.py` | Argumentos, mensagens e códigos de saída. |
| `test_configuration.py` | Carregamento e validação de configurações. |
| `test_scan.py` | Descoberta e filtragem de arquivos. |
| `test_inventory_report.py` | Geração de inventários e relatórios. |
| `test_check_exec_plans.py` | Regras dos ExecPlans. |
| `test_check_rfcs.py` | Regras das RFCs. |

**Invariante arquitetural:** testes utilizam diretórios temporários e não modificam o repositório real.

**Invariante arquitetural:** testes são reproduzíveis e independentes de rede.

### `tests/unit/`

Contém testes unitários de `src/project_name/`.

Sua estrutura deve acompanhar os módulos reais do produto.

**Invariante arquitetural:** testes unitários não dependem de serviços externos ou estado global não controlado.

## Arquivos da raiz

### `AGENTS.md`

Ponto de entrada para agentes.

Deve conter apenas instruções essenciais, comandos principais, limites críticos e links para documentos específicos.

**Invariante arquitetural:** `AGENTS.md` é um índice, não uma enciclopédia.

### `ARCHITECTURE.md`

Mapa atual da estrutura, das dependências e das invariantes.

### `PLAN.md`

Define como escrever e manter ExecPlans.

### `RFC.md`

Define como escrever e acompanhar RFCs.

**Invariante arquitetural:** RFC é o mecanismo oficial de proposta relevante.

### `README.md`

Explica o objetivo, a instalação e o uso inicial do template.

### `estrutura_sugerida.md`

Apresenta uma visão resumida da estrutura esperada do template.

Quando houver divergência, `ARCHITECTURE.md` representa a estrutura atual.

### `estrutura-execplans.md`

Resume a organização física e a identificação dos ExecPlans. `PLAN.md`
permanece como padrão normativo completo.

### `pyproject.toml`

Centraliza metadados, dependências e configurações das ferramentas Python.

### `.python-version`

Define a versão esperada do Python.

### `uv.lock`

Registra versões resolvidas das dependências.

**Invariante arquitetural:** alterações de dependências atualizam o lockfile.

## Direção das dependências

```mermaid
flowchart TD
    ROOT[Arquivos raiz] --> DOCS[docs]
    ROOT --> AGENT[Agente]

    DOCS --> AGENT
    AGENT --> SRC[src/project_name]
    AGENT --> SCRIPTS[scripts]

    DOCS --> SCRIPTS
    SCRIPTS --> OUTPUTS[Inventários e relatórios]

    TESTS[tests] --> SRC
    TESTS --> SCRIPTS

    PLATFORM[.github/workflows] --> NOTIFY[Notificações]
```

Regras:

1. `src/project_name/` contém o produto;
2. `scripts/` contém ferramentas do harness;
3. `docs/` orienta produto, ferramentas e agentes;
4. `tests/` verifica `src/` e `scripts/`;
5. workflows orquestram automações da plataforma sem duplicar regras do projeto;
6. `src/` não depende de `scripts/`, `tests/`, inventários ou relatórios;
7. validadores não modificam os documentos analisados;
8. o garbage collector não exclui arquivos automaticamente;
9. dependências circulares entre produto e harness são proibidas.

## Fluxo de mudança

```mermaid
flowchart TD
    A[Receber objetivo] --> B[Ler AGENTS.md]
    B --> C[Consultar arquitetura, regras e padrões]
    C --> D{Mudança relevante?}

    D -- Arquitetural ou estrutural --> E[Criar RFC]
    E --> F{Aprovada?}
    F -- Não --> G[Revisar ou encerrar]
    F -- Sim --> H[Criar ExecPlan quando necessário]

    D -- Local e delimitada --> H
    H --> I[Implementar]
    I --> J[Executar sensors]
    J --> K{Aprovado?}
    K -- Não --> I
    K -- Sim --> L[Revisão humana]
    L --> M[Concluir]
    M --> N[Mover ExecPlan para completed]
```

**Invariante arquitetural:** mudanças simples não exigem burocracia artificial.

**Invariante arquitetural:** mudanças estruturais relevantes não devem surgir acidentalmente durante a implementação.

## Fluxo do garbage collector

```mermaid
flowchart LR
    R[Regras] --> S[Scan]
    E[Exceções] --> S
    S --> I[Inventário]
    I --> P[Relatório]
    P --> H[Revisão humana]
    H --> D{Decisão}
    D -- Manter --> X[Registrar exceção ou nenhuma ação]
    D -- Remover --> Y[Mudança separada e revisável]
```

**Invariante arquitetural:** o garbage collector identifica candidatos; uma pessoa decide sobre a exclusão.

## Fronteiras arquiteturais

### Produto e harness

O produto vive em `src/project_name/`.

O harness vive principalmente em documentos, scripts, testes, configurações e workflows.

Essa separação permite evoluir as ferramentas sem acoplar a lógica do produto ao ambiente dos agentes.

### Proposta e execução

RFCs registram intenção, justificativa e decisão.

ExecPlans registram etapas, progresso e verificações.

Uma RFC pode originar um ou mais ExecPlans. Um ExecPlan não deve reabrir silenciosamente decisões já aprovadas.

### Configuração e mecanismo

Arquivos YAML definem regras e exceções configuráveis.

Módulos Python implementam o mecanismo que interpreta essas configurações.

**Invariante arquitetural:** valores configuráveis não devem ser duplicados como constantes espalhadas pelo código.

### Observação e modificação

Validadores, scanners, inventários e relatórios observam o repositório.

Alterações no repositório acontecem em mudanças explícitas, testadas e revisadas.

## Preocupações transversais

### Testes e qualidade

A ordem recomendada das verificações é:

1. formatação e lint;
2. verificação de tipos;
3. validadores estruturais;
4. testes unitários;
5. testes de integração, quando existirem.

**Invariante arquitetural:** toda invariante determinística deve possuir um sensor correspondente quando isso for viável.

### Tratamento de erros

Erros devem informar:

- operação executada;
- arquivo afetado;
- regra violada;
- correção esperada;
- código de saída apropriado.

**Invariante arquitetural:** erros não são ignorados silenciosamente.

### Logging

O padrão é definido em `docs/standards/logging.md`.

Logs devem permitir identificar início, fim, quantidade de itens, avisos, falhas e artefatos gerados.

**Invariante arquitetural:** logs não expõem segredos ou dados sensíveis.

### Caminhos e portabilidade

Caminhos devem ser construídos com APIs apropriadas, sem concatenação manual dependente de Windows ou Linux.

**Invariante arquitetural:** ferramentas não dependem do diretório atual quando a raiz do repositório puder ser determinada explicitamente.

### Reprodutibilidade

`.python-version`, `pyproject.toml` e `uv.lock` definem o ambiente esperado.

**Invariante arquitetural:** uma nova cópia do repositório deve conseguir instalar dependências e executar as verificações sem configuração oculta.

### Segurança operacional

Ações destrutivas exigem intenção explícita, revisão humana e alteração versionada.

**Invariante arquitetural:** nenhuma execução automática do garbage collector possui autorização implícita para excluir arquivos.

## Evolução da arquitetura

Este documento deve ser atualizado quando mudar:

- a responsabilidade de um diretório;
- a direção de uma dependência;
- a fronteira entre produto e harness;
- o fluxo de RFCs e ExecPlans;
- o comportamento de segurança do garbage collector;
- um ponto de entrada;
- uma verificação obrigatória.

Quando a alteração for arquitetural, atualize também
`docs/c4_model/README.md` para representar o novo estado vigente.

Detalhes locais, nomes de funções e decisões temporárias normalmente não exigem alteração neste arquivo.

Quando houver conflito entre documentação e implementação:

1. verificar se o código violou a arquitetura;
2. verificar se a arquitetura mudou intencionalmente;
3. criar ou atualizar uma RFC quando necessário;
4. corrigir o código ou este documento;
5. adicionar um sensor para evitar a repetição.

## Resumo das invariantes

- `AGENTS.md` é um índice;
- `docs/` é o sistema de registro;
- o C4 Model representa visualmente a arquitetura vigente;
- regras de negócio ficam separadas da arquitetura;
- RFCs são o mecanismo oficial para propostas relevantes;
- RFCs explicam decisões; ExecPlans conduzem execuções;
- `src/project_name/` contém o produto;
- `scripts/` contém ferramentas do harness;
- o produto não depende do harness;
- validadores são somente leitura;
- o garbage collector reporta candidatos, mas não exclui arquivos;
- exceções são declaradas em YAML;
- inventários e relatórios são derivados;
- workflows orquestram comandos existentes;
- testes são reproduzíveis;
- mudanças destrutivas exigem revisão humana.
