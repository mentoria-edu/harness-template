---
id: RFC-0003
title: Ciclo de Vida e Metadados das RFCs
category: standards-track
status: draft
authors:
  - A definir
reviewers: []
created: 2026-08-06
updated: 2026-08-06
decision_date: null
implementation_status: not-started
exec_plans: []
updates: []
obsoletes: []
superseded_by: null
---

# RFC-0003 — Ciclo de Vida e Metadados das RFCs

## Resumo

Esta RFC define o conjunto obrigatório de metadados, as regras de mutabilidade
e o comportamento de evolução das RFCs deste repositório.

A proposta reduz o front matter de quatorze para onze campos, substitui o campo
`updates` por `modifies`, remove da RFC o acompanhamento duplicado da
implementação e elimina o campo `obsoletes`.

Depois de decidida, uma RFC preserva seu conteúdo normativo. Alterações
editoriais sem mudança de significado continuam permitidas. Quando uma RFC
futura substituir integralmente uma RFC aceita, somente `superseded_by` será
preenchido na RFC antiga; seu `status` continuará sendo `accepted`.

## Estado deste documento

Esta RFC está em estado `draft`. Seu conteúdo pode mudar durante a elaboração
e a revisão.

A decisão solicitada é a adoção de um modelo no qual:

- a RFC registra a proposta, a decisão e suas consequências;
- os ExecPlans registram a execução da decisão;
- a RFC nova declara quais RFCs anteriores modifica;
- uma alteração parcial não modifica o arquivo da RFC antiga;
- uma substituição integral preenche apenas `superseded_by` na RFC antiga;
- a vigência é derivada da combinação entre `status` e `superseded_by`.

O front matter deste rascunho ainda segue o padrão vigente de quatorze campos.
Se esta RFC for aceita, seu próprio front matter será migrado para o novo
schema como parte da implementação autorizada por sua decisão.

## Contexto e problema

O padrão atual, definido em `RFC.md`, apresenta quatorze campos no front matter:

- `id`;
- `title`;
- `category`;
- `status`;
- `authors`;
- `reviewers`;
- `created`;
- `updated`;
- `decision_date`;
- `implementation_status`;
- `exec_plans`;
- `updates`;
- `obsoletes`;
- `superseded_by`.

O validador em `scripts/validators/check_rfcs.py` exige todos esses campos,
embora o texto normativo de `RFC.md` declare explicitamente apenas parte deles
como obrigatórios.

Além dessa inconsistência, o modelo atual mistura três responsabilidades:

1. registrar uma decisão histórica;
2. acompanhar a implementação dessa decisão;
3. representar relações entre decisões antigas e novas.

Os campos `implementation_status` e `exec_plans` obrigam uma RFC aceita a ser
alterada quando um ExecPlan começa, termina ou é abandonado. Entretanto,
`PLAN.md` já define o ExecPlan como o documento responsável por acompanhar a
execução.

Os campos `updated` e `updates` diferem apenas por uma letra, embora representem
conceitos completamente diferentes. `updated` representa uma data, enquanto
`updates` representa uma relação entre RFCs. Essa semelhança prejudica a
leitura e favorece erros em documentação, validação e manutenção.

Também existem dois campos para mudanças em RFCs anteriores: `updates`, para
alterações parciais, e `obsoletes`, para substituições integrais. A diferença
entre os dois casos pode ser determinada pela combinação de uma relação
genérica de modificação com `superseded_by`, tornando `obsoletes` redundante.

O estado `superseded` também exige alterar o campo `status` de uma RFC aceita
muitos dias ou anos depois de sua decisão. Essa alteração não é necessária se
a vigência puder ser determinada diretamente por `superseded_by`.

## Objetivos

Esta RFC pretende:

- definir um front matter obrigatório, pequeno e determinístico;
- separar decisão e implementação;
- eliminar a semelhança entre `updated` e `updates`;
- definir quais partes de uma RFC podem mudar em cada etapa;
- preservar o conteúdo normativo das RFCs decididas;
- representar alterações parciais e integrais sem `obsoletes`;
- determinar a vigência sem alterar posteriormente o campo `status`;
- permitir a descoberta dos ExecPlans sem duplicar informações na RFC;
- estabelecer regras verificáveis para relações entre RFCs;
- preservar RFCs rejeitadas, retiradas e substituídas no histórico.

