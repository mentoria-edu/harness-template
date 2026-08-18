---
id: RFC-0001
title: Padronização de resumos e navegação em ExecPlans
category: standards-track
status: under-review
authors:
  - Phill-Andrade
reviewers: []
created: 2026-08-04
updated: 2026-08-17
decision_date: null
implementation_status: not-started
exec_plans: []
updates: []
obsoletes: []
superseded_by: null
---

# Padronização de resumos e navegação em ExecPlans

## Resumo

Esta RFC propõe adicionar a todo ExecPlan um `Sumário` navegável no começo do
documento, manter o `Resumo Executivo` próximo ao início e manter o
`Resumo das Alterações` próximo ao final. O sumário permitirá acessar as
seções por links internos estáveis. O resumo final registrará os arquivos
efetivamente afetados e suas descrições, mas não conterá árvore de mudanças.
O arquivo completo do ExecPlan ficará limitado a 350 linhas.

## Estado deste documento

Esta RFC está em `under-review`. Seu conteúdo pode mudar durante a revisão, e a
decisão solicitada é aprovar ou rejeitar a nova estrutura obrigatória dos
ExecPlans. Revisores ainda devem ser definidos antes da aprovação.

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

O padrão atual em `PLAN.md` descreve propósito, progresso, decisões,
validação e resultados. Entretanto, um leitor ainda precisa percorrer o
documento para localizar uma seção específica ou compreender rapidamente o
escopo atual da implementação.

A proposta anterior desta RFC incluía uma árvore dos caminhos alterados no
`Resumo das Alterações`. Essa representação repete informações disponíveis no
controle de versão, cresce de forma desproporcional em mudanças extensas e
adiciona manutenção sem melhorar suficientemente a compreensão do resultado.

O problema possui, portanto, quatro partes:

- falta uma visão inicial concisa do escopo e do resultado esperado;
- falta navegação direta para as seções do ExecPlan;
- falta um registro final conciso das alterações efetivamente realizadas;
- ExecPlans extensos aumentam o custo de leitura, revisão e retomada do
  trabalho.

<a id="objetivos"></a>
## Objetivos

- preservar um `Resumo Executivo` conciso e atualizado;
- adicionar um `Sumário` com links para todas as seções de nível 2;
- permitir que a seleção de um link leve ao início da seção correspondente;
- preservar um `Resumo das Alterações` baseado nos arquivos afetados;
- evitar a duplicação visual e a manutenção de uma árvore de mudanças;
- limitar cada ExecPlan a 350 linhas para manter a documentação enxuta;
- manter o ExecPlan autossuficiente e coerente como documento vivo;
- permitir validação estrutural objetiva sempre que possível.

<a id="nao-objetivos"></a>
## Não objetivos

Esta RFC não pretende substituir `Propósito / Visão geral`, `Progresso`,
`Resultados e Retrospectiva` ou qualquer outra seção atual. Também não
pretende criar um changelog, reproduzir o histórico Git, listar arquivos
apenas planejados, mudar o fluxo de aprovação de ExecPlans ou renomear esta
RFC.

<a id="convencoes-e-terminologia"></a>
## Convenções e terminologia

Os termos `DEVE`, `NÃO DEVE`, `DEVERIA`, `NÃO DEVERIA` e `PODE`, quando
escritos em maiúsculas, indicam os níveis de requisito definidos nesta RFC.

`Sumário` é a lista de links internos apresentada no começo do ExecPlan.
`Âncora` é um identificador interno que marca o início de uma seção e serve
como destino de um link. `Resumo Executivo` apresenta o escopo atual e o
resultado esperado. `Resumo das Alterações` registra somente o resultado
efetivamente implementado no repositório. `Linha física` é cada elemento
retornado pela separação do conteúdo do arquivo em linhas, incluindo linhas
em branco; o arquivo inteiro, do front matter à nota final, participa da
contagem.

<a id="requisitos"></a>
## Requisitos

1. Todo novo ExecPlan DEVE conter `Sumário`, `Resumo Executivo` e
   `Resumo das Alterações`.
2. O `Sumário` DEVE aparecer no começo do documento, depois do aviso de
   documento vivo e da referência a `PLAN.md`, e antes do
   `Resumo Executivo`.
