# Propostas RFC do projeto

Este documento define como escrever, revisar, aprovar, manter e substituir propostas RFC neste repositório. Uma RFC registra uma mudança relevante antes de sua implementação: o problema, os requisitos, as alternativas, a decisão aprovada e suas consequências.

O padrão é inspirado na série RFC do IETF, mas adaptado para decisões internas de engenharia de software. Não reproduz o processo institucional, os cabeçalhos nem as categorias oficiais do IETF.

## Como usar RFCs e este RFC.md

Ao criar ou revisar uma RFC, leia este arquivo por completo. A RFC deve ser compreensível para uma pessoa que conhece engenharia de software, mas não participou das conversas que originaram a proposta.

Comece a RFC como `draft`. Durante essa etapa, investigue o repositório, descreva o problema, estabeleça requisitos verificáveis, compare alternativas e torne explícitas as dúvidas ainda abertas. Uma proposta incompleta pode circular para comentários, mas não pode ser aprovada enquanto decisões essenciais estiverem abertas.

Quando a proposta estiver suficientemente desenvolvida, altere seu estado para `under-review`. Revisores devem avaliar correção técnica, compatibilidade, segurança, operabilidade, custo de manutenção e coerência com a arquitetura atual. A revisão deve buscar consenso fundamentado; aprovação não significa apenas ausência de objeções.

Ao final da revisão, registre a decisão dentro da própria RFC. Uma RFC
`accepted` torna-se o registro permanente do que foi decidido e por quê. O
ExecPlan correspondente descreve como implementar a decisão. Se a arquitetura
mudar, o C4 Model em `docs/c4_model/README.md` deve ser atualizado para
representar o estado atual do sistema.

Uma RFC aprovada não deve ser reescrita para aparentar que a decisão original foi diferente. Mudanças normativas posteriores devem ser propostas por outra RFC que declare explicitamente se atualiza ou substitui a anterior.

## Princípios

REQUISITOS INEGOCIÁVEIS:

* Toda RFC deve ser autossuficiente para sua avaliação. Ela deve conter contexto suficiente para que a decisão não dependa de chats, reuniões ou lembranças individuais.
* Toda RFC deve separar fatos observados, requisitos, proposta, alternativas e decisão.
* Toda RFC deve declarar resultados e comportamentos verificáveis, não apenas arquivos ou classes a criar.
* Toda RFC deve avaliar pelo menos uma alternativa real, além de não realizar a mudança.
* Toda RFC deve declarar impactos relevantes sobre compatibilidade, dados, segurança, operação, desempenho e documentação, mesmo quando a conclusão for “sem impacto”.
* Toda RFC deve definir critérios objetivos para aprovação e, quando experimental, para continuidade ou abandono.
* Toda RFC aceita deve preservar a decisão, sua justificativa e suas consequências.
* Todo termo especializado necessário à decisão deve ser definido em linguagem simples ou incluído na seção de terminologia.

A RFC especifica intenção e decisão, não a sequência completa de implementação. Comandos detalhados, progresso granular, descobertas durante o trabalho e evidências da execução pertencem ao ExecPlan.

## Adaptação do modelo IETF

O IETF mantém documentos em elaboração como Internet-Drafts e publica documentos aprovados como RFCs numeradas. Depois de publicada, uma RFC é uma referência arquivística estável: outra RFC pode atualizá-la ou torná-la obsoleta.

Neste repositório, o nome RFC é usado desde o rascunho por conveniência, mas a mesma separação deve ser preservada:

* `draft` e `under-review` representam documentos ainda mutáveis;
* `accepted` e `rejected` representam decisões encerradas;
* uma RFC aceita só pode ser alterada editorialmente;
* mudanças de significado exigem uma nova RFC com relação `updates` ou `obsoletes`;
* uma correção editorial deve ser registrada em `Errata`, sem alterar a decisão.

### Categoria e estado são conceitos diferentes