## Não objetivos

Esta RFC não pretende:

- redefinir todas as seções obrigatórias de uma RFC;
- modificar a nomenclatura `RFC-NNNN-titulo-curto.md`;
- alterar o formato dos identificadores `RFC-NNNN`;
- definir a sequência detalhada de implementação da mudança;
- substituir o histórico do Git por um sistema próprio de versões;
- validar automaticamente se uma edição posterior é editorial ou normativa;
- alterar o formato dos ExecPlans, exceto pela adoção de seu campo `rfc` como
  fonte de verdade do relacionamento;
- apagar RFCs rejeitadas, retiradas ou substituídas;
- criar uma lista reversa de modificações dentro das RFCs antigas.

## Convenções e terminologia

Os termos `DEVE`, `NÃO DEVE`, `DEVERIA`, `NÃO DEVERIA` e `PODE`, quando
escritos em maiúsculas, indicam os níveis de requisito definidos nesta RFC.

Nesta RFC:

- **conteúdo normativo** é qualquer texto que altere requisitos, contratos,
  comportamentos, critérios de aceitação, compatibilidade ou consequências;
- **alteração editorial** é uma correção de ortografia, formatação, redação ou
  referência que não muda o significado da RFC;
- **RFC decidida** é uma RFC em `accepted`, `rejected` ou `withdrawn`;
- **atualização parcial** modifica parte de uma RFC anterior sem encerrar a
  vigência do restante;
- **substituição integral** encerra a vigência de uma RFC anterior;
- **RFC efetiva** é uma RFC com `status: accepted` e `superseded_by: null`;
- **RFC modificadora** é a RFC que relaciona RFCs anteriores em `modifies`;
- **RFC substituta** é a RFC identificada pelo campo `superseded_by` de outra
  RFC.

## Requisitos

1. Toda RFC DEVE possuir exatamente os onze campos definidos nesta proposta.

2. Metadados desconhecidos ou removidos DEVEM ser rejeitados pelo validador.

3. O identificador de uma RFC DEVE permanecer imutável desde sua criação.

4. Uma RFC em `draft` ou `under-review` PODE ter sua proposta e seus metadados
   alterados durante a elaboração.

5. O conteúdo normativo de uma RFC decidida NÃO DEVE ser alterado diretamente.

6. Uma alteração normativa posterior DEVE ser registrada em uma nova RFC.

7. Alterações editoriais em uma RFC decidida PODEM ser realizadas diretamente,
   desde que não modifiquem seu significado.

8. Uma alteração editorial DEVE atualizar o campo `updated`.

9. O campo `updated` DEVE representar a data da última revisão do conteúdo,
   não a data da última modificação física do arquivo.

10. O preenchimento isolado de `superseded_by` NÃO DEVE alterar `updated`.

11. O Git DEVE preservar o histórico das alterações editoriais e relacionais.

12. O validador NÃO DEVE tentar determinar semanticamente se uma alteração foi
    editorial ou normativa.

13. A relação entre uma RFC e seus ExecPlans DEVE ser derivada dos ExecPlans
    que referenciam a RFC.

14. Uma RFC nova DEVE usar `modifies` para declarar RFCs anteriores que ela
    altera, tanto parcial quanto integralmente.

15. O campo `modifies` DEVE ficar congelado depois da decisão da RFC.

16. Uma alteração parcial NÃO DEVE modificar os metadados da RFC antiga.

17. Uma substituição integral DEVE preencher `superseded_by` na RFC antiga.

18. Uma substituição integral NÃO DEVE alterar `status` nem `updated` na RFC
    antiga.

19. Referências entre RFCs NÃO DEVEM formar ciclos.

20. Uma RFC NÃO DEVE referenciar a si própria em `modifies` ou
    `superseded_by`.

21. RFCs rejeitadas, retiradas ou substituídas NÃO DEVEM ser apagadas nem ter
    seus identificadores reutilizados.

## Proposta

### Front matter obrigatório

