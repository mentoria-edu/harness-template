# Estrutura de ExecPlans do Harness

## Objetivo

Organizar ExecPlans por área principal, pacote Python e estado do trabalho.
Cada plano possui um identificador composto estável, pode referenciar a RFC
que autorizou a mudança e registra no próprio arquivo quando foi iniciado e
concluído.

## Estrutura de diretórios

    docs/
    └── exec_plans/
        ├── src/
        │   └── package/
        │       ├── active/
        │       └── completed/
        ├── tests/
        │   ├── active/
        │   └── completed/
        ├── docs/
        │   ├── active/
        │   └── completed/
        ├── scripts/
        │   ├── active/
        │   └── completed/
        ├── config/
        │   ├── active/
        │   └── completed/
        ├── ci/
        │   ├── active/
        │   └── completed/
        └── dependencies/
            ├── active/
            └── completed/

Em `src/`, `package` é o pacote Python alterado, seguindo o layout
`src/<package>/`. Os nomes `root` e `cross_cutting` representam código
diretamente em `src/` e mudanças em vários pacotes, respectivamente.

Os demais tipos não possuem subpastas de pacote. Uma mudança que atravesse
mais de uma categoria usa a categoria de maior impacto e registra no corpo do
ExecPlan todos os outros caminhos afetados.

## Nome, ID e vínculo com RFC

Todo arquivo usa kebab-case e segue:

    EP-<grupo>-<sequência>-<nome-do-execplan>.md

`grupo` possui pelo menos quatro dígitos e `sequência` pelo menos dois. Os
campos podem crescer sem truncamento. Exemplo:

    EP-0007-01-rfc-structural-validation.md

O cabeçalho YAML obrigatório é:

    ---
    id: EP-0007-01
    rfc: RFC-0007
    started_at: "2026-07-30T14:00Z"
    completed_at: null
    ---

Quando `rfc` está preenchido, o grupo coincide com o número da RFC e a
sequência cresce dentro dela. Um plano sem RFC usa `rfc: null`; seu grupo
identifica um conjunto autônomo. O ID composto é globalmente único.

## Ciclo de vida e validação

O plano nasce em `active/` com `completed_at: null`. Ao terminar, recebe um
timestamp ISO 8601 UTC e é movido para o `completed/` equivalente sem mudar
nome nem ID.

O validador percorre todos os tipos recursivamente, exige o pacote abaixo de
`src/`, confere nomes, IDs, RFCs referenciadas, cabeçalhos, timestamps,
estado, unicidade e as seções obrigatórias de `PLAN.md`. Em uma colisão de
branch, apenas o plano ainda não integrado é renumerado.

As regras completas e o esqueleto normativo permanecem em `PLAN.md`.