A categoria informa a finalidade técnica do documento:

* `standards-track`: define requisitos obrigatórios ou contratos estáveis do projeto;
* `best-current-practice`: define a prática recomendada para um processo recorrente;
* `informational`: documenta análise, contexto ou orientação sem impor conformidade;
* `experimental`: autoriza uma experiência limitada para obter evidências antes de uma decisão definitiva.

O estado informa onde o documento está no processo:

* `draft`: em elaboração;
* `under-review`: aberto para revisão e decisão;
* `accepted`: aprovado como referência vigente;
* `rejected`: avaliado e não aprovado;
* `withdrawn`: retirado pelo autor antes da decisão;
* `superseded`: substituído integralmente por outra RFC.

`implemented` não é estado de RFC. A implementação deve ser acompanhada pelo ExecPlan ligado à RFC. Quando necessário, o campo `implementation_status` pode registrar `not-started`, `active`, `completed` ou `abandoned` sem alterar o estado editorial.

## Linguagem normativa

Use palavras normativas apenas quando a proposta precisar distinguir obrigação, recomendação e opção:

* `DEVE` e `NÃO DEVE`: requisito absoluto;
* `DEVERIA` e `NÃO DEVERIA`: recomendação que só pode ser contrariada após avaliar e registrar as consequências;
* `PODE`: comportamento verdadeiramente opcional.

Essas palavras só possuem sentido normativo quando escritas em maiúsculas. Evite usá-las em excesso. Requisitos normativos devem ser objetivos, não ambíguos e, sempre que possível, verificáveis.

Quando a RFC usar essa terminologia, inclua na seção `Convenções` a seguinte declaração:

> Os termos `DEVE`, `NÃO DEVE`, `DEVERIA`, `NÃO DEVERIA` e `PODE`, quando escritos em maiúsculas, indicam os níveis de requisito definidos nesta RFC.

## Identificação e metadados

Cada RFC recebe um identificador sequencial e permanente no formato `RFC-NNNN`. O número nunca deve ser reutilizado, inclusive após rejeição ou retirada.

O nome do arquivo deve seguir:

    RFC-NNNN-titulo-curto.md

Cada documento deve iniciar com front matter YAML:

    ---
    id: RFC-0001
    title: Título curto e específico
    category: standards-track
    status: draft
    authors:
      - Nome
    reviewers: []
    created: YYYY-MM-DD
    updated: YYYY-MM-DD
    decision_date: null
    implementation_status: not-started
    exec_plans: []
    updates: []
    obsoletes: []
    superseded_by: null
    ---

Regras dos campos:

* `id`, `title`, `category`, `status`, `authors`, `created` e `updated` são obrigatórios;
* `decision_date` é preenchido ao aceitar ou rejeitar a RFC;
* `exec_plans` referencia os planos que implementam a decisão;
* `updates` indica alteração parcial de RFCs anteriores;
* `obsoletes` indica substituição integral de RFCs anteriores;
* `superseded_by` é preenchido na RFC antiga quando outra a substitui;
* uma RFC não deve declarar simultaneamente que atualiza e torna obsoleta a mesma RFC.

## Processo de revisão e decisão

### Elaboração

O autor deve investigar o estado atual do repositório e apresentar evidências suficientes para demonstrar o problema. A solução não deve ser tratada como decidida antes da comparação das alternativas.

### Revisão

Uma RFC pode entrar em `under-review` quando:

* o problema e o escopo estão claros;
* os objetivos e não objetivos foram declarados;
* os requisitos são verificáveis;
* há uma proposta concreta;
* alternativas viáveis foram comparadas;
* riscos e impactos foram avaliados;
* dúvidas capazes de mudar a decisão estão resolvidas ou explicitamente atribuídas.

Comentários relevantes devem resultar em uma alteração da RFC, uma resposta fundamentada ou uma entrada em `Questões em aberto`. Discussões mantidas apenas fora do documento não são parte do registro permanente.