Depois da adoção desta RFC, toda RFC deverá começar com um front matter
equivalente ao seguinte:

    ---
    id: RFC-0003
    title: Ciclo de Vida e Metadados das RFCs
    category: standards-track
    status: draft
    authors:
      - Nome
    reviewers: []
    created: 2026-08-06
    updated: 2026-08-06
    decision_date: null
    modifies: []
    superseded_by: null
    ---

O schema será fechado. Somente os seguintes campos serão permitidos:

- `id`: identificador único e permanente no formato `RFC-NNNN`;
- `title`: título curto e específico;
- `category`: categoria técnica da RFC;
- `status`: estado editorial da RFC;
- `authors`: lista não vazia de autores;
- `reviewers`: lista de revisores, podendo estar vazia;
- `created`: data original de criação;
- `updated`: data da última revisão do conteúdo;
- `decision_date`: data da aceitação ou rejeição;
- `modifies`: RFCs anteriores modificadas por esta RFC;
- `superseded_by`: RFC que substituiu integralmente este documento.

Os seguintes campos serão removidos:

- `implementation_status`;
- `exec_plans`;
- `updates`;
- `obsoletes`.

O campo `updates` será substituído por `modifies`. Essa troca elimina a
semelhança visual com `updated` e torna explícita a direção da relação: a RFC
que contém o campo é a RFC que modifica os documentos relacionados.

### Categorias

As categorias continuarão sendo:

- `standards-track`;
- `best-current-practice`;
- `informational`;
- `experimental`.

Esta RFC não modifica a semântica das categorias.

### Estados

Os estados permitidos serão:

- `draft`;
- `under-review`;
- `accepted`;
- `rejected`;
- `withdrawn`.

O valor `superseded` será removido.

As transições normais serão:

    draft <-> under-review
    draft -> withdrawn
    under-review -> withdrawn
    under-review -> accepted
    under-review -> rejected

Os estados `accepted`, `rejected` e `withdrawn` serão terminais.

Uma RFC aceita continuará com `status: accepted` mesmo depois de ser
integralmente substituída. Sua vigência será determinada por `superseded_by`.

### Determinação da vigência

Uma RFC será considerada efetiva quando:

    status == accepted
    e
    superseded_by == null

Uma RFC será considerada historicamente aceita, mas não vigente, quando:

    status == accepted
    e
    superseded_by != null

Essa separação permite que `status` preserve a decisão original. O campo
`superseded_by` representa um acontecimento posterior e independente da
decisão que aceitou a RFC antiga.

RFCs `rejected` e `withdrawn` nunca serão consideradas efetivas.

### Semântica de `updated`

O campo `updated` registrará a data da última revisão do conteúdo da RFC.

São exemplos de mudanças que exigem atualizar `updated`:

- alteração da proposta enquanto a RFC está em elaboração;
- inclusão de evidências durante a revisão;
- modificação dos requisitos antes da decisão;
- registro da decisão;
- correção editorial posterior.

O preenchimento de `superseded_by` não representa uma revisão do conteúdo da
RFC antiga. Portanto, essa alteração não atualizará `updated`.

O campo `updated` não pretende reproduzir a data da última alteração física do
arquivo. Essa informação continuará disponível no histórico do Git.

### Mutabilidade antes da decisão

Enquanto estiver em `draft` ou `under-review`, uma RFC poderá alterar:

- `title`;
- `category`;
- `status`;
- `authors`;
- `reviewers`;
- `updated`;
- `decision_date`;
- `modifies`;
- proposta;
- requisitos;
- alternativas;
- impactos;
- demais seções necessárias à decisão.

O campo `id` e a data `created` permanecerão imutáveis desde a criação da RFC.

`superseded_by` deverá permanecer `null` durante a elaboração e revisão.

### Mutabilidade depois da decisão

Depois de `accepted`, `rejected` ou `withdrawn`, ficarão congelados:

- `id`;
- `title`;
- `category`;
- `status`;
- `authors`;
- `reviewers`;
- `created`;
- `decision_date`;
- `modifies`;
- requisitos;
- proposta;
- alternativas;
- decisão;
- consequências aceitas.

Alterações editoriais sem mudança de significado poderão modificar o conteúdo
e o campo `updated`.

Uma RFC aceita poderá receber posteriormente um valor em `superseded_by`
quando outra RFC a substituir integralmente.

