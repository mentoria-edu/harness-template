---
id: RFC-0002
title: Padronização de resumos e navegação em ExecPlans
category: standards-track
status: under-review
authors:
  - Phill-Andrade
reviewers: []
created: 2026-08-20
updated: 2026-08-20
decision_date: null
implementation_status: not-started
exec_plans: []
updates: []
obsoletes: []
superseded_by: null
---

# Padronização de resumos e navegação em ExecPlans

## Resumo

Esta RFC propõe padronizar a estrutura individual e a coordenação de
ExecPlans relacionados. Cada novo plano terá `Sumário`, `Resumo Executivo` e
`Resumo das Alterações` e ficará limitado a 350 linhas de conteúdo.

Quando uma entrega utilizar vários ExecPlans, a sequência terá de um a sete
planos de implementação, um plano de integração e um plano final de testes e
validações. A proposta também define responsabilidade única, propriedade de
arquivos, dependências, paralelismo e reabertura.

A alteração será inicialmente documental em `PLAN.md`. Novos metadados,
validadores automáticos, operações Git e migração de planos existentes ficam
fora desta proposta.

## Estado deste documento

Esta RFC está em `under-review` e pode mudar durante a revisão.

A decisão solicitada é aprovar ou rejeitar as regras de estrutura e
coordenação para novos ExecPlans. Revisores ainda devem ser definidos.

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

O `PLAN.md` exige que cada ExecPlan seja autossuficiente, verificável e
orientado a resultados. Também determina que caminhos, comandos, interfaces,
dependências, progresso e critérios de aceitação sejam descritos com precisão.

O formato atual não possui um sumário navegável, um resumo executivo
padronizado nem uma seção final específica para consolidar os arquivos
efetivamente alterados. Também não estabelece um limite de tamanho para o
documento.

O `ARCHITECTURE.md` permite que uma RFC origine um ou mais ExecPlans, mas os
padrões atuais não definem como vários planos da mesma entrega devem cooperar.
Não existem regras específicas para quantidade máxima, propriedade de
arquivos, dependências entre planos, paralelismo, integração ou validação
final da sequência.

Essas lacunas dificultam a leitura dos documentos e permitem sobreposição de
responsabilidades ou alterações simultâneas nos mesmos arquivos.

<a id="objetivos"></a>
## Objetivos

- adicionar navegação direta às seções do ExecPlan;
- adicionar um resumo inicial conciso;
- registrar os arquivos efetivamente alterados;
- limitar cada ExecPlan a 350 linhas de conteúdo;
- limitar uma sequência a sete planos de implementação;
- atribuir uma responsabilidade funcional a cada implementação;
- definir propriedade, dependências e paralelismo;
- separar implementação, integração e validação final;
- definir o tratamento de defeitos e reaberturas;
- preservar as regras estabelecidas pelos padrões existentes.

<a id="nao-objetivos"></a>
## Não objetivos

Esta RFC não pretende:

- definir como as responsabilidades são decompostas;
- alterar o processo de elaboração ou aprovação de RFCs;
- substituir os requisitos vigentes de autossuficiência e progresso;
- redefinir o padrão geral de testes;
- criar campos de metadados;
- implementar ou alterar validadores automáticos;
- migrar ExecPlans existentes;
- definir ou automatizar operações Git.

A decomposição das responsabilidades será tratada separadamente.

<a id="convencoes-e-terminologia"></a>
## Convenções e terminologia

Os termos `DEVE`, `NÃO DEVE`, `DEVERIA`, `NÃO DEVERIA` e `PODE`, quando
escritos em maiúsculas, indicam os níveis de requisito desta RFC.

`Sumário` é a lista inicial de links para as seções de nível 2.

`Resumo Executivo` sintetiza o escopo e o resultado esperado.

`Resumo das Alterações` registra os arquivos efetivamente modificados.

`Sequência` é o conjunto ordenado de ExecPlans da mesma entrega.

`Plano de implementação` executa uma responsabilidade funcional.

