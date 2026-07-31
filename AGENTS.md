# Repository Guidelines

## Estrutura

O código instalável fica em `src/<package>/`, os testes em `tests/`, os
scripts de manutenção em `scripts/` e a documentação em `docs/`. Não crie
`tools/`. Leia `ARCHITECTURE.md` antes de adicionar módulos.

RFCs ficam em `docs/rfcs/` e seguem `RFC.md`. ExecPlans ficam na categoria
adequada abaixo de `docs/exec_plans/`, seguem `PLAN.md` e usam nomes como
`EP-0007-01-rfc-structural-validation.md`.

Mudanças arquiteturais aceitas devem manter sincronizados `ARCHITECTURE.md` e
`docs/c4_model/README.md`.

## Fluxo de trabalho

Comece mudanças relevantes por uma RFC quando houver decisão arquitetural a
ser tomada. Depois da aceitação, associe os ExecPlans pelo campo `rfc`.
Planos ativos usam `completed_at: null`; ao concluir, registre o timestamp e
mova o arquivo para o diretório `completed/` equivalente.

## Qualidade

Use Python 3.14.5 ou superior, anotações nos pontos públicos e nomes
específicos. Antes de concluir uma alteração, execute:

```bash
uv run --group dev ruff check .
uv run --group dev ruff format --check .
uv run --group dev mypy
uv run --group dev pytest
uv run python -m scripts.validators.check_exec_plans
uv run python -m scripts.validators.check_rfcs
```

O Garbage Collector é executado com
`uv run python -m scripts.garbage_collector check`. Ele identifica candidatos
à revisão e nunca exclui ou move arquivos.

## Segurança

Testes não dependem de rede ou serviços externos. Não registre segredos,
tokens, credenciais, dados pessoais, inventários gerados localmente ou caches.
