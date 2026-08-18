---
id: RFC-0002
title: Padronização de Metadados e Nomenclatura de ExecPlans
category: standards-track
status: under-review
authors:
  - Phill-Andrade
reviewers: []
created: 2026-08-05
updated: 2026-08-18
decision_date: null
implementation_status: not-started
exec_plans: []
updates: []
obsoletes: []
superseded_by: null
---

# RFC-0002 — Padronização de Metadados e Nomenclatura de ExecPlans

## Resumo

Esta RFC padroniza a identificação, a nomenclatura e os metadados dos
ExecPlans. Uma RFC pode possuir vários ExecPlans. Cada identificador combina
o número da RFC com uma sequência própria, como `EP-0002-01` e
`EP-0002-02` para `RFC-0002`.

## Estado deste documento

Esta RFC está em `under-review`. Seu conteúdo pode mudar durante a revisão.
A decisão solicitada é a aprovação deste padrão. Enquanto a RFC não for
aceita, `PLAN.md` permanece normativo.

## Contexto e problema

O padrão atual usa `EP-<grupo>-<sequência>`, mas não define de forma
suficientemente direta o significado desses componentes nem reúne os
metadados necessários para validação estrutural.

Também é necessário manter consistentes o YAML, o nome do arquivo, o título,
a RFC relacionada, o estado e a área do ExecPlan.

## Objetivos

- Definir o grupo como o número da RFC relacionada.
- Permitir vários ExecPlans por RFC.
- Definir uma sequência única para cada ExecPlan da RFC.
- Padronizar arquivo, título e front matter YAML.
- Permitir validação automática e determinística.
- Preservar o mesmo arquivo durante o ciclo de vida do plano.

## Não objetivos

- Alterar metadados ou o processo de decisão das RFCs.
- Usar a sequência como versão de um ExecPlan.
- Alterar as seções narrativas obrigatórias de `PLAN.md`.
- Padronizar resumos de ExecPlans.
- Criar novos diretórios ou integrações externas.

## Convenções e terminologia

Em `EP-NNNN-SS`:

- `NNNN` é o grupo e corresponde ao número de `RFC-NNNN`;
- `SS` é a sequência do ExecPlan dentro da RFC;
- a sequência identifica planos distintos, não versões.

Kebab-case usa letras minúsculas sem acentos, separa palavras por hífens,
substitui pontuação por hífen, elimina repetições e remove hífens das
extremidades.

Os termos `DEVE`, `NÃO DEVE`, `OBRIGATÓRIO` e `PODE`, quando escritos
em maiúsculas, indicam requisitos normativos.

## Requisitos

Todo ExecPlan DEVE:

- referenciar exatamente uma RFC existente;
- usar o grupo numérico dessa RFC;
- possuir uma sequência única dentro do grupo;
- manter o mesmo ID durante todo o ciclo de vida;
- manter consistentes YAML, arquivo e título.

Uma RFC PODE possuir vários ExecPlans. Para uma nova RFC, a primeira sequência
é `01`. Cada plano posterior usa a próxima sequência disponível,
considerando documentos ativos e concluídos. Lacunas são permitidas, mas IDs
não podem ser reutilizados.

Atualizações de um ExecPlan existente modificam o mesmo arquivo. O histórico
é preservado pelo controle de versão.

## Proposta

### Identificador, arquivo e título

O ID DEVE seguir:

    EP-NNNN-SS

O grupo possui no mínimo quatro dígitos e a sequência no mínimo dois. Ambos
podem crescer sem truncamento.

O arquivo DEVE seguir:

    EP-NNNN-SS-titulo-em-kebab-case.md

O título principal DEVE seguir:

    # EP-NNNN-SS — Título do ExecPlan

Exemplo:

    RFC: RFC-0002
    ID: EP-0002-01
    Arquivo: EP-0002-01-padronizar-metadados.md
    Título: # EP-0002-01 — Padronizar Metadados

O ID deve ser idêntico no YAML, no arquivo e no título. O slug do arquivo
deve ser derivado de `title`.

### Front matter

Todo ExecPlan DEVE começar exatamente com estes campos:

    ---
    id: EP-0002-01
    title: Padronizar Metadados
    status: active
    category: structural
    rfc: RFC-0002
    area: docs
    created: 2026-08-05
    updated: 2026-08-05
    ---

Campos adicionais exigem alteração normativa posterior.

### Campo `id`