`Plano de integração` conecta as implementações sem assumir sua lógica
interna.

`Plano de validação` comprova o comportamento integrado e executa as
verificações finais.

`Proprietário` é o único plano responsável pela lógica interna de um arquivo.

`Linha de conteúdo` é uma linha não vazia localizada depois do front matter.

<a id="requisitos"></a>
## Requisitos

### Estrutura documental

1. Todo novo ExecPlan DEVE conter `Sumário`, `Resumo Executivo` e
   `Resumo das Alterações`.
2. O `Sumário` DEVE aparecer depois do aviso de documento vivo e da
   referência a `PLAN.md`.
3. O `Sumário` DEVE aparecer antes do `Resumo Executivo`.
4. O `Sumário` DEVE conter um link para cada seção de nível 2 posterior.
5. Cada link DEVE levar ao início da seção correspondente.
6. As âncoras DEVEM ser explícitas, únicas, estáveis, em letras minúsculas
   ASCII e separadas por hífens.
7. O `Resumo Executivo` DEVE aparecer antes de
   `Propósito / Visão geral`.
8. O `Resumo Executivo` DEVE possuir no máximo três parágrafos curtos.
9. O `Resumo Executivo` DEVE refletir o escopo atual e NÃO DEVE funcionar
   como registro de progresso.
10. O `Resumo das Alterações` DEVE aparecer depois de
    `Interfaces e Dependências`.
11. O resumo final DEVE registrar somente arquivos efetivamente adicionados
    ou alterados.
12. Cada entrada DEVE informar caminho relativo, estado e descrição de no
    máximo três linhas.
13. As três seções DEVEM permanecer atualizadas durante a execução.

### Limite de tamanho

14. Cada ExecPlan DEVE possuir no máximo 350 linhas de conteúdo.
15. O front matter e as linhas vazias NÃO DEVEM participar da contagem.
16. Títulos, âncoras, listas, tabelas e blocos indentados DEVEM participar da
    contagem.
17. O limite NÃO autoriza omitir contexto, decisões, contratos ou critérios
    de aceitação.
18. Um plano excedente DEVE primeiro remover repetições e condensar
    explicações e evidências.
19. Se a condensação for insuficiente, seu escopo DEVE retornar para revisão.
20. Não haverá exceção ao limite de 350 linhas de conteúdo.

### Formação da sequência

21. Uma sequência DEVE possuir de três a nove ExecPlans.
22. A sequência DEVE conter, nesta ordem:
    - de um a sete planos de implementação;
    - um plano de integração;
    - um plano de testes e validações.
23. Integração e validação DEVEM existir mesmo quando houver apenas uma
    implementação.
24. A numeração DEVE ser contínua.
25. Os números identificam os planos, mas NÃO determinam isoladamente a ordem
    de execução das implementações.
26. Dependências circulares entre planos NÃO DEVEM existir.

### Planos de implementação

27. Cada plano de implementação DEVE executar uma única responsabilidade
    funcional.
28. Cada plano DEVE respeitar os limites e contratos aprovados para a entrega.
29. Uma responsabilidade PODE atravessar módulos ou camadas quando necessário
    para produzir um comportamento coerente.
30. Cada implementação DEVE entregar seu código e seus testes unitários.
31. Os testes unitários DEVEM seguir a organização vigente do repositório.
32. Cada implementação DEVE executar as verificações locais relacionadas ao
    próprio escopo.
33. Um plano NÃO DEVE assumir responsabilidade atribuída a outro plano.
34. Dependências indisponíveis PODEM ser isoladas por contratos ou fakes
    nomeados e tipados.

### Propriedade de arquivos

35. A relação de caminhos exatos exigida por `PLAN.md` DEVE identificar os
    arquivos pertencentes ao plano.
36. Diretórios e curingas NÃO DEVEM substituir caminhos exatos.
37. Arquivos novos DEVEM ser declarados usando seus caminhos finais.
38. Cada arquivo DEVE possuir somente um proprietário na sequência.
39. Um plano não proprietário PODE alterar apenas pontos de integração
    previamente declarados.
