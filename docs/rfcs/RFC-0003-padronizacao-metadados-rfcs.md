---
id: RFC-0003
title: Padronização de Metadados para RFCs
category: standards-track
status: under-review
authors:
  - Phill-Andrade
reviewers: []
created: 2026-08-06
updated: 2026-08-20
decision_date: null
implementation_status: not-started
exec_plans: []
updates: []
obsoletes: []
superseded_by: null
---

# RFC-0003 — Padronização de Metadados para RFCs

## Resumo

Esta RFC define os metadados, o ciclo de vida e as relações entre RFCs. A
proposta substitui o schema vigente por quatorze campos, alinha `category` às
tags de classificação do Jira, substitui `updates` por `modifies` e remove o
acompanhamento de implementação da RFC.

O novo schema também registra o modo da implementação, as áreas afetadas e as dependências entre decisões sem duplicar os ExecPlans.

A RFC nova usa `modifies` para apontar para RFCs anteriores que modifica ou
substitui. Em uma substituição integral, a RFC antiga usa `superseded_by` para
apontar de volta para a RFC substituta.

## Estado deste documento

Esta RFC está em `under-review`. Seu conteúdo pode mudar durante a revisão.
A decisão solicitada é a adoção integral do schema e dos comportamentos aqui
definidos.

O front matter deste documento ainda usa o padrão vigente de quatorze campos.
Após a aceitação, ele será migrado para o schema proposto. Sua categoria também
passará de `standards-track` para `Estrutural`.

## Contexto e problema

O padrão atual mistura decisão, implementação e relacionamentos. Os campos
`implementation_status` e `exec_plans` duplicam informações dos ExecPlans.
`updates` é facilmente confundido com a data `updated`, e `obsoletes` duplica
uma relação que pode ser representada por `modifies` e `superseded_by`.

As categorias atuais também não correspondem às classificações usadas no Jira.
Isso impede que RFC e item de trabalho compartilhem a mesma linguagem de
priorização e impacto.

## Objetivos

- Definir um schema fechado e obrigatório.
- Alinhar `category` às tags de classificação do Jira.
- Separar decisão e acompanhamento da implementação.
- Definir claramente `modifies` e `superseded_by`.
- Registrar modo de implementação, áreas afetadas e dependências sem duplicar o acompanhamento dos ExecPlans.
- Preservar a decisão histórica e identificar sua vigência.
- Permitir validação local, determinística e sem acesso ao Jira.

## Não objetivos

- Alterar o formato `RFC-NNNN-titulo-curto.md`.
- Alterar a estrutura completa das seções de uma RFC.
- Consultar a API do Jira durante a validação.
- Registrar progresso de implementação dentro da RFC.
- Detectar automaticamente se uma edição é editorial ou normativa.

## Convenções e terminologia

Os termos `DEVE`, `NÃO DEVE`, `DEVERIA`, `NÃO DEVERIA` e `PODE`, quando
escritos em maiúsculas, indicam níveis de requisito.

- **Índice da RFC:** identificador permanente no formato `RFC-NNNN`.
- **RFC efetiva:** RFC `accepted` com `superseded_by: null`.
- **Modificação parcial:** altera parte de uma RFC anterior sem retirar sua
  vigência.
- **Substituição integral:** transfere a vigência da RFC antiga para uma nova.
- **Alteração editorial:** correção que não muda requisitos ou decisões.
- **Modo de implementação:** formato geral usado para executar a decisão.
- **Área afetada:** região de primeiro nível do repositório impactada.
- **Dependência:** RFC que precisa estar aceita antes da decisão dependente.

## Requisitos

1. Toda RFC DEVE possuir exatamente os quatorze campos definidos nesta RFC.
2. `category` DEVE usar uma tag de classificação do Jira permitida.
3. A validação local DEVE verificar o valor da categoria sem acessar o Jira.
4. `id` e `created` NÃO DEVEM mudar após a criação.
5. O conteúdo normativo NÃO DEVE mudar depois da decisão.
6. Alterações editoriais PODEM atualizar o conteúdo e `updated`.
7. Alterações normativas posteriores DEVEM usar uma nova RFC.
8. `modifies` DEVE apontar da RFC atual para RFCs anteriores afetadas.
9. `superseded_by` DEVE apontar da RFC antiga para sua substituta integral.
10. Uma substituição integral DEVE possuir relações recíprocas.
11. Referências NÃO DEVEM ser inexistentes, autorreferentes ou cíclicas.
12. ExecPlans DEVEM ser a fonte de verdade da implementação.
13. `implementation_mode` DEVE ser `none`, `single` ou `decomposed`.
14. `affected_areas` DEVE ser uma lista não vazia de áreas permitidas.
15. `affected_areas` NÃO DEVE conter caminhos, curingas ou valores repetidos.
16. `depends_on` DEVE distinguir pré-requisitos de modificações normativas.
17. Dependências NÃO DEVEM ser inexistentes, repetidas, autorreferentes ou
    cíclicas.