3. O `Sumário` DEVE conter um link para cada seção de nível 2 posterior.
4. Cada link DEVE levar ao começo da seção indicada.
5. As âncoras DEVEM ser únicas, explícitas, estáveis, escritas em letras
   minúsculas ASCII e separadas por hífens.
6. O `Resumo Executivo` DEVE aparecer depois do `Sumário` e antes de
   `Propósito / Visão geral`.
7. O `Resumo Executivo` DEVE conter no máximo três parágrafos curtos.
8. O `Resumo Executivo` DEVE refletir o escopo atual e NÃO DEVE funcionar
   como registro de progresso.
9. O `Resumo das Alterações` DEVE aparecer depois de
   `Interfaces e Dependências` e antes da nota final de revisão.
10. O `Resumo das Alterações` DEVE registrar somente arquivos efetivamente
    adicionados ou alterados pela implementação.
11. Cada arquivo DEVE possuir uma subseção própria, com caminho relativo à
    raiz, estado e descrição de no máximo três linhas.
12. O `Resumo das Alterações` NÃO DEVE conter árvore de arquivos ou
    diretórios.
13. As três seções novas DEVEM ser mantidas durante a evolução do ExecPlan.
14. O arquivo completo de cada ExecPlan DEVE possuir no máximo 350 linhas
    físicas, incluindo front matter, títulos, âncoras, conteúdo, linhas em
    branco e nota final de revisão.

<a id="proposta"></a>
## Proposta

### Ordem do início do ExecPlan

O início do documento passa a seguir esta ordem:

1. front matter YAML;
2. título principal;
3. aviso de documento vivo;
4. referência normativa a `PLAN.md`;
5. `Sumário`;
6. `Resumo Executivo`;
7. `Propósito / Visão geral` e as demais seções existentes.

### Sumário navegável

O sumário usa links Markdown e âncoras HTML explícitas. A âncora é colocada
imediatamente antes do título correspondente, o que evita depender das regras
de geração automática de identificadores de cada renderizador Markdown.

