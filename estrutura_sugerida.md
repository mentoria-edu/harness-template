# Estrutura sugerida para projetos derivados

```text
<project_name>/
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
│   │   ├── src/<package>/{active,completed}/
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
│   │   ├── reports/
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
│   ├── validators/
│   ├── __init__.py
│   └── README.md
├── src/
│   └── project_name/
│       └── __init__.py
├── tests/
│   ├── garbage_collector/
│   ├── unit/
│   └── __init__.py
├── .gitignore
├── .python-version
├── AGENTS.md
├── ARCHITECTURE.md
├── PLAN.md
├── README.md
├── RFC.md
├── pyproject.toml
└── uv.lock
```

O pacote `project_name` é um marcador substituível. Código instalável fica
sempre em `src/<package>/`; scripts locais de manutenção ficam em `scripts/`
e nunca em `tools/`. RFCs registram decisões em `docs/rfcs/`, enquanto os
ExecPlans descrevem sua execução conforme `PLAN.md`.
