"""Valida nomes, metadados e seções obrigatórias das RFCs."""

from __future__ import annotations

import re
from datetime import date
from pathlib import Path
from typing import cast

import yaml

RFC_ROOT = Path("docs/rfcs")
FILENAME = re.compile(
    r"(?P<id>RFC-(?P<number>\d{4,}))-"
    r"(?P<title>[a-z0-9]+(?:-[a-z0-9]+)*)\.md"
)
RFC_ID = re.compile(r"RFC-\d{4,}")
EP_ID = re.compile(r"EP-\d{4,}-\d{2,}")
CATEGORIES = frozenset({
    "standards-track",
    "best-current-practice",
    "informational",
    "experimental",
})
STATUSES = frozenset({
    "draft",
    "under-review",
    "accepted",
    "rejected",
    "withdrawn",
    "superseded",
})
IMPLEMENTATION_STATUSES = frozenset({
    "not-started",
    "active",
    "completed",
    "abandoned",
})
LIST_FIELDS = (
    "reviewers",
    "exec_plans",
    "updates",
    "obsoletes",
)
REQUIRED_FIELDS = (
    "id",
    "title",
    "category",
    "status",
    "authors",
    "reviewers",
    "created",
    "updated",
    "decision_date",
    "implementation_status",
    "exec_plans",
    "updates",
    "obsoletes",
    "superseded_by",
)
REQUIRED_SECTIONS = (
    "## Resumo",
    "## Estado deste documento",
    "## Contexto e problema",
    "## Objetivos",
    "## Não objetivos",
    "## Convenções e terminologia",
    "## Requisitos",
    "## Proposta",
    "## Alternativas consideradas",
    "## Impactos e consequências",
    "## Segurança e privacidade",
    "## Compatibilidade e migração",
    "## Validação e critérios de aceitação",
    "## Questões em aberto",
    "## Decisão",
    "## Referências",
)


def find_rfc_issues(root: Path) -> tuple[str, ...]:
    """Retorna todas as violações estruturais encontradas."""
    rfc_root = root / RFC_ROOT
    if not rfc_root.is_dir():
        return (f"Diretório obrigatório ausente: {RFC_ROOT}",)

    issues: list[str] = []
    identifiers: dict[str, Path] = {}
    documents: list[tuple[Path, dict[object, object]]] = []
    for path in sorted(rfc_root.glob("*.md")):
        if path.name == "README.md":
            continue
        document = _file_issues(root, path, identifiers, issues)
        if document is not None:
            documents.append((path.relative_to(root), document))
    _reference_issues(root, documents, issues)
    return tuple(issues)


def _file_issues(
    root: Path,
    path: Path,
    identifiers: dict[str, Path],
    issues: list[str],
) -> dict[object, object] | None:
    relative = path.relative_to(root)
    match = FILENAME.fullmatch(path.name)
    if match is None:
        issues.append(f"{relative}: nome de arquivo inválido.")
    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        issues.append(f"{relative}: não foi possível ler: {error}")
        return None
    document = _front_matter(content, relative, issues)
    if document is not None:
        _metadata_issues(relative, document, match, identifiers, issues)
    issues.extend(
        f"{relative}: seção obrigatória ausente: {section}"
        for section in REQUIRED_SECTIONS
        if section not in content
    )
    return document


def _front_matter(
    content: str, path: Path, issues: list[str]
) -> dict[object, object] | None:
    lines = content.splitlines()
    if not lines or lines[0] != "---":
        issues.append(f"{path}: cabeçalho YAML ausente.")
        return None
    try:
        end = lines.index("---", 1)
    except ValueError:
        issues.append(f"{path}: cabeçalho YAML não foi encerrado.")
        return None
    try:
        loaded = cast(object, yaml.safe_load("\n".join(lines[1:end])))
    except yaml.YAMLError as error:
        issues.append(f"{path}: cabeçalho YAML inválido: {error}.")
        return None
    if not isinstance(loaded, dict):
        issues.append(f"{path}: cabeçalho YAML deve ser um mapa.")
        return None
    return cast(dict[object, object], loaded)


