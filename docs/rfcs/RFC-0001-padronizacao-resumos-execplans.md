# RFC-0001 — Padronização de Resumos em ExecPlans

- **Status:** Proposta
- **Autores:** A definir
- **Criado em:** 2026-08-04
- **Última atualização:** 2026-08-04
- **Área afetada:** Governança de documentação
- **Documento normativo afetado:** `PLANS.md`

## 1. Resumo

Esta RFC propõe a inclusão de duas seções obrigatórias no padrão de escrita dos ExecPlans:

- `Resumo Executivo`, localizado no início do documento;
- `Resumo das Alterações`, localizado próximo ao final do documento.

O `Resumo Executivo` deve apresentar, de forma concisa, o escopo atual da implementação, as principais áreas afetadas e o resultado observável esperado.

O `Resumo das Alterações` deve registrar os arquivos e diretórios efetivamente adicionados ou alterados, representá-los em uma estrutura no estilo `tree` e descrever individualmente cada mudança em, no máximo, três linhas.

## 2. Motivação

O formato atual de ExecPlan descreve propósito, progresso, decisões, validação e resultados, mas não fornece uma visão rápida e padronizada sobre:

- o que o plano implementa;
- quais áreas do repositório serão afetadas;
- quais arquivos e diretórios foram realmente modificados;
- qual foi a responsabilidade de cada alteração.

Essa ausência aumenta o custo de leitura do ExecPlan, principalmente para novos contribuidores, revisores e agentes que precisam retomar uma implementação sem contexto prévio.

A proposta busca tornar o ExecPlan mais fácil de consultar antes, durante e depois da implementação, sem substituir as seções existentes.

## 3. Problema

Atualmente, um leitor precisa percorrer várias seções do ExecPlan para compreender o escopo geral da implementação.

Após a execução, também não existe uma seção obrigatória que consolide a estrutura modificada do repositório e explique, arquivo por arquivo, o que foi alterado.

Isso pode causar:

- dificuldade para compreender rapidamente o objetivo do plano;
- divergência entre o que foi planejado e o que foi implementado;
- perda de rastreabilidade sobre arquivos adicionados ou modificados;
- duplicação de esforço durante revisão, manutenção ou retomada do trabalho;
- dependência excessiva de comandos Git para compreender o resultado da implementação.

## 4. Objetivos

Esta RFC possui os seguintes objetivos:

1. padronizar um resumo inicial para todo ExecPlan;
2. padronizar um inventário final das alterações realizadas;
3. melhorar a rastreabilidade entre o plano e o estado real do repositório;
4. facilitar a leitura por pessoas sem conhecimento prévio do projeto;
5. manter o ExecPlan coerente com sua natureza de documento vivo;
6. permitir uma verificação objetiva entre o conteúdo do plano e as alterações reportadas pelo controle de versão.

## 5. Não objetivos

Esta RFC não pretende:

- substituir as seções `Propósito / Visão Geral`, `Progresso` ou `Resultados e Retrospectiva`;
- transformar o ExecPlan em um changelog completo;
- reproduzir toda a estrutura do repositório;
- registrar arquivos que foram apenas planejados, mas não modificados;
- substituir `git status`, `git diff` ou outras ferramentas de controle de versão;
- definir um novo fluxo de aprovação para ExecPlans;
- alterar a finalidade principal do `PLANS.md`.

## 6. Proposta

Todo ExecPlan deve conter obrigatoriamente as seguintes novas seções:

1. `Resumo Executivo`;
2. `Resumo das Alterações`.

Essas seções devem ser mantidas atualizadas durante toda a execução do plano.

### 6.1. Resumo Executivo

O `Resumo Executivo` deve ser posicionado imediatamente após:

1. o aviso de que o ExecPlan é um documento vivo;
2. a referência ao arquivo `PLANS.md`.

Ele deve aparecer antes da seção `Propósito / Visão Geral`.

A seção deve conter, no máximo, três parágrafos curtos e explicar:

- o que será criado, alterado ou removido;
- quais arquivos, módulos, serviços ou áreas principais serão afetados;
- qual resultado observável é esperado após a conclusão.

O conteúdo deve refletir o escopo atual do ExecPlan. Caso a implementação mude de direção, o resumo deve ser atualizado.

O `Resumo Executivo` não deve ser usado como registro de progresso.

#### 6.1.1. Modelo

    ## Resumo Executivo

    Este ExecPlan implementa <descrição breve da alteração>.

    A implementação afeta <principais arquivos, módulos, serviços ou áreas do repositório>.

    Após a conclusão, <resultado observável esperado>.