18. Uma RFC NÃO DEVE ser aceita antes das RFCs declaradas em `depends_on`.

## Proposta

### Schema obrigatório

Após a implementação, o front matter será:

    ---
    id: RFC-0003
    title: Padronização de Metadados para RFCs
    category: Estrutural
    status: under-review
    authors:
      - Phill-Andrade
    reviewers: []
    created: 2026-08-06
    updated: 2026-08-17
    decision_date: null
    implementation_mode: decomposed
    affected_areas:
      - docs
    depends_on: []
    modifies: []
    superseded_by: null
    ---

Os quatorze campos permitidos serão:

- `id`: índice único e permanente da RFC.
- `title`: título curto e específico.
- `category`: classificação equivalente à tag do Jira.
- `status`: estado editorial.
- `authors`: lista não vazia de autores.
- `reviewers`: lista de revisores, podendo estar vazia.
- `created`: data original de criação.
- `updated`: data da última revisão do conteúdo.
- `decision_date`: data da aceitação ou rejeição.
- `implementation_mode`: formato geral da implementação da decisão.
- `affected_areas`: áreas do repositório afetadas pela decisão.
- `depends_on`: RFCs que devem ser aceitas antes da decisão atual.
- `modifies`: índices das RFCs anteriores modificadas pela atual.
- `superseded_by`: índice da RFC que substitui integralmente a atual.

Campos adicionais serão rejeitados. Serão removidos `implementation_status`,
`exec_plans`, `updates` e `obsoletes`.

### Categorias provenientes do Jira

`category` DEVE reproduzir uma das tags de classificação abaixo:

- `Trivial`: mudança pequena, localizada e de baixo impacto.
- `Operacional`: processo, operação, configuração ou sustentação.
- `Funcional`: comportamento funcional ou regra de negócio.
- `Estrutural`: arquitetura, contratos, organização ou fundação técnica.
- `Emergencial`: resposta urgente a incidente, risco ou indisponibilidade.

A RFC DEVE possuir exatamente uma dessas categorias. O item correspondente no
Jira DEVE usar a mesma tag. Se houver múltiplas tags de classificação, a
categoria predominante DEVE ser definida antes de `under-review`.

O validador verificará somente o conjunto permitido. A correspondência com o
item real do Jira será responsabilidade da revisão, pois os testes não dependem
de serviços externos.

### Modo de implementação

`implementation_mode` aceita `none` quando não há ExecPlans, `single` para
uma responsabilidade funcional e `decomposed` para duas a sete. O campo
descreve a forma da implementação, não seu progresso ou total de planos.

### Áreas afetadas

`affected_areas` é uma lista não vazia de `src`, `tests`, `docs`,
`scripts`, `config`, `ci` ou `dependencies`. Caminhos, arquivos,
curingas, valores desconhecidos e duplicações serão rejeitados.

### Dependências entre RFCs

`depends_on` lista RFCs que precisam estar `accepted` antes da decisão
dependente. A lista pode estar vazia; referências inexistentes, duplicadas,
autorreferentes ou cíclicas serão rejeitadas. Diferentemente de `modifies`,
o campo registra pré-requisitos e não alterações normativas.

### Estados e vigência

Os estados serão `draft`, `under-review`, `accepted`, `rejected` e `withdrawn`.
O valor `superseded` será removido.

As transições permitidas serão:

    draft <-> under-review
    draft | under-review -> withdrawn
    under-review -> accepted | rejected

`accepted`, `rejected` e `withdrawn` são estados terminais. Uma RFC aceita
continua com `status: accepted` quando é substituída. Sua vigência é definida
por:

    status == accepted AND superseded_by == null

### Comportamento de `modifies`

`modifies` é uma lista de índices `RFC-NNNN`. Ela pertence à RFC nova e aponta
para RFCs anteriores que a decisão atual modifica.

Exemplo:

    # RFC-0010
    modifies:
      - RFC-0003

Em uma modificação parcial, a RFC antiga não é editada e permanece efetiva. A
RFC nova deve identificar no conteúdo quais requisitos anteriores foram
alterados.

O campo é livremente ajustável em `draft` e `under-review`, mas fica congelado
quando a RFC é decidida.

### Comportamento de `superseded_by`

`superseded_by` contém um único índice `RFC-NNNN` ou `null`. Ele pertence à RFC
antiga e informa qual RFC a substitui integralmente.