O preenchimento de `superseded_by` será a única alteração de metadado permitida
em razão da existência de uma RFC futura.

Uma RFC rejeitada ou retirada deverá manter `superseded_by: null`.

### Relação com ExecPlans

A RFC não armazenará `implementation_status` nem `exec_plans`.

Cada ExecPlan continuará declarando a RFC relacionada em seu próprio front
matter:

    rfc: RFC-0003

A lista de ExecPlans e o estado agregado da implementação serão derivados
desses documentos.

A criação, conclusão ou abandono de um ExecPlan não exigirá modificação da
RFC. O ExecPlan será a fonte de verdade sobre a execução.

Uma ferramenta de consulta poderá procurar todos os ExecPlans cujo campo `rfc`
corresponda ao identificador desejado.

### Alteração parcial

Uma RFC que modifique apenas parte de outra deverá declarar:

    modifies:
      - RFC-0003

Depois da aceitação da RFC nova, a RFC antiga permanecerá completamente
inalterada.

A regra vigente será obtida pela leitura conjunta:

1. da RFC original efetiva;
2. das RFCs efetivas que a relacionam em `modifies`.

Em caso de conflito, a RFC modificadora deverá identificar explicitamente o
requisito anterior que está alterando e declarar qual comportamento passa a
prevalecer. Uma RFC não deverá depender apenas da ordem dos identificadores
para resolver conflitos normativos.

Uma RFC em `draft`, `under-review`, `rejected` ou `withdrawn` não produzirá
efeito normativo sobre as RFCs relacionadas em `modifies`.

### Substituição integral

Uma RFC que substitua integralmente outra também deverá usar `modifies`:

    modifies:
      - RFC-0003

Depois da aceitação da RFC nova, somente o campo `superseded_by` da RFC antiga
será alterado:

    status: accepted
    updated: <data-da-última-revisão-do-conteúdo>
    superseded_by: RFC-0010

O `status` continuará `accepted`, pois representa a decisão histórica original.

O campo `updated` continuará com a data da última revisão do conteúdo, pois o
preenchimento de `superseded_by` é uma alteração relacional.

A RFC substituta deverá conter a RFC antiga em `modifies`. Essa reciprocidade
permitirá distinguir substituição integral de alteração parcial.

Uma RFC poderá substituir mais de uma RFC anterior. Nesse caso, cada RFC
substituída deverá receber o identificador da mesma RFC substituta em
`superseded_by`.

### Cadeias de substituição

Uma RFC substituta poderá ser substituída posteriormente por outra RFC.

Por exemplo:

    RFC-0003.superseded_by = RFC-0010
    RFC-0010.superseded_by = RFC-0015
    RFC-0015.superseded_by = null

Nesse caso, a RFC vigente ao final da cadeia será a `RFC-0015`.

Cada campo `superseded_by` apontará para a substituta imediata. Ele não será
reescrito para apontar diretamente para a RFC mais recente.

A cadeia deverá ser acíclica e todas as RFCs substitutas deverão possuir
`status: accepted`.

### Validação automática

O validador deverá verificar:

- presença exata dos onze campos;
- ausência de campos desconhecidos;
- ausência de `implementation_status`, `exec_plans`, `updates` e `obsoletes`;
- tipos e formatos dos campos;
- correspondência entre nome do arquivo e `id`;
- unicidade dos identificadores;
- existência das RFCs referenciadas;
- ausência de autorreferências;
- ausência de ciclos em `modifies`;
- ausência de ciclos em `superseded_by`;
- validade das categorias e estados;
- obrigatoriedade de `decision_date` para `accepted` e `rejected`;
- uso de `decision_date: null` para `draft`, `under-review` e `withdrawn`;
- uso de `superseded_by: null` para RFCs que não estejam `accepted`;
- existência da RFC indicada por `superseded_by`;
- estado `accepted` da RFC indicada por `superseded_by`;
- presença da RFC antiga no campo `modifies` da RFC substituta;
- formato de `updated` como data;
- formato de `modifies` como lista de identificadores.

A imutabilidade histórica e a classificação de alterações editoriais serão
regras de governança verificadas durante a revisão.

O validador não comparará o arquivo com versões anteriores do Git. Portanto,
não tentará verificar automaticamente:

