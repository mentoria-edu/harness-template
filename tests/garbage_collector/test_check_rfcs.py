"""Testes do validador estrutural de RFCs."""

from pathlib import Path

from scripts.validators.check_rfcs import find_rfc_issues

SECTIONS = """
## Resumo

Resumo.

## Estado deste documento

Rascunho.

## Contexto e problema

Contexto.

## Objetivos

Objetivos.

## Não objetivos

Não objetivos.

## Convenções e terminologia

Sem termos adicionais.

## Requisitos

Requisitos.

## Proposta

Proposta.

## Alternativas consideradas

Manter o estado atual.

## Impactos e consequências

Impactos.

## Segurança e privacidade

Sem impacto.

## Compatibilidade e migração

Sem impacto.

## Validação e critérios de aceitação

Critérios.

## Questões em aberto

Nenhuma.

## Decisão

Pendente.

## Referências

Nenhuma.
"""


def _rfc(identifier: str = "RFC-0001") -> str:
    return f"""---
id: {identifier}
title: Validação estrutural
category: standards-track
status: draft
authors:
  - Codex
reviewers: []
created: 2026-07-30
updated: 2026-07-30
decision_date: null
implementation_status: not-started
exec_plans: []
updates: []
obsoletes: []
superseded_by: null
---

# Validação estrutural
{SECTIONS}
"""


def test_valid_rfc_is_accepted(tmp_path: Path) -> None:
    directory = tmp_path / "docs/rfcs"
    directory.mkdir(parents=True)
    (directory / "RFC-0001-structural-validation.md").write_text(
        _rfc(),
        encoding="utf-8",
    )

    assert find_rfc_issues(tmp_path) == ()


def test_missing_directory_is_reported(tmp_path: Path) -> None:
    assert find_rfc_issues(tmp_path) == (
        "Diretório obrigatório ausente: docs/rfcs",
    )


def test_filename_id_and_required_sections_are_validated(
    tmp_path: Path,
) -> None:
    directory = tmp_path / "docs/rfcs"
    directory.mkdir(parents=True)
    (directory / "invalid_name.md").write_text(
        _rfc("RFC-0002").replace(SECTIONS, ""),
        encoding="utf-8",
    )

    issues = find_rfc_issues(tmp_path)

    assert any("nome de arquivo inválido" in issue for issue in issues)
    assert any("campo id deve ser RFC-NNNN" in issue for issue in issues)
    assert any("seção obrigatória ausente" in issue for issue in issues)


def test_invalid_enum_and_conflicting_relations_are_reported(
    tmp_path: Path,
) -> None:
    directory = tmp_path / "docs/rfcs"
    directory.mkdir(parents=True)
    content = (
        _rfc()
        .replace("category: standards-track", "category: unknown")
        .replace(
            "updates: []",
            "updates: [RFC-0002]\nobsoletes: [RFC-0002]",
        )
        .replace("obsoletes: []\n", "")
    )
    (directory / "RFC-0001-structural-validation.md").write_text(
        content,
        encoding="utf-8",
    )

    issues = find_rfc_issues(tmp_path)

    assert any("category possui valor inválido" in issue for issue in issues)
    assert any(
        "não pode estar em updates e obsoletes" in issue for issue in issues
    )


def test_accepted_rfc_requires_decision_date(tmp_path: Path) -> None:
    directory = tmp_path / "docs/rfcs"
    directory.mkdir(parents=True)
    content = _rfc().replace("status: draft", "status: accepted")
    (directory / "RFC-0001-structural-validation.md").write_text(
        content,
        encoding="utf-8",
    )

    issues = find_rfc_issues(tmp_path)

    assert any(
        "estado accepted exige decision_date" in issue for issue in issues
    )