### 6.2. Resumo das Alterações

O `Resumo das Alterações` deve ser posicionado próximo ao final do ExecPlan, depois da seção `Interfaces e Dependências` e antes da nota final de revisão.

A seção deve representar somente o estado real da implementação.

Ela deve conter:

1. uma árvore dos caminhos afetados;
2. um status ao lado de cada arquivo ou diretório;
3. uma subseção individual para cada arquivo adicionado ou alterado;
4. uma descrição de, no máximo, três linhas para cada alteração.

Arquivos que foram planejados, mas não modificados, não devem ser incluídos.

## 7. Especificação da Árvore de Alterações

A árvore deve usar caminhos relativos à raiz do repositório.

Cada item afetado deve ser seguido por uma seta `->` e por um dos seguintes status:

- `ADICIONADO`: o arquivo ou diretório não existia antes da implementação;
- `ALTERADO`: o arquivo ou diretório já existia e foi modificado.

### 7.1. Regras para diretórios

Um diretório deve ser marcado como `ADICIONADO` somente quando ele próprio tiver sido criado durante a implementação.

Um diretório existente deve ser marcado como `ALTERADO` quando contiver pelo menos um arquivo adicionado ou alterado pelo ExecPlan.

Diretórios pais podem ser exibidos para preservar o contexto do caminho.

Arquivos irmãos não alterados não devem ser incluídos apenas para reproduzir a árvore completa do repositório.

### 7.2. Exemplo

    ## Resumo das Alterações

    ### Estrutura Alterada

    repository-root/
    ├── src/                                      -> ALTERADO
    │   ├── application/                          -> ALTERADO
    │   │   └── feature_service.py                -> ADICIONADO
    │   └── domain/                               -> ALTERADO
    │       └── feature.py                        -> ALTERADO
    ├── tests/                                    -> ALTERADO
    │   └── test_feature_service.py               -> ADICIONADO
    └── pyproject.toml                            -> ALTERADO

## 8. Especificação das Descrições Individuais

Após a árvore, o ExecPlan deve conter uma subseção para cada arquivo adicionado ou alterado.

O título da subseção deve apresentar o caminho completo do arquivo relativo à raiz do repositório.

Cada descrição deve ter, no máximo, três linhas e informar:

- o que foi alterado;
- por que a alteração foi necessária;
- qual comportamento, responsabilidade ou resultado passou a existir.

Arquivos não relacionados não devem ser agrupados em uma única subseção.

Um diretório somente deve receber uma subseção própria quando sua criação representar uma responsabilidade arquitetural relevante.

### 8.1. Exemplo

    ### `src/application/feature_service.py`

    Adicionado o serviço de aplicação responsável por coordenar o fluxo da funcionalidade.
    Ele valida a entrada, executa a operação de domínio e retorna o estado resultante.

    ### `src/domain/feature.py`

    Alterada a entidade de domínio para suportar a nova transição de estado.
    A mudança mantém a regra de negócio na camada de domínio e impede transições inválidas.

    ### `tests/test_feature_service.py`

    Adicionados testes para execução bem-sucedida, entrada inválida e falhas de domínio.
    Os testes demonstram o comportamento esperado do novo serviço de aplicação.

    ### `pyproject.toml`

    Adicionada a dependência necessária para a nova implementação.
    A versão foi fixada para preservar instalações reproduzíveis.

## 9. Regras de Manutenção

O `Resumo Executivo` e o `Resumo das Alterações` fazem parte do ExecPlan como documento vivo.

Durante a implementação, devem ser aplicadas as seguintes regras:

- quando o escopo mudar, atualizar o `Resumo Executivo`;
- quando um arquivo for criado, adicioná-lo à árvore como `ADICIONADO`;
- quando um arquivo existente for modificado, adicioná-lo à árvore como `ALTERADO`;
- quando a descrição de uma mudança evoluir, atualizar sua subseção;
- quando uma alteração planejada for abandonada antes de modificar o repositório, removê-la do resumo;
- quando uma alteração for abandonada depois de iniciada, registrar a decisão no `Registro de Decisões`;
- quando um arquivo for movido ou renomeado, representar o caminho final e explicar a operação;
- quando uma alteração for revertida integralmente, removê-la do resumo final.

## 10. Validação

Ao concluir o ExecPlan, o autor ou agente executor deve comparar o `Resumo das Alterações` com o estado reportado pelo controle de versão.

Os comandos mínimos recomendados são:

    git status --short

    git diff --name-status

Quando arquivos já estiverem preparados para commit, também pode ser utilizado:

    git diff --cached --name-status