Exemplo de substituição integral:

    # RFC-0010, substituta
    modifies:
      - RFC-0003

    # RFC-0003, substituída
    superseded_by: RFC-0010

A substituição só produz efeito depois que a RFC nova for `accepted`. A relação
DEVE ser recíproca: se `RFC-0003.superseded_by` aponta para `RFC-0010`, então
`RFC-0010.modifies` deve conter `RFC-0003`.

Preencher `superseded_by` não altera `status` nem `updated` da RFC antiga. O
campo aponta sempre para a substituta imediata; cadeias posteriores são
percorridas até uma RFC com `superseded_by: null`.

### Mutabilidade

Antes da decisão, todos os campos podem mudar, exceto `id` e `created`.
Depois da decisão:

- conteúdo normativo, `implementation_mode`, `affected_areas`, `depends_on` e
  `modifies` ficam congelados;
- correções editoriais podem alterar o texto e `updated`;
- somente `superseded_by` pode mudar em razão de uma RFC futura.

A revisão e o Git fiscalizam a imutabilidade. O validador verifica apenas o
estado atual dos documentos.

### Relação com ExecPlans

A RFC não armazenará `implementation_status` nem `exec_plans`. Cada ExecPlan
indicará sua RFC pelo próprio campo `rfc`. A situação da implementação será
derivada dos ExecPlans relacionados.

## Alternativas consideradas

- **Manter o schema atual:** rejeitado por duplicação e ambiguidade.
- **Manter `updates`:** rejeitado pela semelhança com `updated`.
- **Manter `obsoletes`:** rejeitado; a reciprocidade já identifica a
  substituição integral.
- **Usar `modified_by` na RFC antiga:** rejeitado porque exigiria editar a RFC
  antiga em toda mudança parcial.
- **Consultar o Jira no validador:** rejeitado para preservar validação offline.
- **Alterar `status` para `superseded`:** rejeitado porque `status` preserva a
  decisão histórica.

## Impactos e consequências

A proposta reduz duplicação, aproxima Jira e RFC, permite filtrar decisões por
área e distingue dependência de modificação normativa. Como custos, exige
migração incompatível, busca reversa por `modifies` e revisão humana da
correspondência com o Jira e da imutabilidade.

A descoberta dos ExecPlans passará a consultar os próprios planos. Não há
impacto esperado de desempenho, rede ou operação em tempo de execução.

## Segurança e privacidade

A validação não acessará Jira nem outros serviços externos. RFCs não devem
conter segredos, tokens, credenciais ou dados pessoais desnecessários. O YAML
continuará sendo carregado em modo seguro.

## Compatibilidade e migração

A mudança é incompatível com o schema atual. Após a aceitação, um ExecPlan
deverá:

1. atualizar `RFC.md`, arquitetura, C4 Model e documentação relacionada;
2. atualizar o validador e seus testes;
3. remover `implementation_status`, `exec_plans` e `obsoletes`;
4. renomear `updates` para `modifies`;
5. migrar categorias para as tags do Jira;
6. definir `implementation_mode` conforme a forma da implementação;
7. preencher `affected_areas` com as áreas de primeiro nível afetadas;
8. registrar em `depends_on` apenas pré-requisitos entre decisões;
9. converter substituições para a relação recíproca;
10. migrar RFCs `superseded` para `accepted`, preservando `superseded_by`.

Esta própria RFC será migrada para os quatorze campos e para `category: Estrutural`
sem alterar sua decisão.

## Validação e critérios de aceitação

A implementação será aceita quando o validador:

- aceitar exatamente os quatorze campos;
- aceitar somente as cinco categorias do Jira;
- aceitar somente os três modos de implementação;
- validar `affected_areas` como lista não vazia de áreas permitidas;
- validar existência, unicidade, ausência de ciclos e estado das dependências;
- rejeitar campos desconhecidos ou removidos;
- validar formatos, IDs, datas, listas e estados;
- rejeitar referências inexistentes, autorreferências e ciclos;
- exigir reciprocidade em substituições integrais;
- exigir `superseded_by: null` fora de RFCs aceitas;
- aceitar modificação parcial sem editar a RFC anterior;
- encontrar ExecPlans por seu próprio campo `rfc`;
- passar junto com toda a suíte de qualidade do repositório.

## Questões em aberto

Nenhuma questão material permanece aberta. Os revisores responsáveis devem ser
definidos antes da decisão.

## Decisão

Pendente.

## Referências

- `RFC.md`
- `PLAN.md`
- `ARCHITECTURE.md`
- `docs/c4_model/README.md`
- `scripts/validators/check_rfcs.py`
- `scripts/validators/check_exec_plans.py`
- `tests/garbage_collector/test_check_rfcs.py`
