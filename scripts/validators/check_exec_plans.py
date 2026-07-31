"""Valida a organização e o conteúdo mínimo dos ExecPlans."""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path
from typing import cast

import yaml

EXEC_PLAN_ROOT = Path("docs/exec_plans")
STATES = frozenset({"active", "completed"})
NON_SOURCE_CATEGORIES = (
    "tests",
    "docs",
    "scripts",
    "config",
    "ci",
    "dependencies",
)
EXEC_PLAN_DIRECTORIES = tuple(
    EXEC_PLAN_ROOT / category / state
    for category in NON_SOURCE_CATEGORIES
    for state in sorted(STATES)
)
FILENAME = re.compile(
    r"EP-(?P<group>\d{4,})-(?P<sequence>\d{2,})-"
    r"(?P<title>[a-z0-9]+(?:-[a-z0-9]+)*)\.md"
)
RFC_ID = re.compile(r"RFC-(?P<number>\d{4,})")
TIMESTAMP = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}Z")
REQUIRED_SECTIONS = (
    "## Progresso",
    "## Surpresas e Descobertas",
    "## Registro de Decisões",
    "## Resultados e Retrospectiva",
)


def find_missing_directories(root: Path) -> tuple[Path, ...]:
    """Retorna os diretórios fixos obrigatórios ausentes."""
    source_root = root / EXEC_PLAN_ROOT / "src"
    required = (EXEC_PLAN_ROOT / "src", *EXEC_PLAN_DIRECTORIES)
    missing = [path for path in required if not (root / path).is_dir()]
    if source_root.is_dir() and not any(
        _is_source_package_directory(path)
        for path in source_root.iterdir()
        if path.is_dir()
    ):
        missing.append(EXEC_PLAN_ROOT / "src/<package>/{active,completed}")
    return tuple(missing)


def find_plan_issues(root: Path) -> tuple[str, ...]:
    """Retorna violações verificáveis da convenção de ExecPlans."""
    issues = [
        f"Diretório obrigatório ausente: {path}"
        for path in find_missing_directories(root)
    ]
    plan_root = root / EXEC_PLAN_ROOT
    if not plan_root.is_dir():
        return tuple(issues)

    identifiers: dict[str, Path] = {}
    for plan_path in sorted(plan_root.rglob("*.md")):
        if plan_path == plan_root / "README.md":
            continue
        issues.extend(find_file_issues(root, plan_path, identifiers))
    return tuple(issues)


def find_file_issues(
    root: Path,
    plan_path: Path,
    identifiers: dict[str, Path] | None = None,
) -> tuple[str, ...]:
    """Retorna violações de caminho, metadados e conteúdo de um ExecPlan."""
    relative_path = plan_path.relative_to(root)
    issues: list[str] = []
    state = _path_state(relative_path, issues)
    match = FILENAME.fullmatch(plan_path.name)
    if match is None:
        issues.append(f"{relative_path}: nome de arquivo inválido.")

    try:
        content = plan_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        return (*issues, f"{relative_path}: não foi possível ler: {error}")

    document = _front_matter(content, relative_path, issues)
    if document is not None:
        _metadata_issues(
            root,
            relative_path,
            document,
            match,
            state,
            identifiers if identifiers is not None else {},
            issues,
        )
    issues.extend(
        f"{relative_path}: seção obrigatória ausente: {section}"
        for section in REQUIRED_SECTIONS
        if section not in content
    )
    if "```" in content:
        issues.append(
            f"{relative_path}: não use blocos de código delimitados."
        )
    return tuple(issues)


def _is_source_package_directory(path: Path) -> bool:
    return (path / "active").is_dir() and (path / "completed").is_dir()


def _path_state(relative_path: Path, issues: list[str]) -> str | None:
    parts = relative_path.parts
    valid = False
    state: str | None = None
    if len(parts) == 5 and parts[:2] == ("docs", "exec_plans"):
        category, candidate_state = parts[2], parts[3]
        valid = category in NON_SOURCE_CATEGORIES
        state = candidate_state
    elif (
        len(parts) == 6
        and parts[:3] == ("docs", "exec_plans", "src")
        and parts[3]
    ):
        state = parts[4]
        valid = True
    if not valid or state not in STATES:
        issues.append(f"{relative_path}: caminho de ExecPlan inválido.")
        return None
    return state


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
    root: Path,
    path: Path,
    document: dict[object, object],
    filename: re.Match[str] | None,
    state: str | None,
    identifiers: dict[str, Path],
    issues: list[str],
) -> None:
    identifier = document.get("id")
    expected_id = None
    if filename is not None:
        expected_id = f"EP-{filename['group']}-{filename['sequence']}"
    if not isinstance(identifier, str) or expected_id != identifier:
        issues.append(f"{path}: campo id deve ser {expected_id or 'válido'}.")
    elif identifier in identifiers:
        issues.append(
            f"{path}: id duplicado {identifier}; "
            f"primeiro uso em {identifiers[identifier]}."
        )
    else:
        identifiers[identifier] = path

    rfc = document.get("rfc")
    if rfc is not None:
        rfc_match = RFC_ID.fullmatch(rfc) if isinstance(rfc, str) else None
        if rfc_match is None:
            issues.append(f"{path}: campo rfc deve ser RFC-NNNN ou null.")
        elif filename is not None:
            if rfc_match["number"] != filename["group"]:
                issues.append(f"{path}: grupo do EP deve coincidir com {rfc}.")
            if not tuple((root / "docs/rfcs").glob(f"{rfc}-*.md")):
                issues.append(f"{path}: RFC referenciada não existe: {rfc}.")

    started = _timestamp(
        document.get("started_at"), "started_at", path, issues
    )
    completed = document.get("completed_at")
    completed_time = None
    if completed is not None:
        completed_time = _timestamp(completed, "completed_at", path, issues)
    if state == "active" and completed is not None:
        issues.append(f"{path}: plano ativo deve usar completed_at: null.")
    if state == "completed" and completed is None:
        issues.append(f"{path}: plano concluído deve registrar completed_at.")
    if (
        started is not None
        and completed_time is not None
        and completed_time < started
    ):
        issues.append(f"{path}: completed_at não pode anteceder started_at.")


def _timestamp(
    value: object, field: str, path: Path, issues: list[str]
) -> datetime | None:
    if not isinstance(value, str) or TIMESTAMP.fullmatch(value) is None:
        issues.append(f"{path}: {field} deve usar YYYY-MM-DDTHH:MMZ em UTC.")
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%dT%H:%MZ")
    except ValueError:
        issues.append(f"{path}: {field} contém data ou hora inválida.")
        return None


def main() -> int:
    """Executa a validação e retorna um código de saída convencional."""
    issues = find_plan_issues(Path.cwd())
    if not issues:
        print("ExecPlans: estrutura válida.")
        return 0
    for issue in issues:
        print(issue)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
