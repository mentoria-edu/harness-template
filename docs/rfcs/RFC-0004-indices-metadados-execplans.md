---
id: RFC-0004
title: Índices e Metadados de ExecPlans
category: standards-track
status: under-review
authors:
  - Phill-Andrade
reviewers: []
created: 2026-08-05
updated: 2026-08-20
decision_date: null
implementation_status: not-started
exec_plans: []
updates: []
obsoletes: []
superseded_by: null
---

# RFC-0004 — Índices e Metadados de ExecPlans

## Resumo

Esta RFC padroniza a identificação, a nomenclatura e os metadados dos
ExecPlans. Cada plano será relacionado a uma RFC, receberá uma sequência
própria e declarará seu papel, suas dependências e os caminhos sob sua
responsabilidade.

Uma RFC poderá possuir de um a sete planos de implementação, um plano de
integração e um plano de validação. Os metadados permitirão verificar essa
estrutura, impedir conflitos de propriedade e controlar a ordem entre os
planos.

A categoria da mudança não será repetida no ExecPlan. Ela será obtida da RFC
relacionada, enquanto `area` identificará a região principal do repositório
afetada pelo plano.

## Estado deste documento

Esta RFC está em `under-review` e pode mudar durante a revisão.

A decisão solicitada é aprovar ou rejeitar o novo schema de identificação e
metadados dos ExecPlans. Enquanto esta RFC não for aceita e implementada,
`PLAN.md` permanece normativo.

## Contexto e problema

O padrão atual utiliza `EP-<grupo>-<sequência>`, mas não define todos os dados
necessários para coordenar vários ExecPlans relacionados à mesma RFC.

O front matter atual também não permite identificar diretamente:

- o papel de cada plano na sequência;
- as dependências entre planos;
- o proprietário de cada arquivo;
- os arquivos compartilhados para integração.

Sem esses dados, a validação não consegue detectar dependências circulares,
ordem inválida, propriedade duplicada ou escrita concorrente em arquivos
compartilhados.

O campo `category` também duplicaria a classificação da RFC. Como a área
principal do plano já é representada por `area`, manter as duas classificações
criaria fontes de verdade concorrentes.

## Objetivos

- relacionar todo ExecPlan a uma RFC existente;
- permitir vários ExecPlans para a mesma RFC;
- definir uma sequência única dentro de cada RFC;
- identificar implementação, integração e validação;
- representar dependências entre planos;
- declarar propriedade e compartilhamento de caminhos;
- alinhar `area` a `affected_areas` da RFC;
- evitar duplicação da categoria da mudança;
- permitir validação local e determinística;
- preservar o ID durante todo o ciclo de vida.

## Não objetivos

Esta RFC não pretende:

- alterar os metadados das RFCs;
- definir como uma RFC decompõe responsabilidades;
- repetir contratos ou responsabilidades narrativas no front matter;
- registrar progresso detalhado ou histórico de reabertura;
- alterar as seções narrativas de `PLAN.md`;
- definir novos diretórios;
- depender de rede ou serviços externos.

## Convenções e terminologia

Os termos `DEVE`, `NÃO DEVE`, `DEVERIA`, `NÃO DEVERIA` e `PODE`, quando
escritos em maiúsculas, indicam os níveis de requisito desta RFC.

Em `EP-NNNN-SS`:

- `NNNN` é o grupo e corresponde ao número de `RFC-NNNN`;
- `SS` é a sequência do plano dentro da RFC;
- a sequência identifica planos distintos, não versões.

`Proprietário` é o único ExecPlan responsável pela lógica interna de um
caminho.

`Caminho compartilhado` pertence a outro plano e pode receber somente
alterações previamente autorizadas de integração.

Kebab-case usa letras minúsculas sem acentos, separa palavras por hífens,
substitui pontuação por hífen e remove repetições e hífens das extremidades.

## Requisitos

1. Todo ExecPlan DEVE referenciar exatamente uma RFC existente.
2. A RFC relacionada DEVE estar `accepted` antes da criação do ExecPlan.
3. O grupo do ID DEVE corresponder ao número da RFC.
4. A sequência DEVE ser única dentro do grupo.
5. IDs removidos ou concluídos NÃO DEVEM ser reutilizados.
6. YAML, nome do arquivo e título principal DEVEM usar o mesmo ID.
7. O slug do arquivo DEVE ser derivado de `title`.
8. Todo ExecPlan DEVE possuir exatamente os onze campos definidos nesta RFC.
9. Campos adicionais DEVEM ser rejeitados.
10. `role` DEVE ser `implementation`, `integration` ou `validation`.
11. Uma sequência DEVE possuir:
    - de um a sete planos `implementation`;
    - exatamente um plano `integration`;
    - exatamente um plano `validation`.