Identificador permanente no formato `EP-NNNN-SS`. O grupo deve coincidir
com o número de `rfc`, e a sequência deve ser única dentro da RFC.

### Campo `title`

Texto curto e não vazio. Deve coincidir com o texto após o travessão no título
principal e originar o slug do arquivo.

### Campo `status`

Aceita somente:

- `active`: arquivo localizado em `active/`;
- `completed`: arquivo localizado em `completed/`.

Ao concluir, o arquivo é movido para `completed/` sem mudar o nome ou o ID.

### Campo `category`

Classifica a mudança e aceita somente:

- `trivial`;
- `operational`;
- `functional`;
- `structural`;
- `emergency`.

Esta RFC não define as consequências de cada categoria.

### Campo `rfc`

ID completo da RFC relacionada, no formato `RFC-NNNN`. A RFC deve existir,
o campo não pode ser `null` e seu número deve coincidir com o grupo de
`id`.

### Campo `area`

Identifica a área principal e deve corresponder ao diretório do plano. Valores
permitidos:

- `src/<package>`;
- `tests`;
- `docs`;
- `scripts`;
- `config`;
- `ci`;
- `dependencies`.

Quando houver várias áreas, usa-se a de maior impacto conforme `PLAN.md`.

### Campos `created` e `updated`

Usam `YYYY-MM-DD`. `created` é imutável. `updated` registra a última
alteração material e não pode ser anterior a `created`.

### Autoria

ExecPlans NÃO DEVEM possuir `authors`. A autoria permanece no histórico do
controle de versão.

## Alternativas consideradas

### Usar apenas `EP-NNNN`

Rejeitada porque não permite vários ExecPlans para a mesma RFC.

### Usar sequência independente da RFC

Rejeitada porque dificulta a correlação visual entre os documentos.

### Limitar cada RFC a um ExecPlan

Rejeitada porque frentes de execução independentes podem exigir planos
distintos.

### Omitir `rfc`

Rejeitada porque a referência explícita torna a relação legível e validável.

### Manter `started_at` e `completed_at`

Rejeitada para manter os metadados mínimos. O ciclo de vida é representado por
`status`, `created` e `updated`.

## Impactos e consequências

A correlação RFC–ExecPlan torna-se imediata, e vários planos podem compartilhar
a mesma decisão. A criação de um plano exige localizar a próxima sequência
disponível em todas as áreas e estados.

A implementação posterior deverá atualizar `PLAN.md`, `AGENTS.md`,
`ARCHITECTURE.md`, `docs/exec_plans/README.md`, validadores e testes.

## Segurança e privacidade

Os metadados não devem conter segredos, credenciais, tokens, dados pessoais ou
informações exclusivas de ambientes locais. A validação não deve depender de
rede ou serviços externos.

## Compatibilidade e migração

O formato geral `EP-<grupo>-<sequência>-<título>.md` é preservado, mas o
grupo passa a corresponder obrigatoriamente à RFC.

Os campos `started_at` e `completed_at` serão substituídos por `status`,
`created` e `updated`. Serão adicionados `title`, `category` e
`area`. O campo `rfc` deixará de aceitar `null`.

Planos existentes deverão ter o grupo conferido e o front matter migrado.
Planos distintos da mesma RFC serão preservados com sequências diferentes.

## Validação e critérios de aceitação

O validador deverá:

- aceitar vários IDs sequenciais para a mesma RFC;
- rejeitar ID sem grupo ou sequência;
- rejeitar RFC inexistente ou `rfc: null`;
- rejeitar divergência entre o grupo do ID e o número da RFC;
- rejeitar ID ou sequência duplicada;
- validar a igualdade do ID no YAML, arquivo e título;
- validar o slug derivado de `title`;
- rejeitar campo obrigatório ausente ou campo adicional;
- validar `status` e sua correspondência com o diretório;
- validar os cinco valores de `category`;
- validar `area` e sua correspondência com o diretório;
- validar datas e rejeitar `updated < created`;
- funcionar sem rede ou serviços externos.

A documentação normativa, os validadores e os testes devem apresentar o mesmo
padrão.

## Questões em aberto

Não há questões em aberto.

## Decisão

Aguardando revisão. A aceitação autoriza a implementação posterior, mas não
altera `PLAN.md` automaticamente.

## Referências

- `PLAN.md`
- `RFC.md`
- `AGENTS.md`
- `ARCHITECTURE.md`
- `docs/exec_plans/README.md`
- `scripts/validators/check_exec_plans.py`
- `scripts/validators/check_rfcs.py`
