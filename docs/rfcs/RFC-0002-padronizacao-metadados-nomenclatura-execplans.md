---
id: RFC-0002
title: Padronização de Metadados e Nomenclatura de ExecPlans
category: standards-track
status: draft
authors:
  - A definir
reviewers: []
created: 2026-08-05
updated: 2026-08-05
decision_date: null
implementation_status: not-started
exec_plans: []
updates: []
obsoletes: []
superseded_by: null
---

# RFC-0002 — Padronização de Metadados e Nomenclatura de ExecPlans

## Resumo

Esta RFC propõe um padrão obrigatório de metadados, identificação,
nomenclatura de arquivos e títulos para ExecPlans.

Cada RFC poderá possuir exatamente um ExecPlan. Os dois documentos
compartilharão o mesmo componente numérico em seus identificadores. Por
exemplo, `RFC-0002` será implementada pelo ExecPlan `EP-0002`.

O ExecPlan registrará seus metadados em um front matter YAML contendo
exclusivamente seu identificador, título, estado, nível da mudança, RFC
relacionada, área afetada e datas de criação e atualização.

## Estado deste documento

Esta RFC está em estado `draft`.

Seu conteúdo pode mudar durante a revisão. A decisão solicitada é a aprovação
do padrão de metadados e nomenclatura de ExecPlans descrito neste documento.

Enquanto esta RFC não for aceita, ela não modifica o padrão normativo
estabelecido em `PLAN.md`.

Após sua aceitação, alterações normativas neste padrão deverão ser propostas
por uma RFC posterior.

## Contexto e problema

O padrão atual definido em `PLAN.md` identifica ExecPlans no formato
`EP-<grupo>-<sequência>`, como `EP-0007-01`.

Esse formato permite vários ExecPlans dentro de um grupo, mas não torna
imediata a correlação entre um ExecPlan e sua RFC. Também introduz uma
sequência adicional que não é necessária quando cada RFC possui exatamente
um plano de execução.

O front matter atual dos ExecPlans contém os campos `id`, `rfc`,
`started_at` e `completed_at`. Ele não registra diretamente o título, o
estado, o nível da mudança, a área afetada ou as datas de criação e última
atualização do documento.

Também não há uma regra completa que mantenha sincronizados:

- o identificador registrado no YAML;
- o nome do arquivo;
- o título principal do documento;
- o identificador da RFC relacionada;
- o diretório correspondente ao estado e à área.

Essa ausência dificulta a leitura dos documentos e limita a validação
automática da estrutura.

## Objetivos

Esta RFC pretende:

- estabelecer uma relação de um ExecPlan para cada RFC;
- permitir a correlação visual imediata entre RFC e ExecPlan;
- remover o sufixo de grupo ou versão dos identificadores de ExecPlans;
- definir um front matter YAML pequeno e obrigatório;
- padronizar o nome do arquivo e o título principal;
- definir os valores permitidos para estado, nível e área;
- permitir validação automática das regras;
- preservar o mesmo arquivo durante todo o ciclo de vida do ExecPlan.

## Não objetivos

Esta RFC não pretende:

- modificar os metadados das RFCs;
- alterar o processo de elaboração, revisão ou aceitação de RFCs;
- definir novas categorias ou estados para RFCs;
- permitir mais de um ExecPlan para a mesma RFC;
- criar versões numeradas de um ExecPlan;
- alterar as seções narrativas obrigatórias dos ExecPlans;
- modificar o conteúdo dos resumos dos ExecPlans;
- adicionar autoria aos metadados de ExecPlans;
- definir novos diretórios para documentos;
- definir integrações com sistemas externos.

## Convenções e terminologia

Nesta RFC, “número da RFC” é o componente numérico do identificador
`RFC-NNNN`.

Por exemplo, o número de `RFC-0002` é `0002`.

O ExecPlan correspondente substitui o prefixo `RFC` por `EP`, preservando
exatamente o mesmo número:

    RFC-0002
    EP-0002

