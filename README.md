# Python Project Template

Template para projetos Python com `src-layout`, decisões registradas por RFC,
ExecPlans rastreáveis, padrões técnicos, validações locais e ferramentas
seguras de manutenção.

O repositório separa o produto, que nasce em `src/`, do harness de
desenvolvimento formado por documentação, scripts, testes e automações. O
[mapa arquitetural](ARCHITECTURE.md) define as fronteiras; este README explica
como usar e localizar cada parte.

## Criar um projeto derivado

1. Renomeie `src/project_name/` para o nome importável do pacote.
2. Atualize `project.name` e os metadados em `pyproject.toml`.
3. Configure `.github/CODEOWNERS`.
4. Se desejar notificações, configure o secret usado por
   `.github/workflows/notify.yml`.
5. Instale o ambiente:

```bash
uv sync --locked --group dev
```

## Árvore do template

```text
harness-template/
├── .github/
│   ├── workflows/
│   │   └── notify.yml
│   └── CODEOWNERS
├── docs/
│   ├── business_rules/
│   │   └── README.md
│   ├── c4_model/
│   │   └── README.md
│   ├── exec_plans/
│   │   ├── src/
│   │   │   └── project_name/
│   │   │       ├── active/
│   │   │       └── completed/
│   │   ├── tests/{active,completed}/
│   │   ├── docs/{active,completed}/
│   │   ├── scripts/{active,completed}/
│   │   ├── config/{active,completed}/
│   │   ├── ci/{active,completed}/
│   │   ├── dependencies/{active,completed}/
│   │   └── README.md
│   ├── garbage_collector/
│   │   ├── exceptions/active_exceptions.yml
│   │   ├── inventory/history/
│   │   ├── reports/README.md
│   │   ├── rules/default_rules.yml
│   │   ├── README.md
│   │   └── schedule.md
│   ├── rfcs/
│   │   └── README.md
│   ├── standards/
│   │   ├── README.md
│   │   ├── code_style.md
│   │   ├── documentation.md
│   │   ├── logging.md
│   │   └── testing.md
│   └── README.md
├── scripts/
│   ├── garbage_collector/
│   │   ├── __init__.py
│   │   ├── __main__.py
│   │   ├── cli.py
│   │   ├── configuration.py
│   │   ├── inventory.py
│   │   ├── models.py
│   │   ├── output_paths.py
│   │   ├── report.py
│   │   ├── rules.py
│   │   ├── scan.py
│   │   └── README.md
│   ├── validators/
│   │   ├── __init__.py
│   │   ├── check_exec_plans.py
│   │   ├── check_rfcs.py
│   │   └── README.md
│   ├── __init__.py
│   └── README.md
├── src/
│   └── project_name/
│       └── __init__.py
├── tests/
│   ├── garbage_collector/
│   │   ├── __init__.py
│   │   ├── helpers.py
│   │   ├── test_check_exec_plans.py
│   │   ├── test_check_rfcs.py
│   │   ├── test_cli.py
│   │   ├── test_configuration.py
│   │   ├── test_inventory_report.py
│   │   └── test_scan.py
│   ├── unit/
│   └── __init__.py
├── .gitignore
├── .python-version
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

Diretórios vazios de ExecPlans e saídas históricas contêm `.gitkeep`. Esses
arquivos não possuem conteúdo: existem para que o Git preserve a estrutura.

## Arquivos da raiz

| Caminho | Utilidade |
|---|---|
| [AGENTS.md](AGENTS.md) | Ponto de entrada operacional para agentes e contribuidores. Resume estrutura, fluxo, comandos e limites de segurança. |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Fonte de verdade sobre componentes, dependências, fronteiras e invariantes atuais. |
| [PLAN.md](PLAN.md) | Padrão normativo para criar, executar, atualizar e concluir ExecPlans. |
| [RFC.md](RFC.md) | Padrão normativo para propor, revisar, aceitar, rejeitar e substituir decisões relevantes. |
| [estrutura-execplans.md](estrutura-execplans.md) | Resumo visual da localização, identificação e transição dos ExecPlans. |
| [estrutura_sugerida.md](estrutura_sugerida.md) | Visão compacta da estrutura esperada para projetos derivados. |
| [pyproject.toml](pyproject.toml) | Metadados do pacote, versão mínima do Python, dependências e configuração de Ruff, Pytest, Mypy, setuptools, uv e Harness. |
| [uv.lock](uv.lock) | Resolução exata e reproduzível das dependências declaradas. |
| [.python-version](.python-version) | Versão de Python esperada pelas ferramentas locais. |
| [.gitignore](.gitignore) | Exclui ambientes virtuais, caches, cobertura, builds e metadados gerados. |
| `README.md` | Guia de entrada e inventário navegável do próprio repositório. |

## `.github/`

| Caminho | Utilidade |
|---|---|
| [.github/CODEOWNERS](.github/CODEOWNERS) | Modelo para definir responsáveis por revisão; começa comentado e precisa ser configurado no projeto derivado. |
| [.github/workflows/notify.yml](.github/workflows/notify.yml) | Envia uma notificação de pull request quando o webhook necessário estiver configurado. Não contém regras de produto. |

## `docs/`

[docs/README.md](docs/README.md) é o índice das áreas documentais. O diretório
é o sistema de registro do projeto: regras, decisões, planos, padrões,
arquitetura C4 e artefatos controlados de manutenção.

### Regras de negócio e modelo C4

| Caminho | Utilidade |
|---|---|
| [docs/business_rules/README.md](docs/business_rules/README.md) | Explica onde registrar comportamentos, exemplos e exceções do domínio. |
| [docs/c4_model/README.md](docs/c4_model/README.md) | Representa o estado atual nos níveis de contexto, contêineres e componentes do C4 Model. |

### ExecPlans

[docs/exec_plans/README.md](docs/exec_plans/README.md) resume as convenções
locais. [PLAN.md](PLAN.md) permanece como padrão completo.

| Categoria | Utilidade |
|---|---|
| `src/<package>/` | Planos cujo impacto principal está em um pacote instalável. `project_name/` é o pacote inicial do template. |
| `tests/` | Planos de testes, fixtures e infraestrutura de teste. |
| `docs/` | Planos de documentação técnica, funcional ou operacional. |
| `scripts/` | Planos de ferramentas e automações locais. |
| `config/` | Planos de configuração do projeto e das ferramentas. |
| `ci/` | Planos de automações da plataforma e integração contínua. |
| `dependencies/` | Planos de manifestos, lockfiles e bibliotecas. |

Cada categoria possui `active/` para trabalho em andamento e `completed/`
para histórico concluído. Cada diretório vazio contém `.gitkeep`. Arquivos de
plano usam nomes como `EP-0007-01-rfc-structural-validation.md`.

### RFCs

[docs/rfcs/README.md](docs/rfcs/README.md) explica o uso local. Cada proposta
concreta fica diretamente nesse diretório, usa o padrão
`RFC-NNNN-titulo-curto.md` e segue [RFC.md](RFC.md).

### Padrões técnicos

| Caminho | Utilidade |
|---|---|
| [docs/standards/README.md](docs/standards/README.md) | Índice dos padrões transversais. |
| [code_style.md](docs/standards/code_style.md) | Regras de nomes, tipos, docstrings Google, funções, módulos, exceções e formatação. |
| [documentation.md](docs/standards/documentation.md) | Organização, nomenclatura e manutenção da documentação. |
| [logging.md](docs/standards/logging.md) | Conteúdo, níveis, estrutura e proteção de dados em logs. |
| [testing.md](docs/standards/testing.md) | Estratégia de testes, isolamento, composição, organização e comandos. |

### Garbage Collector: configuração e saídas

| Caminho | Utilidade |
|---|---|
| [docs/garbage_collector/README.md](docs/garbage_collector/README.md) | Interface, códigos de saída, segurança e destinos permitidos do coletor. |
| [rules/default_rules.yml](docs/garbage_collector/rules/default_rules.yml) | Regras declarativas para localizar ExecPlans antigos, temporários versionados e relatórios antigos. |
| [exceptions/active_exceptions.yml](docs/garbage_collector/exceptions/active_exceptions.yml) | Exceções explícitas, justificadas e removíveis às regras. |
| [schedule.md](docs/garbage_collector/schedule.md) | Frequência e comandos recomendados para execução. |
| [reports/README.md](docs/garbage_collector/reports/README.md) | Explica os relatórios diários destinados à revisão humana. |
| `inventory/history/.gitkeep` | Preserva o diretório de inventários históricos antes da primeira execução. |
| `reports/.gitkeep` | Preserva o diretório de relatórios antes da primeira execução. |

`inventory/inventory.yml`, arquivos `inventory/history/*.yml` e
`reports/*_scan.md` são derivados. Eles aparecem quando os comandos
correspondentes são executados; o template não inclui resultados herdados.

## `scripts/`

[scripts/README.md](scripts/README.md) define o limite desta área.
`scripts/__init__.py` permite executar os utilitários como módulos Python. O
produto em `src/` nunca depende deles.

### `scripts/garbage_collector/`

| Arquivo | Utilidade |
|---|---|
| [README.md](scripts/garbage_collector/README.md) | Visão interna e comando de ajuda do coletor. |
| `__init__.py` | Identifica o pacote do coletor. |
| `__main__.py` | Entrada de `python -m scripts.garbage_collector`. |
| `cli.py` | Processa argumentos, orquestra subcomandos e converte resultados em códigos de saída. |
| `configuration.py` | Carrega e valida regras e exceções YAML sem permitir caminhos inseguros. |
| `models.py` | Define modelos imutáveis de regras, candidatos, evidências, inventários e relatórios. |
| `rules.py` | Aplica filtros declarativos de caminho, extensão, padrão, rastreamento e idade. |
| `scan.py` | Enumera caminhos via Git e produz candidatos ordenados sem modificar arquivos. |
| `inventory.py` | Serializa, valida e grava o inventário atual e seu histórico. |
| `report.py` | Renderiza e grava relatórios de candidatos ou erros de configuração. |
| `output_paths.py` | Restringe escritas aos destinos permitidos e usa operações atômicas ou exclusivas. |

### `scripts/validators/`

| Arquivo | Utilidade |
|---|---|
| [README.md](scripts/validators/README.md) | Comandos e responsabilidade dos validadores. |
| `__init__.py` | Identifica o pacote de validadores. |
| `check_exec_plans.py` | Valida árvore, nomes, IDs, RFC vinculada, timestamps, estado e seções dos ExecPlans. |
| `check_rfcs.py` | Valida nomes, metadados, relações, referências e seções obrigatórias das RFCs. |

## `src/`

`src/` contém exclusivamente código Python instalável:

| Caminho | Utilidade |
|---|---|
| `src/project_name/` | Pacote marcador que deve ser renomeado no projeto derivado. |
| `src/project_name/__init__.py` | Inicializa o pacote e documenta sua natureza substituível. |

Novos módulos de produto pertencem ao pacote real criado a partir desse
marcador. Eles não devem importar `scripts/` ou depender de resultados do
Garbage Collector.

## `tests/`

`tests/__init__.py` identifica o pacote de testes. `tests/unit/.gitkeep`
preserva o diretório reservado aos testes do produto.

| Arquivo | Utilidade |
|---|---|
| `tests/garbage_collector/__init__.py` | Identifica o pacote de testes das ferramentas. |
| `helpers.py` | Fakes, relógio fixo e fábricas de configuração compartilhadas. |
| `test_cli.py` | Testa subcomandos, saídas gravadas, limiares e códigos de erro. |
| `test_configuration.py` | Testa carregamento, normalização e rejeição de YAML inválido ou inseguro. |
| `test_scan.py` | Testa filtros, exceções, idade, ordenação, recursão e ausência de modificação. |
| `test_inventory_report.py` | Testa serialização, validação, histórico e destinos de relatórios. |
| `test_check_exec_plans.py` | Testa estrutura, identificação, RFC, estado e seções de ExecPlans. |
| `test_check_rfcs.py` | Testa estrutura, metadados, estados e relações das RFCs. |

## Comandos de qualidade

```bash
uv run --group dev ruff check .
uv run --group dev ruff format --check .
uv run --group dev mypy
uv run --group dev pytest
uv run python -m scripts.validators.check_exec_plans
uv run python -m scripts.validators.check_rfcs
```

## Garbage Collector

Uma varredura somente leitura:

```bash
uv run python -m scripts.garbage_collector scan
```

Uma execução que atualiza inventário, cria histórico e gera relatório:

```bash
uv run python -m scripts.garbage_collector check
```

O coletor nunca exclui, move ou renomeia candidatos. A decisão permanece
humana e deve ser aplicada em uma alteração separada e revisável.

## Arquivos locais e gerados

Os itens abaixo podem existir em um ambiente de desenvolvimento, mas não
fazem parte do conteúdo mantido pelo template:

- `.git/`: metadados locais de versionamento, administrados pelo próprio Git;
- `.venv/`: ambiente virtual;
- `__pycache__/` e `*.pyc`: bytecode Python;
- `.pytest_cache/`, `.ruff_cache/` e `.mypy_cache/`: caches de ferramentas;
- `.coverage` e `coverage.xml`: resultados de cobertura;
- `*.egg-info/`, `build/` e `dist/`: metadados e artefatos de empacotamento.

Os artefatos gerados são descartáveis e estão cobertos por
[.gitignore](.gitignore); `.git/` é reservado pelo sistema de versionamento.