O `Resumo das Alterações` deve ser consistente com os arquivos reportados por esses comandos.

A validação não exige que todos os arquivos não rastreados do repositório pertençam ao ExecPlan. O autor deve distinguir alterações relacionadas ao plano de mudanças externas ou preexistentes.

## 11. Critérios de Aceitação

A proposta será considerada corretamente implementada quando:

1. o `PLANS.md` declarar `Resumo Executivo` e `Resumo das Alterações` como seções obrigatórias;
2. o esqueleto oficial de ExecPlan incluir ambas as seções nas posições definidas;
3. o `Resumo Executivo` possuir limite de três parágrafos curtos;
4. a árvore usar caminhos relativos à raiz do repositório;
5. cada item afetado usar `-> ADICIONADO` ou `-> ALTERADO`;
6. a árvore exibir somente caminhos afetados e os diretórios pais necessários;
7. cada arquivo afetado possuir uma subseção individual;
8. cada descrição possuir, no máximo, três linhas;
9. o resumo final representar somente alterações realmente executadas;
10. a documentação orientar a validação por meio do controle de versão.

## 12. Alterações no Esqueleto do ExecPlan

O esqueleto oficial deve passar a seguir esta estrutura:

    # <Descrição curta e orientada à ação>

    Este ExecPlan é um documento vivo. As seções `Progresso`, `Surpresas e Descobertas`, `Registro de Decisões`, `Resultados e Retrospectiva` e `Resumo das Alterações` devem ser mantidas atualizadas conforme o trabalho avança.

    Se o arquivo `PLANS.md` estiver versionado no repositório, referencie aqui o caminho até ele a partir da raiz e informe que este documento deve ser mantido de acordo com o `PLANS.md`.

    ## Resumo Executivo

    Resuma o que este ExecPlan implementará ou está implementando.

    Informe as principais áreas do repositório afetadas pelo trabalho.

    Declare o resultado observável esperado após a conclusão.

    ## Propósito / Visão Geral

    Explique em poucas frases o que alguém ganha com esta alteração e como poderá verificar seu funcionamento.

    ## Progresso

    Use uma lista com caixas de seleção para registrar o estado real do trabalho.

    ## Surpresas e Descobertas

    Documente comportamentos inesperados, erros, otimizações ou aprendizados.

    ## Registro de Decisões

    Registre as decisões tomadas, suas justificativas, datas e autores.

    ## Resultados e Retrospectiva

    Resuma os resultados, lacunas e aprendizados da implementação.

    ## Contexto e Orientação

    Descreva o estado atual relevante para a tarefa e os principais caminhos do repositório.

    ## Plano de Trabalho

    Descreva a sequência de alterações e adições.

    ## Etapas Concretas

    Informe os comandos exatos, o diretório de execução e as saídas esperadas.

    ## Validação e Aceitação

    Descreva os comportamentos observáveis que comprovam o funcionamento.

    ## Idempotência e Recuperação

    Explique como repetir, recuperar ou reverter etapas com segurança.

    ## Artefatos e Notas

    Inclua registros, diffs, logs ou trechos importantes.

    ## Interfaces e Dependências

    Nomeie bibliotecas, módulos, serviços, interfaces e assinaturas necessárias.

    ## Resumo das Alterações

    ### Estrutura Alterada

    repository-root/
    ├── path/
    │   └── added_file.py                         -> ADICIONADO
    └── existing_file.py                          -> ALTERADO

    ### `path/added_file.py`

    Descreva a adição em, no máximo, três linhas.
    Informe sua responsabilidade e o comportamento resultante.

    ### `existing_file.py`

    Descreva a alteração em, no máximo, três linhas.
    Informe por que ela foi necessária e qual comportamento mudou.

Na parte inferior do ExecPlan, deve permanecer a nota obrigatória de revisão.

A nota de revisão documenta mudanças realizadas no próprio ExecPlan. O `Resumo das Alterações` documenta mudanças realizadas no repositório.

## 13. Impactos

### 13.1. Impactos positivos

A adoção desta RFC deve:

- reduzir o tempo necessário para compreender um ExecPlan;
- melhorar a rastreabilidade das alterações;
- facilitar revisões técnicas;
- ajudar novos contribuidores a navegar pelo repositório;
- permitir que agentes retomem uma implementação com menos ambiguidade;
- tornar explícita a diferença entre escopo planejado e resultado implementado.

### 13.2. Custos e limitações

A proposta adiciona trabalho de manutenção ao ExecPlan.

O autor ou agente executor deverá atualizar a árvore e as descrições sempre que novos arquivos forem afetados.