“Kebab-case” é uma representação textual em letras minúsculas na qual as
palavras são separadas por hífens. A conversão remove acentos, substitui
espaços e pontuação por hífens, elimina hífens repetidos e remove hífens do
início e do final.

Por exemplo:

    Padronização de Metadados e Nomenclatura
    padronizacao-de-metadados-e-nomenclatura

As palavras “DEVE”, “NÃO DEVE”, “OBRIGATÓRIO” e “PODE” expressam requisitos
normativos.

## Requisitos

Todo ExecPlan versionado DEVE estar relacionado a exatamente uma RFC
existente.

Cada RFC PODE possuir no máximo um ExecPlan.

O identificador do ExecPlan DEVE usar o formato:

    EP-NNNN

O componente numérico DEVE possuir no mínimo quatro dígitos e DEVE ser
idêntico ao componente numérico da RFC relacionada.

O identificador do ExecPlan DEVE ser globalmente único e NÃO DEVE ser
reutilizado.

O mesmo identificador DEVE aparecer:

- no campo `id` do front matter;
- no início do nome do arquivo;
- no título principal;
- como derivação direta do campo `rfc`.

O ExecPlan NÃO DEVE possuir sufixo de versão, grupo ou sequência.

Atualizações no planejamento, no progresso ou nos resultados DEVEM modificar
o mesmo arquivo. O histórico das alterações será preservado pelo sistema de
controle de versão.

## Proposta

### Nomenclatura do arquivo

O nome do arquivo DEVE seguir:

    EP-NNNN-titulo-do-exec-plan.md

Exemplo:

    EP-0002-padronizar-metadados-dos-execplans.md

O prefixo do arquivo DEVE ser igual ao campo `id`.

O trecho posterior ao identificador DEVE ser a conversão de `title` para
kebab-case.

Arquivos como os seguintes são inválidos:

    EP-0002-01-padronizar-metadados.md
    EP-2-padronizar-metadados.md
    EP-0003-padronizar-metadados.md

O primeiro exemplo possui um sufixo de sequência. O segundo não usa os quatro
dígitos mínimos. O terceiro é inválido quando o YAML referencia `RFC-0002`.

### Título principal

O título principal DEVE seguir:

    # EP-NNNN — Título do ExecPlan

Exemplo:

    # EP-0002 — Padronizar Metadados dos ExecPlans

O identificador do título principal DEVE ser igual ao campo `id`.

O texto apresentado depois do travessão DEVE ser exatamente igual ao campo
`title`.

O título DEVE usar o caractere de travessão `—`, e não um hífen simples.

### Front matter obrigatório

Todo ExecPlan DEVE começar com o seguinte front matter YAML:

    ---
    id: EP-0002
    title: Padronizar Metadados dos ExecPlans
    status: active
    change_level: structural
    rfc: RFC-0002
    area: docs
    created: 2026-08-05
    updated: 2026-08-05
    ---

Os campos definidos nesta RFC são obrigatórios.

Campos adicionais não fazem parte deste padrão e NÃO DEVEM ser adicionados
sem uma alteração normativa posterior.

### Campo `id`

`id` contém o identificador permanente do ExecPlan.

Seu valor DEVE seguir `EP-NNNN`, usando o mesmo número registrado em `rfc`.

Para:

    rfc: RFC-0002

o único identificador válido é:

    id: EP-0002

### Campo `title`

`title` contém um texto curto e específico que descreve a execução planejada.

O valor NÃO DEVE ser vazio e DEVE ser igual ao texto apresentado depois do
travessão no título principal.

O slug presente no nome do arquivo DEVE ser derivado desse valor.

### Campo `status`

`status` registra o estado atual do ExecPlan.

Os únicos valores permitidos são:

    active
    completed

Um arquivo localizado em um diretório `active/` DEVE usar:

    status: active

Um arquivo localizado em um diretório `completed/` DEVE usar:

    status: completed