40. Pontos de integração incluem exportações, registros, configurações,
    inicialização, composição e adaptadores mínimos.
41. Um plano não proprietário NÃO DEVE alterar a lógica interna do arquivo.
42. A necessidade de alterar lógica interna DEVE reabrir o proprietário.
43. Arquivos não declarados NÃO DEVEM ser alterados sem revisão formal do
    escopo.
44. Planos que escrevem no mesmo arquivo DEVEM ser executados em série.

### Dependências e paralelismo

45. Cada plano DEVE declarar suas dependências dentro da sequência.
46. Um plano com dependência incompleta DEVE permanecer bloqueado.
47. Implementações PODEM avançar em paralelo somente quando:
    - não dependerem uma da outra;
    - não disputarem a propriedade de arquivos;
    - não escreverem simultaneamente em arquivos compartilhados.
48. O plano de integração DEVE aguardar todas as implementações.
49. O plano de validação DEVE aguardar a integração.

### Integração

50. O penúltimo ExecPlan DEVE ser responsável pela integração.
51. A integração DEVE conectar as implementações reais conforme seus
    contratos.
52. A integração DEVE possuir testes próprios de composição ou orquestração.
53. A integração NÃO DEVE introduzir novas regras de domínio.
54. A integração NÃO DEVE absorver responsabilidades internas das
    implementações.
55. Um contrato incompatível DEVE reabrir o plano responsável.
56. A integração DEVE executar suas verificações específicas antes da
    conclusão.

### Testes e validações finais

57. O último ExecPlan DEVE ser responsável pelos testes e validações finais.
58. O plano final DEVE criar os testes de integração e aceitação necessários.
59. Os testes DEVEM compor as implementações reais conforme
    `docs/standards/testing.md`.
60. O plano final DEVE executar:
    - testes unitários;
    - testes de integração;
    - Ruff;
    - verificação de formatação;
    - mypy;
    - validadores documentais aplicáveis.
61. O plano final PODE corrigir seus testes e o código de integração.
62. O plano final NÃO DEVE corrigir diretamente a lógica interna de uma
    implementação.
63. Um defeito interno DEVE reabrir o plano proprietário.
64. Depois das verificações, o resultado DEVE retornar ao chat para revisão
    externa.

### Reabertura e revisão

65. Um plano reaberto DEVE voltar ao estado ativo.
66. A reabertura DEVE alcançar os planos dependentes já concluídos.
67. A integração DEVE ser reaberta quando depender do plano corrigido.
68. Durante uma correção, o plano final DEVE permanecer ativo e bloqueado.
69. Depois da correção, a integração DEVE ser validada novamente antes da
    retomada do plano final.
70. Refinamentos editoriais e esclarecimentos operacionais PODEM ser
    realizados sem alterar a responsabilidade do plano.
71. Mudanças de responsabilidade, contrato ou dependência DEVEM retornar à
    fonte responsável por definir o escopo.
72. A representação da reabertura em metadados será definida posteriormente.

<a id="proposta"></a>
## Proposta

### Estrutura individual

O início de cada ExecPlan seguirá esta ordem:

1. front matter;
2. título;
3. aviso de documento vivo;
4. referência a `PLAN.md`;
5. `Sumário`;
6. `Resumo Executivo`;
7. seções vigentes.

O sumário utilizará links Markdown para âncoras HTML explícitas posicionadas
antes dos títulos. Alterações nas seções de nível 2 exigirão a atualização do
link e da âncora correspondentes.

O resumo final manterá uma subseção curta para cada arquivo afetado, com
caminho, estado e descrição objetiva da alteração.

### Sequência coordenada

Uma sequência mínima terá:

    EP-NNNN-01  Implementação
    EP-NNNN-02  Integração
    EP-NNNN-03  Testes e validações

Uma sequência máxima terá:

    EP-NNNN-01 até EP-NNNN-07  Implementações
    EP-NNNN-08                Integração
    EP-NNNN-09                Testes e validações