12. O plano `integration` DEVE ocupar a penúltima posição.
13. O plano `validation` DEVE ocupar a última posição.
14. `depends_on` DEVE conter somente ExecPlans da mesma RFC.
15. Dependências inexistentes, duplicadas, autorreferentes ou cíclicas DEVEM
    ser rejeitadas.
16. Um plano NÃO DEVE ser concluído enquanto possuir dependência incompleta.
17. O plano `integration` DEVE depender de todas as implementações.
18. O plano `validation` DEVE depender do plano de integração.
19. `owned_paths` DEVE conter caminhos relativos e exatos.
20. Um caminho DEVE possuir somente um proprietário na sequência.
21. Diretórios, caminhos absolutos e curingas NÃO DEVEM ser aceitos.
22. Arquivos novos DEVEM ser declarados com seus caminhos finais.
23. `shared_paths` PODE ser vazio.
24. Cada caminho compartilhado DEVE possuir proprietário em outro ExecPlan da
    mesma sequência.
25. O plano que compartilha um caminho DEVE depender de seu proprietário.
26. O mesmo caminho NÃO DEVE aparecer em `owned_paths` e `shared_paths` do
    mesmo plano.
27. Escritas compartilhadas DEVEM respeitar a ordem definida por
    `depends_on`.
28. `area` DEVE corresponder ao diretório do plano.
29. A área normalizada DEVE estar presente em `affected_areas` da RFC.
30. `created` DEVE permanecer imutável.
31. `updated` NÃO DEVE ser anterior a `created`.
32. A reabertura DEVE alterar `status` para `active` e atualizar `updated`.
33. A autoria DEVE permanecer no histórico do controle de versão.

## Proposta

### Identificador, arquivo e título

O ID seguirá:

    EP-NNNN-SS

O grupo possui no mínimo quatro dígitos e a sequência no mínimo dois. Ambos
podem crescer sem truncamento.

O arquivo seguirá:

    EP-NNNN-SS-titulo-em-kebab-case.md

O título principal seguirá:

    # EP-NNNN-SS — Título do ExecPlan

Exemplo:

    RFC: RFC-0004
    ID: EP-0004-01
    Arquivo: EP-0004-01-validar-metadados.md
    Título: # EP-0004-01 — Validar Metadados

### Schema obrigatório

Todo ExecPlan começará exatamente com:

    ---
    id: EP-0004-01
    title: Validar Metadados
    status: active
    role: implementation
    rfc: RFC-0004
    area: scripts
    depends_on: []
    owned_paths:
      - scripts/validators/check_exec_plans.py
      - tests/garbage_collector/test_check_exec_plans.py
    shared_paths: []
    created: 2026-08-20
    updated: 2026-08-20
    ---

Os onze campos serão:

- `id`: identificador permanente do plano;
- `title`: título curto usado no H1 e no slug;
- `status`: estado atual do plano;
- `role`: papel do plano na sequência;
- `rfc`: RFC aceita que originou o plano;
- `area`: área principal do repositório;
- `depends_on`: planos que precisam ser concluídos antes;
- `owned_paths`: caminhos pertencentes ao plano;
- `shared_paths`: caminhos pertencentes a outros planos;
- `created`: data original de criação;
- `updated`: data da última alteração material.

### Campo `status`

Os valores permitidos serão:

- `active`: plano em execução, bloqueado ou reaberto;
- `completed`: plano concluído e localizado em `completed/`.

Ao concluir, o arquivo será movido para `completed/` sem mudar nome ou ID. Ao
reabrir, retornará para `active/`, preservando o identificador.

### Campo `role`

Os valores permitidos serão:

- `implementation`: entrega uma responsabilidade funcional;
- `integration`: conecta as implementações reais;
- `validation`: executa testes e verificações finais.

A sequência e a quantidade de cada papel serão validadas em conjunto com
todos os planos ativos e concluídos da mesma RFC.

### Campo `rfc`

O valor seguirá `RFC-NNNN`, não poderá ser `null` e deverá apontar para uma RFC
existente e aceita. Seu número deverá coincidir com o grupo de `id`.

A categoria do plano será derivada de `category` da RFC, sem ser repetida no
front matter.

### Campo `area`

Os valores permitidos serão:

- `src/<package>`;
- `tests`;
- `docs`;
- `scripts`;
- `config`;
- `ci`;
- `dependencies`.

A área deverá corresponder ao diretório do ExecPlan. Para comparar com
`affected_areas`, qualquer valor `src/<package>` será normalizado como `src`.