Ao concluir a execução, o mesmo arquivo DEVE ser movido do diretório
`active/` para o diretório `completed/` correspondente.

O nome do arquivo e o campo `id` NÃO DEVEM ser alterados durante essa
transição.

### Campo `change_level`

`change_level` registra o nível da mudança executada.

Os únicos valores permitidos são:

    trivial
    operational
    functional
    structural
    emergency

Esta RFC limita-se a definir os valores válidos do metadado. As regras de
classificação e as consequências de cada nível permanecem fora de seu escopo.

### Campo `rfc`

`rfc` contém o identificador completo da RFC implementada pelo ExecPlan.

O valor DEVE seguir:

    RFC-NNNN

A RFC informada DEVE existir em `docs/rfcs/`.

Seu componente numérico DEVE ser exatamente igual ao componente numérico de
`id`.

Exemplo válido:

    id: EP-0002
    rfc: RFC-0002

Exemplos inválidos:

    id: EP-0002
    rfc: RFC-0003

    id: EP-0002
    rfc: 0002

O campo NÃO PODE ser `null`.

### Campo `area`

`area` registra a área principal afetada pela execução.

Os valores válidos são:

    src/<package>
    tests
    docs
    scripts
    config
    ci
    dependencies

O valor DEVE corresponder ao diretório no qual o ExecPlan está armazenado.

Um plano localizado em:

    docs/exec_plans/docs/active/

DEVE usar:

    area: docs

Um plano localizado em:

    docs/exec_plans/src/project_name/active/

DEVE usar:

    area: src/project_name

Quando uma execução afetar várias áreas, o campo DEVE identificar a área de
maior impacto, seguindo a regra de localização estabelecida em `PLAN.md`.

### Campos `created` e `updated`

`created` registra a data de criação do ExecPlan.

`updated` registra a data da alteração material mais recente.

Os dois campos DEVEM usar o formato:

    YYYY-MM-DD

Exemplo:

    created: 2026-08-05
    updated: 2026-08-05

`updated` NÃO DEVE ser anterior a `created`.

O campo `created` NÃO DEVE mudar depois da criação do documento.

O campo `updated` DEVE ser atualizado sempre que houver uma alteração
material no planejamento, no progresso, nas decisões ou nos resultados.

Alterações exclusivamente de formatação PODEM preservar o valor anterior de
`updated`.

### Autoria

ExecPlans NÃO DEVEM possuir um campo `authors`.

A autoria e o histórico de alterações permanecem registrados no sistema de
controle de versão.

## Alternativas consideradas

### Manter `EP-<grupo>-<sequência>`

O formato atual permite vários planos associados a um grupo ou a uma RFC.

Essa alternativa foi rejeitada porque esta proposta estabelece uma relação
de um ExecPlan para cada RFC. Nesse modelo, o sufixo adicional não acrescenta
informação necessária e dificulta a correlação visual.

### Usar uma sequência independente

ExecPlans poderiam usar uma sequência própria, sem compartilhar o número da
RFC.

Essa alternativa foi rejeitada porque exigiria consultar os metadados para
descobrir a RFC relacionada.

### Permitir vários ExecPlans por RFC

Uma RFC poderia ser implementada por `EP-0002-01`, `EP-0002-02` e outros
documentos.

Essa alternativa foi rejeitada em favor de um único documento vivo, mantido
durante toda a execução da RFC.

### Omitir o campo `rfc`

A relação poderia ser deduzida somente pelo número de `id`.

Essa alternativa foi rejeitada porque o campo explícito torna a relação
legível e validável sem depender da interpretação do identificador.

### Manter timestamps de início e conclusão

O padrão poderia preservar `started_at` e `completed_at`.

Essa alternativa foi rejeitada para manter o conjunto de metadados restrito
ao que foi definido nesta proposta. O estado é representado por `status`, e
as datas documentais são representadas por `created` e `updated`.

## Impactos e consequências