- se `status` foi alterado depois da decisão;
- se `modifies` foi alterado depois da decisão;
- se uma mudança de conteúdo foi realmente editorial;
- se `updated` deveria ter sido modificado em uma revisão específica.

## Alternativas consideradas

### Manter os quatorze campos atuais

Essa alternativa preservaria o validador e o formato existentes.

Foi rejeitada porque `implementation_status` e `exec_plans` duplicam
informações cuja fonte de verdade é o ExecPlan. A duplicação exige
sincronização e torna a RFC dependente da execução posterior.

### Manter o nome `updates`

Essa alternativa evitaria uma migração de nome.

Foi rejeitada porque `updates` e `updated` são visualmente semelhantes, embora
representem conceitos diferentes. O nome `modifies` expressa melhor a direção
da relação e reduz a chance de confusão.

### Usar `modified_by` na RFC antiga

Nesse modelo, uma RFC antiga manteria uma lista das RFCs posteriores que a
modificaram.

Foi rejeitado porque exigiria editar a RFC antiga depois de cada alteração
parcial. Também criaria uma relação reversa mutável e aumentaria a quantidade
de sincronização necessária.

### Manter relações nos dois lados

Nesse modelo, a RFC nova usaria `modifies` e a antiga usaria `modified_by`.

Essa alternativa facilitaria a navegação direta, mas duplicaria a mesma
informação. Divergências entre os dois lados precisariam ser detectadas e
corrigidas.

A proposta mantém a relação em um único lado. A única exceção é
`superseded_by`, necessário para tornar imediatamente visível que uma RFC foi
integralmente substituída.

### Manter `obsoletes`

Essa alternativa conservaria uma indicação direta de substituição integral na
RFC nova.

Foi rejeitada porque a distinção pode ser determinada pela combinação:

- a RFC nova contém a antiga em `modifies`;
- a RFC antiga aponta para a nova em `superseded_by`.

### Alterar `status` para `superseded`

Essa alternativa tornaria o estado da substituição visível no próprio
`status`.

Foi rejeitada porque `status` representa a decisão tomada sobre a RFC. Uma RFC
que foi aceita historicamente não deixa de ter sido aceita quando uma decisão
posterior a substitui.

A vigência será representada por `superseded_by`, preservando
`status: accepted`.

### Atualizar `updated` ao preencher `superseded_by`

Essa alternativa faria `updated` representar qualquer alteração física no
arquivo.

Foi rejeitada porque misturaria revisão de conteúdo com relacionamento
histórico. O campo `updated` representará somente a última revisão do conteúdo;
a data física da alteração relacional permanecerá disponível no Git.

### Tornar o arquivo completamente imutável

Nesse modelo, nem mesmo `superseded_by` seria preenchido depois da decisão.
Toda relação seria calculada exclusivamente a partir de RFCs posteriores.

Essa alternativa oferece maior imutabilidade, mas dificulta identificar a
vigência ao abrir apenas a RFC antiga.

A proposta permite apenas um envelope relacional mínimo e controlado.

### Manter a RFC como documento vivo

Nesse modelo, requisitos e decisões poderiam ser reescritos sempre que a
arquitetura mudasse.

Essa alternativa foi rejeitada porque tornaria difícil reconstruir o que foi
decidido e por quê. O histórico do Git não substitui relações normativas
explícitas entre decisões.

### Registrar correções somente em Errata

Essa alternativa impediria edições editoriais diretas depois da decisão.

Foi rejeitada em favor de alterações editoriais diretas, desde que não mudem
o significado, atualizem `updated` e permaneçam auditáveis pelo Git.

Mudanças normativas continuarão exigindo outra RFC.

## Impactos e consequências

A proposta reduz o número de metadados obrigatórios e torna mais clara a
separação entre RFCs e ExecPlans.

Como consequências positivas:

- RFCs aceitas sofrerão menos alterações operacionais;
- haverá uma única fonte de verdade para a implementação;
- `updated` e `modifies` terão significados visualmente distintos;
- alterações parciais não exigirão editar a RFC antiga;
- o estado histórico `accepted` será preservado;
- substituições integrais serão visíveis ao abrir a RFC antiga;
- relações históricas poderão ser validadas como um grafo;
- o schema ficará menor e fechado.