Exemplo:

    ## Sumário

    - [Resumo Executivo](#resumo-executivo)
    - [Propósito / Visão geral](#proposito-visao-geral)
    - [Progresso](#progresso)
    - [Surpresas e Descobertas](#surpresas-e-descobertas)
    - [Registro de Decisões](#registro-de-decisoes)
    - [Resultados e Retrospectiva](#resultados-e-retrospectiva)
    - [Contexto e Orientação](#contexto-e-orientacao)
    - [Plano de Trabalho](#plano-de-trabalho)
    - [Etapas Concretas](#etapas-concretas)
    - [Validação e Aceitação](#validacao-e-aceitacao)
    - [Idempotência e Recuperação](#idempotencia-e-recuperacao)
    - [Artefatos e Notas](#artefatos-e-notas)
    - [Interfaces e Dependências](#interfaces-e-dependencias)
    - [Resumo das Alterações](#resumo-das-alteracoes)

    <a id="resumo-executivo"></a>
    ## Resumo Executivo

Ao adicionar, remover ou renomear uma seção de nível 2, o autor DEVE atualizar
o link e a âncora correspondentes no mesmo momento.

### Resumo Executivo

O resumo executivo conserva o formato de até três parágrafos:

    <a id="resumo-executivo"></a>
    ## Resumo Executivo

    Este ExecPlan implementa <descrição breve da alteração>.

    A implementação afeta <principais arquivos, módulos, serviços ou áreas>.

    Após a conclusão, <resultado observável esperado>.

Se o escopo mudar, essa seção deve ser atualizada. O estado granular da
execução permanece em `Progresso`.

### Resumo das Alterações sem árvore

O resumo final mantém uma subseção para cada arquivo afetado. O título informa
o caminho relativo e um dos estados `ADICIONADO` ou `ALTERADO`. A descrição
informa o que mudou, por que foi necessário e qual comportamento ou
responsabilidade resultou, em no máximo três linhas.

Exemplo:

    <a id="resumo-das-alteracoes"></a>
    ## Resumo das Alterações

    ### `src/application/feature_service.py` — ADICIONADO

    Adiciona o serviço responsável por coordenar o fluxo da funcionalidade.
    O serviço valida a entrada, executa a operação e retorna o estado final.

    ### `tests/test_feature_service.py` — ADICIONADO

    Adiciona os testes dos fluxos de sucesso, entrada inválida e falha.
    Os testes demonstram o comportamento observável do novo serviço.

    ### `pyproject.toml` — ALTERADO

    Registra a dependência exigida pela implementação com versão fixa.
    A instalação permanece reproduzível.

Não existe `Estrutura Alterada`, árvore `repository-root/` ou estado em
diretórios. Arquivos planejados e não modificados não aparecem no resumo.

### Esqueleto resultante

O esqueleto completo preserva todas as seções atuais de `PLAN.md` e acrescenta
as âncoras correspondentes. Em forma resumida, a ordem de nível 2 será:

1. `Sumário`;
2. `Resumo Executivo`;
3. `Propósito / Visão geral`;
4. `Progresso`;
5. `Surpresas e Descobertas`;
6. `Registro de Decisões`;
7. `Resultados e Retrospectiva`;
8. `Contexto e Orientação`;
9. `Plano de Trabalho`;
10. `Etapas Concretas`;
11. `Validação e Aceitação`;
12. `Idempotência e Recuperação`;
13. `Artefatos e Notas`;
14. `Interfaces e Dependências`;
15. `Resumo das Alterações`.

A nota obrigatória de revisão permanece abaixo do resumo final. Essa nota
documenta mudanças no próprio ExecPlan; o `Resumo das Alterações` documenta
mudanças feitas no repositório.

### Limite de 350 linhas

O limite se aplica ao arquivo Markdown completo e não apenas às seções
narrativas. Um ExecPlan com 350 linhas é válido; um ExecPlan com 351 linhas é
inválido.

Ao se aproximar do limite, o autor DEVE remover repetição, resumir evidências,
manter apenas artefatos essenciais e preferir referências a arquivos
versionados quando o próprio ExecPlan já explicar o contexto necessário. O
limite NÃO autoriza omitir seções obrigatórias, decisões, critérios de
aceitação ou informações necessárias à execução autônoma.

Um trabalho PODE ser dividido em ExecPlans distintos quando houver unidades
de entrega realmente independentes e verificáveis. A divisão NÃO DEVE ser
usada apenas para contornar o limite, e cada plano resultante continua
autossuficiente.

<a id="alternativas-consideradas"></a>
## Alternativas consideradas

### Manter o formato atual

Não adicionar as novas seções evita manutenção adicional, mas mantém alto o
custo de navegação e de compreensão rápida do documento. A alternativa foi
descartada.

### Depender das âncoras automáticas do Markdown

Essa alternativa produz documentos menores, mas títulos com acentos, barras
ou pontuação podem receber identificadores diferentes entre renderizadores.
As âncoras explícitas foram escolhidas por tornarem os destinos estáveis.

### Manter a árvore de mudanças

A árvore oferece uma visão hierárquica, mas repete caminhos do controle de
versão, exige estados em diretórios e cresce rapidamente. A alternativa foi
descartada; as subseções individuais preservam a informação relevante.

### Remover o Resumo das Alterações

Remover o resumo reduziria manutenção, mas eliminaria o registro consolidado
do resultado e da responsabilidade de cada arquivo. A seção será mantida por
enquanto, sem árvore.

### Usar somente comandos Git

O Git lista caminhos, mas não explica a motivação ou o comportamento
resultante. Os comandos permanecem como evidência de validação, não como
substitutos do resumo.

### Não estabelecer limite fixo

Manter apenas recomendações de concisão preservaria flexibilidade, mas não
forneceria um critério objetivo para impedir o crescimento excessivo dos
ExecPlans. A alternativa foi descartada porque o limite de 350 linhas é
simples de compreender e validar automaticamente.

<a id="impactos-e-consequencias"></a>
## Impactos e consequências

Como efeitos positivos, leitores poderão compreender o escopo rapidamente,
navegar diretamente para qualquer tópico e consultar as alterações finais sem
percorrer uma árvore extensa. A proposta também reduz a manutenção exigida
pela versão anterior desta RFC.

Como custos, autores precisarão manter o sumário, as âncoras e os dois resumos.
Uma âncora desatualizada pode produzir link quebrado, e uma lista extensa de
arquivos ainda pode tornar o resumo final longo. O limite de três linhas por
arquivo e o máximo de 350 linhas restringem esse crescimento. Em trabalhos
complexos, o autor precisará sintetizar evidências ou separar entregas
genuinamente independentes sem perder a autossuficiência.

Não há mudança nas fronteiras arquiteturais do produto, em dependências de
execução ou em desempenho. Os impactos se limitam à governança documental,
ao validador de ExecPlans e aos testes correspondentes.

<a id="seguranca-e-privacidade"></a>
## Segurança e privacidade

A proposta não altera autenticação, autorização, dados pessoais, segredos ou
superfícies de rede. Os resumos NÃO DEVEM incluir credenciais, tokens, dados
pessoais, inventários locais ou qualquer conteúdo que já seja proibido pelas
regras de segurança do repositório.

<a id="compatibilidade-e-migracao"></a>
## Compatibilidade e migração

ExecPlans concluídos antes da aprovação permanecem válidos. Novos ExecPlans
deverão usar o formato aprovado, e planos ativos deverão adotá-lo na próxima
atualização relevante. A mudança é aditiva em relação às seções vigentes,
mas substitui a proposta de árvore contida na revisão anterior desta RFC.

Caso a adoção precise ser revertida, `PLAN.md`, o validador e os testes podem
retornar juntos ao formato anterior. Nenhum dado de produto exige migração.

Um plano ativo com mais de 350 linhas deverá ser condensado na primeira
atualização realizada após a adoção.

<a id="validacao-e-criterios-de-aceitacao"></a>
## Validação e critérios de aceitação

A proposta será considerada corretamente implementada quando:

1. `PLAN.md` declarar `Sumário`, `Resumo Executivo` e
   `Resumo das Alterações` como seções obrigatórias;
2. o esqueleto oficial apresentar as seções na ordem definida nesta RFC;
3. cada entrada do sumário abrir o começo da seção correspondente;
4. as âncoras forem explícitas, únicas e estáveis;
5. o `Resumo Executivo` aceitar de um a três parágrafos;
6. o `Resumo das Alterações` não contiver árvore de caminhos;
7. cada arquivo afetado possuir caminho, estado e descrição individual de até
   três linhas;
8. o resumo final representar somente mudanças efetivamente realizadas;
9. o validador rejeitar ausência, ordem incorreta, links quebrados, âncoras
   duplicadas e formatos inválidos que possam ser verificados de forma
   determinística;
10. os testes automatizados cobrirem os cenários válidos e inválidos;
11. `git status --short` e `git diff --name-status` permitirem comparar o
    resumo final com as alterações da implementação;
12. o validador aceitar um ExecPlan completo com exatamente 350 linhas e
    rejeitar um com 351 linhas;
13. o `PLAN.md` declarar que a contagem inclui todas as linhas do arquivo,
    inclusive metadados, âncoras, linhas em branco e nota final.

A avaliação da clareza e da fidelidade semântica dos resumos permanece uma
responsabilidade humana.

<a id="questoes-em-aberto"></a>
## Questões em aberto

Nenhuma questão capaz de alterar materialmente a proposta permanece aberta.
Revisores ainda precisam ser atribuídos como parte do processo de revisão,
sem impacto no conteúdo técnico proposto.

<a id="decisao"></a>
## Decisão

Pendente.

<a id="referencias"></a>
## Referências

- `PLAN.md`: padrão normativo e esqueleto vigente dos ExecPlans.
- `RFC.md`: processo, metadados e estrutura normativa das RFCs.
- `scripts/validators/check_exec_plans.py`: sensor estrutural de ExecPlans.
- `scripts/validators/check_rfcs.py`: sensor estrutural de RFCs.

## Histórico de revisões

- **2026-08-17:** limita cada ExecPlan a 350 linhas físicas e define a
  contagem e os casos de fronteira para validação.
- **2026-08-17:** remove a árvore de mudanças, mantém os dois resumos e
  adiciona um sumário navegável com âncoras explícitas.
- **2026-08-04:** cria a proposta inicial de resumos para ExecPlans.