Em implementações com grande quantidade de arquivos, o `Resumo das Alterações` poderá crescer significativamente. Ainda assim, a limitação de três linhas por arquivo reduz o risco de descrições excessivamente detalhadas.

## 14. Compatibilidade

Esta RFC é compatível com ExecPlans existentes, pois adiciona novas seções sem remover ou redefinir as seções obrigatórias atuais.

ExecPlans já concluídos não precisam ser migrados, salvo quando forem retomados ou revisados.

Novos ExecPlans criados após a aprovação desta RFC devem seguir o formato atualizado.

ExecPlans em andamento devem incorporar as novas seções na próxima atualização relevante.

## 15. Alternativas Consideradas

### 15.1. Manter apenas `Resultados e Retrospectiva`

Esta alternativa foi rejeitada porque a seção possui foco na avaliação dos resultados, lacunas e aprendizados, e não em um inventário estruturado dos arquivos alterados.

### 15.2. Usar somente comandos Git

Esta alternativa foi rejeitada porque os comandos Git mostram os caminhos afetados, mas não explicam a responsabilidade ou a motivação de cada alteração.

Além disso, um ExecPlan deve continuar compreensível mesmo sem acesso ao histórico completo da execução.

### 15.3. Adicionar somente a árvore

Esta alternativa foi rejeitada porque a árvore melhora a navegação, mas não explica o que foi feito em cada arquivo.

### 15.4. Criar um arquivo de changelog separado

Esta alternativa foi rejeitada porque introduziria outro documento que precisaria ser mantido e sincronizado com o ExecPlan.

A proposta mantém as informações diretamente no documento que orienta e registra a implementação.

### 15.5. Incluir arquivos planejados e implementados na mesma árvore

Esta alternativa foi rejeitada porque dificultaria distinguir intenção de execução real.

O `Plano de Trabalho` já documenta as alterações previstas. O `Resumo das Alterações` deve registrar somente o resultado efetivo.

## 16. Riscos

Os principais riscos identificados são:

- o resumo ficar desatualizado em relação ao repositório;
- descrições excederem o limite de três linhas;
- a árvore reproduzir caminhos não afetados;
- autores interpretarem diretórios pais como novos diretórios;
- mudanças externas ao ExecPlan serem incluídas incorretamente;
- renomeações ou remoções não serem representadas de forma clara.

Esses riscos são mitigados pelas regras de manutenção e pela validação obrigatória com comandos de controle de versão.

## 17. Questões em Aberto

Antes da aprovação final, devem ser avaliadas as seguintes questões:

1. os status `REMOVIDO`, `RENOMEADO` e `MOVIDO` devem ser incluídos em uma versão futura;
2. o limite de três linhas deve ser validado manualmente ou por ferramenta automatizada;
3. o repositório deve fornecer um script para gerar a árvore a partir do `git diff`;
4. a numeração desta RFC deve seguir uma convenção global ou específica do projeto;
5. o `Resumo das Alterações` deve ser obrigatório em ExecPlans exclusivamente investigativos ou de prototipagem sem alterações permanentes.

Até que essas questões sejam decididas, esta proposta padroniza somente os status `ADICIONADO` e `ALTERADO`.

## 18. Plano de Implementação

A implementação desta RFC deve ocorrer nas seguintes etapas:

1. adicionar ao `PLANS.md` as regras do `Resumo Executivo`;
2. adicionar ao `PLANS.md` as regras do `Resumo das Alterações`;
3. atualizar a lista de seções vivas obrigatórias;
4. atualizar o esqueleto oficial do ExecPlan;
5. adicionar exemplos de árvore e descrições individuais;
6. adicionar as regras de validação com Git;
7. revisar a consistência dos termos em português;
8. validar a nova estrutura por meio de um ExecPlan de exemplo.

## 19. Estratégia de Adoção

Após a aprovação:

- novos ExecPlans devem aplicar imediatamente a estrutura proposta;
- ExecPlans em andamento devem ser atualizados na próxima modificação;
- ExecPlans concluídos permanecem válidos no formato anterior;
- revisores devem verificar a coerência entre a árvore, as descrições e o diff;
- desvios devem ser registrados no `Registro de Decisões` do próprio ExecPlan.

## 20. Decisão

Esta seção deve ser preenchida após a revisão da proposta.

- **Decisão:** Pendente
- **Responsável pela decisão:** A definir
- **Data:** A definir
- **Justificativa:** A definir

## 21. Histórico de Revisões

- **2026-08-04:** Criação da RFC a partir dos requisitos de resumo inicial e inventário final de alterações para ExecPlans.