Como consequências negativas:

- descobrir os ExecPlans exigirá consulta aos próprios ExecPlans;
- atualizações parciais exigirão leitura conjunta de mais de uma RFC;
- descobrir quais RFCs modificam uma RFC antiga exigirá busca por `modifies`;
- distinguir edição editorial de mudança normativa dependerá da revisão;
- a remoção de campos exigirá migração das RFCs existentes;
- uma substituição integral exigirá alterar a RFC nova e `superseded_by` na
  RFC antiga;
- `updated` não corresponderá necessariamente à última alteração física do
  arquivo.

Não são esperados impactos relevantes de desempenho ou operação. A validação
continuará local, determinística e sem dependência de rede.

## Segurança e privacidade

Esta proposta não introduz autenticação, autorização, serviços externos ou
novas dependências de rede.

Os metadados e conteúdos das RFCs não deverão armazenar:

- segredos;
- tokens;
- credenciais;
- dados pessoais desnecessários;
- inventários locais;
- informações operacionais sensíveis.

A derivação de relacionamentos deverá examinar somente arquivos versionados no
repositório.

A validação de YAML continuará usando carregamento seguro, sem construção de
objetos arbitrários.

## Compatibilidade e migração

A redução de quatorze para onze campos é uma mudança incompatível no schema do
front matter.

Depois da aceitação desta RFC, um ExecPlan deverá coordenar:

1. atualização de `RFC.md`;
2. atualização de `scripts/validators/check_rfcs.py`;
3. atualização dos testes do validador;
4. atualização de `ARCHITECTURE.md`;
5. atualização de `docs/c4_model/README.md`, quando necessária;
6. migração das RFCs versionadas.

Durante a migração, deverão ser removidos:

- `implementation_status`;
- `exec_plans`;
- `obsoletes`.

O campo `updates` deverá ser renomeado para `modifies`.

Uma relação existente em `obsoletes` deverá ser migrada da seguinte maneira:

1. adicionar a RFC antiga ao `modifies` da RFC substituta;
2. preencher `superseded_by` na RFC antiga;
3. manter `status: accepted` na RFC antiga;
4. não alterar `updated` apenas em razão dessa migração relacional.

RFCs atualmente marcadas como `superseded` deverão ser migradas para
`status: accepted`, preservando `superseded_by`.

A migração do front matter desta própria RFC, depois de sua aceitação, será
uma exceção única e explicitamente autorizada por sua decisão. Seu conteúdo
normativo e sua decisão não poderão ser alterados durante essa migração.

Depois da ativação do novo validador, o formato anterior deixará de ser aceito.

Uma reversão normativa deste modelo exigirá outra RFC. A simples reversão do
código do validador não deverá ser usada para reabrir a decisão.

## Validação e critérios de aceitação

A proposta será considerada corretamente implementada quando:

- uma RFC com exatamente os onze campos for aceita;
- uma RFC com campo obrigatório ausente for rejeitada;
- uma RFC com campo desconhecido for rejeitada;
- uma RFC contendo `implementation_status`, `exec_plans`, `updates` ou
  `obsoletes` for rejeitada;
- `modifies` aceitar somente uma lista de RFCs existentes;
- uma atualização parcial não exigir alteração na RFC anterior;
- uma substituição integral exigir `superseded_by` na RFC anterior;
- uma RFC com `superseded_by` continuar usando `status: accepted`;
- uma relação integral sem reciprocidade for rejeitada;
- `superseded_by` em RFC rejeitada ou retirada for rejeitado;
- uma autorreferência for rejeitada;
- ciclos de modificação e substituição forem rejeitados;
- referências inexistentes forem rejeitadas;
- ExecPlans relacionados puderem ser encontrados por seu campo `rfc`;
- criar ou concluir um ExecPlan não exigir alteração da RFC;
- preencher `superseded_by` não exigir alteração de `updated`;
- todas as RFCs versionadas estiverem conformes com o novo schema;
- os validadores e a suíte completa de qualidade forem executados com sucesso.

## Questões em aberto

Nenhuma questão material permanece aberta neste rascunho.

Antes de mudar para `under-review`, deverão ser definidos os autores e
revisores responsáveis.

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

## Errata

Nenhuma.