def _metadata_issues(
    path: Path,
    document: dict[object, object],
    filename: re.Match[str] | None,
    identifiers: dict[str, Path],
    issues: list[str],
) -> None:
    for field in REQUIRED_FIELDS:
        if field not in document:
            issues.append(f"{path}: metadado obrigatório ausente: {field}.")

    identifier = document.get("id")
    expected = filename["id"] if filename is not None else None
    if not isinstance(identifier, str) or identifier != expected:
        issues.append(f"{path}: campo id deve ser {expected or 'RFC-NNNN'}.")
    elif identifier in identifiers:
        issues.append(
            f"{path}: id duplicado {identifier}; "
            f"primeiro uso em {identifiers[identifier]}."
        )
    else:
        identifiers[identifier] = path

    _non_empty_text(document, "title", path, issues)
    _enum(document, "category", CATEGORIES, path, issues)
    status = _enum(document, "status", STATUSES, path, issues)
    _enum(
        document,
        "implementation_status",
        IMPLEMENTATION_STATUSES,
        path,
        issues,
    )
    _text_list(document.get("authors"), "authors", path, issues, required=True)
    for field in LIST_FIELDS:
        values = _text_list(document.get(field), field, path, issues)
        if values is None:
            continue
        pattern = EP_ID if field == "exec_plans" else RFC_ID
        for value in values:
            if pattern.fullmatch(value) is None:
                issues.append(f"{path}: {field} contém ID inválido: {value}.")

    _date_value(
        document.get("created"), "created", path, issues, nullable=False
    )
    _date_value(
        document.get("updated"), "updated", path, issues, nullable=False
    )
    decision = document.get("decision_date")
    _date_value(decision, "decision_date", path, issues, nullable=True)
    if status in {"accepted", "rejected", "superseded"} and decision is None:
        issues.append(f"{path}: estado {status} exige decision_date.")

    superseded = document.get("superseded_by")
    if superseded is not None and (
        not isinstance(superseded, str) or RFC_ID.fullmatch(superseded) is None
    ):
        issues.append(f"{path}: superseded_by deve ser RFC-NNNN ou null.")
    if status == "superseded" and superseded is None:
        issues.append(f"{path}: estado superseded exige superseded_by.")

    updates = _string_set(document.get("updates"))
    obsoletes = _string_set(document.get("obsoletes"))
    for repeated in sorted(updates.intersection(obsoletes)):
        issues.append(
            f"{path}: {repeated} não pode estar em updates e obsoletes."
        )


def _reference_issues(
    root: Path,
    documents: list[tuple[Path, dict[object, object]]],
    issues: list[str],
) -> None:
    rfc_ids = {
        value
        for _, document in documents
        if isinstance((value := document.get("id")), str)
    }
    ep_ids = _exec_plan_ids(root)
    for path, document in documents:
        references = (
            *_string_set(document.get("updates")),
            *_string_set(document.get("obsoletes")),
        )
        superseded = document.get("superseded_by")
        if isinstance(superseded, str):
            references = (*references, superseded)
        for reference in references:
            if reference not in rfc_ids:
                issues.append(
                    f"{path}: RFC referenciada não existe: {reference}."
                )
        for exec_plan in _string_set(document.get("exec_plans")):
            if exec_plan not in ep_ids:
                issues.append(
                    f"{path}: ExecPlan referenciado não existe: {exec_plan}."
                )


def _exec_plan_ids(root: Path) -> set[str]:
    identifiers: set[str] = set()
    for path in (root / "docs/exec_plans").rglob("EP-*.md"):
        match = re.match(r"(EP-\d{4,}-\d{2,})-", path.name)
        if match is not None:
            identifiers.add(match.group(1))
    return identifiers


def _non_empty_text(
    document: dict[object, object],
    field: str,
    path: Path,
    issues: list[str],
) -> None:
    value = document.get(field)
    if not isinstance(value, str) or not value.strip():
        issues.append(f"{path}: {field} deve ser texto não vazio.")


def _enum(
    document: dict[object, object],
    field: str,
    allowed: frozenset[str],
    path: Path,
    issues: list[str],
) -> str | None:
    value = document.get(field)
    if not isinstance(value, str) or value not in allowed:
        issues.append(f"{path}: {field} possui valor inválido: {value}.")
        return None
    return value


def _text_list(
    value: object,
    field: str,
    path: Path,
    issues: list[str],
    *,
    required: bool = False,
) -> tuple[str, ...] | None:
    if not isinstance(value, list) or (required and not value):
        issues.append(f"{path}: {field} deve ser lista de textos.")
        return None
    items = cast(list[object], value)
    if any(not isinstance(item, str) or not item.strip() for item in items):
        issues.append(f"{path}: {field} deve conter apenas textos não vazios.")
        return None
    return tuple(cast(str, item) for item in items)


def _date_value(
    value: object,
    field: str,
    path: Path,
    issues: list[str],
    *,
    nullable: bool,
) -> None:
    if value is None and nullable:
        return
    if isinstance(value, date):
        return
    if isinstance(value, str):
        try:
            date.fromisoformat(value)
            return
        except ValueError:
            pass
    issues.append(f"{path}: {field} deve usar YYYY-MM-DD.")


def _string_set(value: object) -> set[str]:
    if not isinstance(value, list):
        return set()
    return {
        item for item in cast(list[object], value) if isinstance(item, str)
    }


def main() -> int:
    """Executa a validação e retorna um código de saída convencional."""
    issues = find_rfc_issues(Path.cwd())
    if not issues:
        print("RFCs: estrutura válida.")
        return 0
    for issue in issues:
        print(issue)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
