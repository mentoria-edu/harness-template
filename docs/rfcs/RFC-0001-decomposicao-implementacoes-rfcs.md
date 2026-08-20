---
id: RFC-0001
title: Decomposição de implementações em RFCs
category: standards-track
status: under-review
authors:
  - Phill-Andrade
reviewers: []
created: 2026-08-04
updated: 2026-08-20
decision_date: null
implementation_status: not-started
exec_plans: []
updates: []
obsoletes: []
superseded_by: null
---

# Decomposição de implementações em RFCs

## Resumo

Esta RFC propõe adicionar ao `RFC.md` uma seção para decompor decisões que
possam originar vários ExecPlans. A decomposição identificará de uma a sete
responsabilidades funcionais, seus limites, contratos, dependências e
resultados observáveis.

A separação vigente permanece inalterada: a RFC define a decisão, enquanto os
ExecPlans descrevem sua execução.

## Estado deste documento

Esta RFC está em `under-review` e pode mudar durante a revisão.

A decisão solicitada é aprovar ou rejeitar a decomposição explícita de
implementações nas RFCs.

## Sumário

- [Contexto e problema](#contexto-e-problema)
- [Objetivos](#objetivos)
- [Não objetivos](#nao-objetivos)
- [Convenções e terminologia](#convencoes-e-terminologia)
- [Requisitos](#requisitos)
- [Proposta](#proposta)
- [Alternativas consideradas](#alternativas-consideradas)
- [Impactos e consequências](#impactos-e-consequencias)
- [Segurança e privacidade](#seguranca-e-privacidade)
- [Compatibilidade e migração](#compatibilidade-e-migracao)
- [Validação e critérios de aceitação](#validacao-e-criterios-de-aceitacao)
- [Questões em aberto](#questoes-em-aberto)
- [Decisão](#decisao)
- [Referências](#referencias)

<a id="contexto-e-problema"></a>
## Contexto e problema

O `RFC.md` exige que uma proposta descreva responsabilidades, limites,
interfaces e invariantes. O `ARCHITECTURE.md` permite que uma RFC origine um
ou mais ExecPlans.

Os padrões atuais não definem como organizar essas responsabilidades quando a
implementação exigir vários planos. A divisão pode ocorrer sem uma visão
consolidada que permita revisar sobreposições, lacunas ou dependências antes
da implementação.

<a id="objetivos"></a>
## Objetivos

- tornar explícita a decomposição de uma implementação;
- dividir a decisão em responsabilidades funcionais verificáveis;
- registrar limites, contratos e dependências entre as partes;
- limitar a decomposição a sete responsabilidades;
- preservar a separação vigente entre RFC e ExecPlan.

<a id="nao-objetivos"></a>
## Não objetivos

Esta RFC não pretende:

- alterar o ciclo de vida das RFCs;
- detalhar a sequência operacional da implementação;
- declarar comandos, progresso ou caminhos operacionais;
- definir a coordenação dos ExecPlans resultantes;
- criar novos metadados ou validadores;
- migrar RFCs existentes.

A coordenação dos ExecPlans permanece sob as regras propostas pela RFC-0002.

<a id="convencoes-e-terminologia"></a>
## Convenções e terminologia

Os termos `DEVE`, `NÃO DEVE`, `DEVERIA`, `NÃO DEVERIA` e `PODE`, quando
escritos em maiúsculas, indicam os níveis de requisito desta RFC.

`Decomposição` é a divisão da decisão proposta em responsabilidades
funcionais que possam ser implementadas e verificadas separadamente.

`Responsabilidade funcional` é um comportamento coerente com objetivo,
limites e resultado observável próprios.

`Contrato` define entradas, saídas, interfaces ou invariantes compartilhadas
entre responsabilidades.

<a id="requisitos"></a>
## Requisitos

1. Uma RFC que possa originar vários ExecPlans DEVE conter a seção
   `Decomposição da implementação`.
2. A seção DEVE identificar de uma a sete responsabilidades funcionais.
3. A divisão DEVE ser orientada por comportamentos independentes e
   verificáveis.
4. Arquivos ou camadas técnicas NÃO DEVEM ser o critério principal da divisão.
5. Uma responsabilidade PODE atravessar módulos ou camadas quando necessário
   para entregar um comportamento coerente.
6. Cada responsabilidade DEVE declarar:
   - objetivo;
   - limite funcional;
   - resultado observável;
   - contratos relevantes;
   - dependências funcionais;
   - contribuição para o comportamento integrado.
7. A decomposição DEVE indicar quais responsabilidades podem avançar
   independentemente.
8. Dependências circulares NÃO DEVEM ser aprovadas.
9. A RFC DEVE apresentar o comportamento esperado após a integração das
   responsabilidades.
10. Se forem necessárias mais de sete responsabilidades, o escopo DEVE ser
    reduzido ou dividido em propostas relacionadas.
11. A decomposição NÃO DEVE conter a sequência operacional pertencente aos
    ExecPlans.
12. A decomposição NÃO DEVE originar um ExecPlan cuja única entrega seja
    produzir outros planos.

<a id="proposta"></a>
## Proposta

O esqueleto normativo de `RFC.md` receberá, dentro de `Proposta`, a subseção
condicional `Decomposição da implementação`.

A subseção será obrigatória quando a decisão puder originar vários ExecPlans.
Quando uma única responsabilidade de implementação for suficiente, a RFC
poderá declarar isso brevemente.

Modelo:

    ### Decomposição da implementação

    #### <Responsabilidade funcional>

    Objetivo: <comportamento entregue>.

    Limite: <o que pertence e não pertence à responsabilidade>.

    Contratos: <entradas, saídas, interfaces ou invariantes>.

    Dependências: <responsabilidades necessárias ou nenhuma>.

    Resultado observável: <como reconhecer a entrega>.

    Contribuição para integração: <papel no comportamento completo>.

Cada responsabilidade poderá originar um ExecPlan de implementação. Os
ExecPlans transformarão a decomposição aprovada em caminhos, comandos, etapas,
progresso e verificações concretas.

<a id="alternativas-consideradas"></a>
## Alternativas consideradas

### Manter o padrão atual

A divisão continuaria sendo definida durante a criação dos ExecPlans. Isso
evita ampliar a RFC, mas não permite revisar antecipadamente a decomposição
completa.

### Dividir por arquivos ou camadas

Essa divisão é simples de identificar, mas pode fragmentar um único
comportamento entre vários planos. A proposta prioriza responsabilidades
funcionais.

### Não estabelecer limite

A ausência de limite oferece flexibilidade, mas permite que uma única RFC
concentre responsabilidades demais. O máximo de sete torna necessário revisar
o escopo de propostas excessivamente grandes.

<a id="impactos-e-consequencias"></a>
## Impactos e consequências

A decomposição permitirá revisar responsabilidades, contratos e dependências
antes da implementação. Os ExecPlans receberão escopos funcionais mais
claros.

Como custo, RFCs complexas precisarão de uma seção adicional e poderão ser
divididas quando excederem sete responsabilidades.

Não há impacto direto em código, desempenho ou dependências do produto.

<a id="seguranca-e-privacidade"></a>
## Segurança e privacidade

A proposta é documental. A decomposição deve registrar fronteiras de
segurança quando relevantes, sem incluir credenciais, dados pessoais,
inventários locais ou segredos.

<a id="compatibilidade-e-migracao"></a>
## Compatibilidade e migração

RFCs existentes permanecem válidas. A nova seção será exigida somente para
novas RFCs que possam originar vários ExecPlans.

A alteração inicial afetará apenas `RFC.md`. Metadados e validadores não serão
modificados nesta etapa.

<a id="validacao-e-criterios-de-aceitacao"></a>
## Validação e critérios de aceitação

A proposta estará implementada quando `RFC.md`:

1. incluir a seção condicional `Decomposição da implementação`;
2. limitar a decomposição a sete responsabilidades;
3. orientar a divisão por responsabilidade funcional;
4. exigir objetivo, limite, resultado, contratos e dependências;
5. identificar contribuições para o comportamento integrado;
6. proibir dependências circulares;
7. preservar a sequência operacional nos ExecPlans;
8. impedir um ExecPlan dedicado somente a produzir planos;
9. manter metadados e validadores fora da alteração.

As verificações vigentes do repositório deverão continuar aprovadas.

<a id="questoes-em-aberto"></a>
## Questões em aberto

A representação estruturada da decomposição em metadados será definida
posteriormente. Isso não impede sua adoção documental.

<a id="decisao"></a>
## Decisão

Pendente.

<a id="referencias"></a>
## Referências

- `RFC.md`: padrão vigente para decisões e propostas.
- `PLAN.md`: padrão vigente para execução e acompanhamento.
- `ARCHITECTURE.md`: relação atual entre RFCs e ExecPlans.
- `RFC-0002`: estrutura e coordenação dos ExecPlans resultantes.