Cada implementação continuará seguindo as regras vigentes de
autossuficiência, progresso, caminhos exatos, interfaces e aceitação.

A coordenação acrescentará propriedade, dependências, paralelismo,
integração, validação final e reabertura.

### Aplicação inicial

A adoção inicial modificará somente `PLAN.md` e valerá para novos ExecPlans e
novas sequências.

Metadados, validadores, automações e migração serão tratados posteriormente.

<a id="alternativas-consideradas"></a>
## Alternativas consideradas

### Manter o padrão atual

Evita novas regras, mas preserva as lacunas de navegação, concisão e
coordenação entre vários planos.

### Usar um único ExecPlan por entrega

Evita dependências entre documentos, mas concentra responsabilidades e
dificulta a revisão de entregas complexas.

### Manter a coordenação dentro dos planos individuais

Evita regras específicas para a sequência, mas distribui dependências e
responsabilidades sem uma convenção comum.

### Integrar dentro da última implementação

Reduz um documento, mas mistura implementação interna com composição. Um plano
de integração separado preserva a responsabilidade única.

### Executar todas as verificações em cada implementação

Detecta regressões globais mais cedo, mas repete trabalho. Implementações
executarão verificações locais e o plano final executará a suíte completa.

### Validar automaticamente nesta etapa

Oferece fiscalização imediata, mas depende de metadados ainda não definidos.
A adoção inicial será documental.

<a id="impactos-e-consequencias"></a>
## Impactos e consequências

A proposta oferece navegação previsível, documentos mais concisos,
responsabilidades isoladas, paralelismo controlado e validação integrada.

Como custos, haverá manutenção de links e resumos, mais documentos por entrega
e possibilidade de reabertura em cascata. Sem automação inicial, a
conformidade dependerá de revisão humana.

Não há impacto direto em arquitetura, desempenho ou dependências do produto.

<a id="seguranca-e-privacidade"></a>
## Segurança e privacidade

A proposta não altera autenticação, autorização, rede ou dados do produto.

ExecPlans e revisões externas NÃO DEVEM expor segredos, credenciais, dados
pessoais, inventários locais ou outros conteúdos proibidos.

<a id="compatibilidade-e-migracao"></a>
## Compatibilidade e migração

ExecPlans existentes, ativos ou concluídos, permanecem válidos.

As novas regras serão aplicadas somente a documentos e sequências criados
depois da adoção. Não haverá migração de dados, schemas ou documentos
históricos.

<a id="validacao-e-criterios-de-aceitacao"></a>
## Validação e critérios de aceitação

A proposta estará corretamente documentada quando `PLAN.md`:

1. incluir sumário e resumos na ordem definida;
2. usar links internos funcionais e âncoras explícitas;
3. limitar cada plano a 350 linhas de conteúdo;
4. definir sequências de três a nove ExecPlans;
5. limitar a sequência a sete implementações;
6. definir propriedade, dependências e paralelismo;
7. separar implementação, integração e validação;
8. impedir que integração e validação absorvam lógica interna;
9. definir reabertura de proprietários e dependentes;
10. exigir retorno ao chat para revisão externa;
11. manter metadados e validadores fora da alteração;
12. aplicar as regras somente a novos ExecPlans;
13. preservar as regras normativas existentes por referência.

As verificações vigentes do repositório deverão continuar aprovadas.

<a id="questoes-em-aberto"></a>
## Questões em aberto

A representação de papel, propriedade, dependência e reabertura no front
matter será definida posteriormente. Isso não bloqueia a adoção documental.

<a id="decisao"></a>
## Decisão

Pendente.

<a id="referencias"></a>
## Referências

- `PLAN.md`: padrão normativo dos ExecPlans.
- `RFC.md`: separação entre decisão e execução.
- `ARCHITECTURE.md`: fluxo entre RFC, ExecPlan, implementação e revisão.
- `docs/standards/testing.md`: testes unitários e composição real.
- `AGENTS.md`: verificações obrigatórias.