### Campo `depends_on`

O campo será uma lista de IDs de ExecPlans da mesma RFC. A lista poderá estar
vazia apenas quando o plano não depender de outro resultado.

A conclusão das dependências definirá se o plano está liberado, sem exigir um
campo adicional para representar bloqueio.

### Campos de caminhos

`owned_paths` será uma lista não vazia de caminhos exatos sob responsabilidade
do plano.

`shared_paths` poderá ser vazio. Um caminho compartilhado será válido somente
quando outro plano da sequência o declarar em `owned_paths` e a dependência
entre os dois estiver explícita.

Os metadados declararão autorização e propriedade. A justificativa e a
descrição das alterações continuarão no corpo do ExecPlan.

### Campos `created` e `updated`

As datas usarão `YYYY-MM-DD`. `created` será imutável, e `updated` registrará
a última alteração material, inclusive reaberturas.

Não serão criados `reopened_at`, `reopen_count` ou `reopen_reason`. O estado
atual será representado por `status`, e o histórico permanecerá no documento
e no controle de versão.

## Alternativas consideradas

### Manter o schema atual

Não representa papéis, dependências ou propriedade e impede a validação da
sequência completa.

### Manter `category` no ExecPlan

Facilita a leitura isolada, mas duplica a categoria da RFC e permite
divergência. A proposta mantém somente `area` no plano.

### Derivar `role` pela posição

Reduz um campo, mas torna a função do plano implícita e frágil durante
renumerações. O papel explícito facilita validação e leitura.

### Registrar somente dependências no corpo

Preserva um front matter menor, mas impede detecção estrutural de ciclos e
bloqueios.

### Declarar propriedade somente no texto

Evita listas no YAML, mas impede detectar proprietários duplicados e conflitos
entre planos.

### Registrar histórico de reabertura no YAML

Facilita auditoria automática, mas duplica o documento vivo e o histórico do
controle de versão.

## Impactos e consequências

A correlação entre RFC e ExecPlans continuará visível pelo identificador. O
novo schema permitirá validar papéis, dependências, ordem e propriedade de
arquivos antes da execução.

Como custos, a criação e a revisão dos planos precisarão considerar toda a
sequência. Renomeações e mudanças de escopo poderão exigir atualização
coordenada dos metadados.

A implementação posterior deverá atualizar `PLAN.md`, `AGENTS.md`,
`ARCHITECTURE.md`, `docs/exec_plans/README.md`, validadores e testes.

## Segurança e privacidade

Os metadados não devem conter segredos, credenciais, tokens, dados pessoais ou
informações exclusivas de ambientes locais.

A validação continuará local, determinística e sem acesso à rede.

## Compatibilidade e migração

O formato `EP-<grupo>-<sequência>-<título>.md` será preservado, mas o grupo
passará a corresponder obrigatoriamente à RFC.

Os campos `started_at` e `completed_at` serão substituídos por `status`,
`created` e `updated`. Serão adicionados `title`, `role`, `area`,
`depends_on`, `owned_paths` e `shared_paths`. `category` não será migrado para
o novo schema.

Planos existentes deverão ter grupo, sequência, título, papel, RFC, área,
dependências e caminhos revisados. IDs válidos serão preservados.

## Validação e critérios de aceitação

A implementação será aceita quando o validador:

- aceitar exatamente os onze campos;
- validar ID, sequência, arquivo, título e slug;
- rejeitar RFC inexistente, não aceita ou `rfc: null`;
- rejeitar divergência entre grupo e RFC;
- validar `status` e o diretório correspondente;
- validar quantidade, posição e valores de `role`;
- rejeitar dependências inválidas ou circulares;
- impedir conclusão com dependências incompletas;
- validar dependências obrigatórias de integração e validação;
- rejeitar caminhos absolutos, diretórios e curingas;
- rejeitar proprietários duplicados;
- validar caminhos compartilhados e seus proprietários;
- validar `area` contra o diretório e `affected_areas`;
- validar datas e rejeitar `updated < created`;
- rejeitar campos adicionais;
- funcionar sem rede ou serviços externos;
- passar junto com toda a suíte de qualidade.

A documentação normativa, os validadores e os testes deverão apresentar o
mesmo padrão.

## Questões em aberto

Não há questões em aberto.

## Decisão

Pendente.

A aceitação autoriza a implementação posterior, mas não altera `PLAN.md`
automaticamente.

## Referências

- `PLAN.md`
- `RFC.md`
- `AGENTS.md`
- `ARCHITECTURE.md`
- `docs/exec_plans/README.md`
- `scripts/validators/check_exec_plans.py`
- `scripts/validators/check_rfcs.py`