### Decisão

A pessoa ou grupo responsável pela aprovação deve registrar:

* resultado: `accepted` ou `rejected`;
* resumo inequívoco da decisão;
* justificativa;
* consequências positivas e negativas aceitas;
* divergências relevantes, quando existirem;
* data e responsáveis pela decisão.

Uma RFC `experimental` aceita deve incluir prazo ou condição de revisão, métricas observáveis e critérios para promover, estender ou abandonar o experimento.

## Evolução, substituição e errata

Use `updates` quando a nova RFC altera apenas uma parte da anterior e o restante continua vigente.

Use `obsoletes` quando a nova RFC substitui integralmente a anterior. Nesse caso, a RFC antiga passa para `superseded` e recebe `superseded_by`.

Erros tipográficos, links quebrados e esclarecimentos que não mudam requisitos podem ser registrados ao final, em `Errata`. Errata não devem introduzir decisões técnicas, mudar critérios de aceitação nem inverter a interpretação de um requisito. Uma correção com efeito normativo exige nova RFC.

## Formatação e estilo

Cada RFC deve ser um arquivo Markdown independente. Use títulos numerados apenas se facilitarem referências durante a revisão. Prefira prosa clara a listas extensas; use tabelas somente para comparações que realmente se beneficiem delas.

O título deve identificar a mudança, não o ato genérico de “melhorar” algo. O resumo deve ser compreensível sem ler o restante do documento. A introdução deve explicar o problema antes da solução.

Diagramas são recomendados quando limites, dependências, fluxos ou estados
forem difíceis de compreender apenas em prosa. Diagramas da proposta não
substituem a atualização posterior de `docs/c4_model/README.md`.

Referências a código devem utilizar caminhos relativos à raiz do repositório. Referências externas devem apontar preferencialmente para fontes primárias e estáveis.

## Estrutura obrigatória

Toda RFC deve conter:

* Resumo;
* Estado deste documento;
* Contexto e problema;
* Objetivos;
* Não objetivos;
* Convenções e terminologia;
* Requisitos;
* Proposta;
* Alternativas consideradas;
* Impactos e consequências;
* Segurança e privacidade;
* Compatibilidade e migração;
* Validação e critérios de aceitação;
* Questões em aberto;
* Decisão;
* Referências.

Se uma seção não se aplicar, preserve-a e explique brevemente por quê. Não a remova silenciosamente.