A proposta torna a relação entre RFC e ExecPlan imediatamente visível.

A simplificação do identificador elimina a necessidade de escolher uma
sequência para o ExecPlan. Também impede duplicidade de planos para a mesma
RFC.

O front matter passa a registrar informações suficientes para pesquisa,
organização e validação estrutural.

Como consequência, uma RFC que precise de várias frentes de execução deverá
descrever todas elas no mesmo ExecPlan. A divisão interna poderá ser
representada pelas seções de progresso e pelos marcos do documento.

A implementação futura exigirá atualizações em:

- `PLAN.md`;
- `AGENTS.md`;
- `docs/exec_plans/README.md`;
- `ARCHITECTURE.md`;
- `scripts/validators/check_exec_plans.py`;
- `scripts/validators/check_rfcs.py`;
- testes relacionados aos validadores.

## Segurança e privacidade

Os metadados NÃO DEVEM conter segredos, tokens, credenciais, dados pessoais
ou informações obtidas exclusivamente de ambientes locais.

Os títulos devem descrever o trabalho sem revelar informações sensíveis.

A validação dos metadados deve ser determinística e não deve depender de rede
ou serviços externos.

## Compatibilidade e migração

A implementação substituirá o formato:

    EP-<grupo>-<sequência>-<título>.md

pelo formato:

    EP-<número-da-RFC>-<título>.md

Os campos:

    started_at
    completed_at

serão substituídos por:

    status
    created
    updated

Também serão adicionados:

    title
    change_level
    area

O campo `rfc` deixará de aceitar `null`.

ExecPlans existentes deverão ser migrados para o novo nome e front matter.
Quando houver mais de um ExecPlan relacionado à mesma RFC, a migração exigirá
consolidá-los em um único documento antes da adoção do novo padrão.

O histórico deverá ser preservado por movimentações e edições rastreáveis no
sistema de controle de versão.

## Validação e critérios de aceitação

A proposta será considerada corretamente implementada quando o validador:

- aceitar `EP-0002-titulo.md` relacionado a `RFC-0002`;
- rejeitar identificadores com sufixos de grupo, versão ou sequência;
- rejeitar um ExecPlan cuja RFC não exista;
- rejeitar dois ExecPlans relacionados à mesma RFC;
- rejeitar números divergentes entre `id` e `rfc`;
- rejeitar divergências entre YAML, arquivo e título principal;
- rejeitar um slug que não corresponda a `title`;
- rejeitar campos obrigatórios ausentes;
- rejeitar campos adicionais não definidos;
- rejeitar títulos vazios;
- aceitar somente `active` e `completed` em `status`;
- validar a correspondência entre `status` e o diretório;
- aceitar somente os cinco valores definidos para `change_level`;
- validar a correspondência entre `area` e o diretório;
- aceitar datas no formato `YYYY-MM-DD`;
- rejeitar `updated` anterior a `created`;
- rejeitar `rfc: null`;
- rejeitar IDs duplicados em qualquer categoria;
- executar sem rede ou serviços externos.

A documentação será considerada atualizada quando `PLAN.md`,
`docs/exec_plans/README.md`, `AGENTS.md` e `ARCHITECTURE.md` apresentarem o
mesmo padrão.

## Questões em aberto

Não há questões em aberto nesta versão da proposta.

Mudanças futuras no conjunto de campos, nos estados, nos níveis ou na relação
um-para-um deverão ser propostas separadamente.

## Decisão

Aguardando revisão.

Se aceita, esta RFC autorizará a atualização da documentação normativa, dos
validadores e dos testes relacionados aos ExecPlans.

A aceitação desta RFC não implementa automaticamente as alterações
propostas.

## Referências

- `PLAN.md`
- `RFC.md`
- `AGENTS.md`
- `ARCHITECTURE.md`
- `docs/exec_plans/README.md`
- `docs/rfcs/README.md`
- `scripts/validators/check_exec_plans.py`
- `scripts/validators/check_rfcs.py`
