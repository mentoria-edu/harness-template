"""Testes do validador estrutural de ExecPlans."""

from pathlib import Path

from scripts.validators.check_exec_plans import (
    NON_SOURCE_CATEGORIES,
    find_plan_issues,
)

SECTIONS = """
## Progresso

- [ ] Trabalho pendente.

## Surpresas e Descobertas

Nenhuma.

## Registro de Decisões

Nenhuma.

## Resultados e Retrospectiva

Pendente.
"""


def _create_structure(root: Path) -> None:
    for category in NON_SOURCE_CATEGORIES:
        (root / f"docs/exec_plans/{category}/active").mkdir(parents=True)
        (root / f"docs/exec_plans/{category}/completed").mkdir(parents=True)
    (root / "docs/exec_plans/src/project_name/active").mkdir(parents=True)
    (root / "docs/exec_plans/src/project_name/completed").mkdir(parents=True)
    (root / "docs/rfcs").mkdir(parents=True)


def _plan(
    identifier: str = "EP-0001-01",
    *,
    rfc: str = "null",
    completed_at: str = "null",
) -> str:
    return f"""---
id: {identifier}
rfc: {rfc}
started_at: "2026-07-30T14:00Z"
completed_at: {completed_at}
---

# Plano
{SECTIONS}
"""


def test_valid_standalone_plan_is_accepted(tmp_path: Path) -> None:
    _create_structure(tmp_path)
    path = (
        tmp_path
        / "docs/exec_plans/scripts/active/EP-0001-01-update-validator.md"
    )
    path.write_text(_plan(), encoding="utf-8")

    assert find_plan_issues(tmp_path) == ()


def test_source_plan_requires_package_segment(tmp_path: Path) -> None:
    _create_structure(tmp_path)
    path = tmp_path / "docs/exec_plans/src/active/EP-0001-01-invalid.md"
    path.parent.mkdir(parents=True)
    path.write_text(_plan(), encoding="utf-8")

    issues = find_plan_issues(tmp_path)

    assert any("caminho de ExecPlan inválido" in issue for issue in issues)


def test_linked_plan_requires_matching_existing_rfc(tmp_path: Path) -> None:
    _create_structure(tmp_path)
    path = (
        tmp_path / "docs/exec_plans/docs/active/"
        "EP-0007-01-rfc-structural-validation.md"
    )
    path.write_text(_plan("EP-0007-01", rfc="RFC-0007"), encoding="utf-8")

    issues = find_plan_issues(tmp_path)
    assert any("RFC referenciada não existe" in issue for issue in issues)

    (tmp_path / "docs/rfcs/RFC-0007-structural-validation.md").touch()
    assert find_plan_issues(tmp_path) == ()


def test_completed_plan_requires_completion_timestamp(
    tmp_path: Path,
) -> None:
    _create_structure(tmp_path)
    path = (
        tmp_path / "docs/exec_plans/config/completed/EP-0002-01-lock-python.md"
    )
    path.write_text(_plan("EP-0002-01"), encoding="utf-8")

    issues = find_plan_issues(tmp_path)

    assert any("deve registrar completed_at" in issue for issue in issues)


def test_duplicate_ids_and_missing_sections_are_reported(
    tmp_path: Path,
) -> None:
    _create_structure(tmp_path)
    first = tmp_path / "docs/exec_plans/docs/active/EP-0003-01-first-plan.md"
    second = (
        tmp_path / "docs/exec_plans/tests/active/EP-0003-01-second-plan.md"
    )
    first.write_text(_plan("EP-0003-01"), encoding="utf-8")
    second.write_text(
        _plan("EP-0003-01").replace(SECTIONS, ""),
        encoding="utf-8",
    )

    issues = find_plan_issues(tmp_path)

    assert any("id duplicado EP-0003-01" in issue for issue in issues)
    assert any("seção obrigatória ausente" in issue for issue in issues)


def test_invalid_filename_and_timestamp_are_reported(tmp_path: Path) -> None:
    _create_structure(tmp_path)
    path = tmp_path / "docs/exec_plans/ci/active/invalid_name.md"
    path.write_text(
        _plan().replace("2026-07-30T14:00Z", "30/07/2026"),
        encoding="utf-8",
    )

    issues = find_plan_issues(tmp_path)

    assert any("nome de arquivo inválido" in issue for issue in issues)
    assert any("started_at deve usar" in issue for issue in issues)