## Esqueleto de uma RFC

    ---
    id: RFC-NNNN
    title: <Título curto e específico>
    category: <standards-track | best-current-practice | informational | experimental>
    status: draft
    authors:
      - <Nome>
    reviewers: []
    created: <YYYY-MM-DD>
    updated: <YYYY-MM-DD>
    decision_date: null
    implementation_status: not-started
    exec_plans: []
    updates: []
    obsoletes: []
    superseded_by: null
    ---

    # <Título>

    ## Resumo

    Explique o problema, a mudança proposta e o resultado esperado em um
    parágrafo que possa ser compreendido sem o restante do documento.

    ## Estado deste documento

    Informe o estágio da proposta, quem pode revisá-la, qual decisão está
    sendo solicitada e, se houver, o prazo da revisão.

    Enquanto estiver em `draft` ou `under-review`, declare que o conteúdo
    pode mudar. Se estiver `accepted`, informe que mudanças normativas exigem
    uma RFC posterior.

    ## Contexto e problema

    Descreva o estado atual, o comportamento observado, as limitações e as
    evidências que justificam a proposta. Nomeie os módulos e documentos
    relevantes usando caminhos relativos à raiz.

    ## Objetivos

    Declare os resultados que esta RFC pretende alcançar.

    ## Não objetivos

    Delimite problemas relacionados que esta RFC não pretende resolver.

    ## Convenções e terminologia

    Defina termos especializados e, quando necessário, os níveis de requisito
    `DEVE`, `DEVERIA` e `PODE`.

    ## Requisitos

    Liste requisitos funcionais, arquiteturais e não funcionais de forma
    verificável. Separe requisitos da solução escolhida sempre que possível.

    ## Proposta

    Descreva o comportamento e a estrutura propostos. Explique componentes,
    responsabilidades, limites, fluxos de dados, interfaces e invariantes
    relevantes. Inclua detalhes suficientes para avaliar a proposta, mas
    deixe a sequência operacional de implementação para o ExecPlan.

    ## Alternativas consideradas

    Para cada alternativa, descreva como funcionaria, suas vantagens,
    desvantagens e por que foi escolhida ou descartada. Inclua a alternativa
    de manter o estado atual.

    ## Impactos e consequências

    Avalie manutenção, operação, desempenho, observabilidade, dependências,
    documentação, custo de adoção e efeitos sobre a arquitetura. Declare
    consequências positivas e negativas.

    ## Segurança e privacidade

    Analise autenticação, autorização, exposição de dados, segredos,
    dependências, superfícies de ataque e falhas seguras. Se não houver
    impacto, explique por quê.

    ## Compatibilidade e migração

    Explique compatibilidade retroativa, dados existentes, contratos públicos,
    estratégia de transição, reversão e remoção do caminho antigo. Identifique
    qualquer mudança incompatível.

    ## Validação e critérios de aceitação

    Defina comportamentos, métricas e cenários observáveis que permitirão
    concluir se a proposta foi implementada corretamente. Não transforme esta
    seção em um plano detalhado de execução.

    ## Questões em aberto

    Registre somente questões que ainda exigem resposta, com responsável e
    impacto sobre a decisão. Antes da aprovação, resolva toda questão capaz
    de alterar materialmente a proposta.

    ## Decisão

    Enquanto a RFC não for decidida, escreva `Pendente`.

    Após a decisão, registre:

    - Resultado: <accepted | rejected>
    - Decisão: <o que foi aprovado ou rejeitado>
    - Justificativa: <por que>
    - Consequências aceitas: <trade-offs>
    - Divergências relevantes: <se houver>
    - Data e responsáveis: <data e nomes>

    ## Referências

    Liste documentos internos e fontes externas necessárias para verificar
    afirmações importantes.

    ## Errata

    Registre apenas correções editoriais posteriores à decisão, com data e
    justificativa. Mudanças normativas exigem outra RFC.

## Relação com ExecPlans e C4 Model

O encadeamento esperado é:

    RFC em revisão
        -> RFC aceita com decisão e consequências
        -> ExecPlan para implementação
        -> código e validações
        -> docs/c4_model/README.md atualizado, quando a arquitetura for afetada

A RFC responde “o que deve mudar e por quê”. O ExecPlan responde “como a
decisão será implementada e o que aconteceu durante a execução”. O C4 Model
em `docs/c4_model/README.md` responde “como o sistema está estruturado agora”.

Uma descoberta de implementação que não altera a decisão pode ser registrada no ExecPlan. Uma descoberta que muda requisitos, solução, compatibilidade ou consequências relevantes deve originar uma atualização da RFC enquanto ela ainda estiver em revisão ou uma nova RFC após sua aceitação.

## Referências do padrão

Este padrão foi adaptado a partir dos seguintes documentos:

* IETF, “About RFCs”: https://www.ietf.org/process/rfcs/
* RFC 7322, “RFC Style Guide”: https://www.rfc-editor.org/info/rfc7322/
* RFC 2026, “The Internet Standards Process — Revision 3”: https://www.rfc-editor.org/info/rfc2026/
* RFC 2119 e RFC 8174, palavras-chave para indicar níveis de requisito:
  https://www.rfc-editor.org/info/rfc2119/ e
  https://www.rfc-editor.org/info/rfc8174/
