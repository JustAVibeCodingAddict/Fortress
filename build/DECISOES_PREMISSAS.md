# Registro de decisões e premissas da construção

Decisões tomadas pelo agente principal (Chief Security Architect) durante a construção do pacote, com justificativa. Premissas conservadoras adotadas onde faltou informação. Nenhuma reduz o escopo de `build/spec/FORTRESS_SPEC.md`, `build/spec/AGENT_ORCHESTRATION_original.md` ou `build/spec/PROMPT_CLAUDE.md`; ampliações estão indicadas.

## Decisões

| ID | Decisão | Justificativa |
|---|---|---|
| DEC-001 | Documentação em português do Brasil; identificadores, estados e códigos em ASCII/inglês (`PASS`, `ACT-3`, `IAM-004`) | Idioma do usuário e da especificação; identificadores estáveis para ferramentas e *grep* |
| DEC-002 | Pacote no formato *Agent Skills*: `SKILL.md` com *frontmatter* `name: fortress` (minúsculas) e corpo < 500 linhas; detalhes em arquivos carregados sob demanda | O padrão exige `name` em minúsculas; divulgação progressiva economiza contexto. O diretório é entregue como `FORTRESS/` conforme pedido; a instalação o copia como `fortress/` (README) |
| DEC-003 | Separar `core/` (regras operacionais da própria skill) de `modules/` (requisitos de segurança do sistema avaliado/construído) | Evita que módulos redefinam estados, gates ou autorização |
| DEC-004 | `core/padrao-modulos.md` como contrato que prevalece sobre os módulos | Permite escrita paralela por vários agentes sem divergência |
| DEC-005 | Requisitos em blocos com 10 campos fixos, validados por `tools/validate_fortress.py`; matriz de rastreabilidade e checklists de gate **gerados** a partir dos blocos | Garante que todo requisito tenha verificação, evidência e PASS/FAIL; elimina divergência entre módulos, matriz e checklists |
| DEC-006 | Classes de ação `ACT-0`…`ACT-6` | Atende às seis categorias exigidas (análise passiva, teste não intrusivo, teste intrusivo, mudanças em dev/HML/PRD) e acrescenta `ACT-0` (orientação) para distinguir orientar, inspecionar, testar e executar. O prefixo evita colisão com níveis L1–L3 do ASVS e itens A01.. do OWASP Top 10 |
| DEC-007 | Gate `G0` (intake, escopo e autorização) antes dos sete gates da especificação | A autorização precisa de um ponto de decisão explícito antes de qualquer atividade |
| DEC-008 | Força de evidência `E0`–`E3` (ampliação) | Torna verificável a regra "não declarar controle sem evidência": alegação (`E0`) nunca sustenta `PASS` |
| DEC-009 | Severidade por impacto × probabilidade (4×4) com regras de contexto; CVSS v4.0, EPSS, KEV e SSVC como insumos | A especificação exige metodologia explícita e proíbe tratar CVSS como risco completo |
| DEC-010 | Achado Crítico aberto torna o gate `REPROVADO` sempre; prosseguir só por decisão de risco registrada, sem converter em aprovação | Coerência com "nunca marcar como aprovado o que não passou" |
| DEC-011 | Perfis `P1`–`P3` com regra do máximo; desconhecido → `P2`; requisitos `P1` são controles fundamentais | Proporcionalidade sem reduzir controles fundamentais (spec §11) |
| DEC-012 | Proibições absolutas PRH-01 a PRH-12, não excepcionáveis; DoS/estresse contra produção proibido mesmo a pedido | Entre a especificação ("sem autorização específica") e o prompt ("não realizar DoS"), adotou-se a regra mais restritiva; testes de carga legítimos só em ambiente isolado |
| DEC-013 | Mapa de fronteiras de tópicos com um módulo dono por tópico | Impede duplicação e contradição entre módulos |
| DEC-014 | Templates adicionais T12 (autorização/regras de engajamento), T13 (incidente) e T14 (delegação e quadro de tarefas) | Necessários para operacionalizar `ACT-3`, resposta a incidentes e orquestração (ampliação) |
| DEC-015 | Verificação de referências centralizada em `references/REFERENCIAS.md`; módulos citam `REF-NNN` e não declaram verificação própria | Uma fonte de verdade para versões; orçamento de busca limitado e hosts oficiais bloqueados pela *allowlist* de rede desta construção |
| DEC-016 | Após a interrupção por limite de uso (2026-12-05, 14 agentes em paralelo), relançamento em lotes; autores de módulos no modelo Sonnet, integração e revisão independente no Opus; gravação incremental obrigatória | Concluir o trabalho dentro da cota de uso sem abrir mão de agentes reais nem da revisão independente; diversidade de modelos também reduz o viés compartilhado entre autor e revisor |
| DEC-017 | Autorização em chat aceita para `ACT-2` em ativos próprios em `P1`/`P2`, com campos mínimos; `P3` exige T12 formal; `ACT-3` sempre T12 | Proporcionalidade com rastreabilidade |
| DEC-018 | Definição de "mudança relevante" (comportamento, configuração de segurança, permissões, dependências, esquema de dados, infraestrutura) | O prompt exige aprovação para mudanças relevantes em sistemas existentes; sem definição, a regra seria ambígua |
| DEC-019 | Regras de amostragem para `PASS` agregado (n/N, justificativa, uniformidade evidenciada; vedada em autorização de *endpoints* críticos `P3`) | Evita extrapolação silenciosa |
| DEC-020 | IDs locais de templates (`A-`, `FD-`, `ID-`, `TH-`, `AB-`, `REM-`, `TC-`) e `DEC-` registrados no contrato | Sugestão do agente de templates (TASK-022) |
| DEC-021 | Versão `1.0.0-rc.1` | Pacote completo em estrutura, mas sem piloto em projeto real; "rc" comunica a maturidade honestamente |
| DEC-022 | Validador verifica estrutura e consistência, não correção técnica | A correção técnica depende de revisão independente e de uso em campo; declarado no relatório de qualidade |

## Premissas

| ID | Premissa | Efeito |
|---|---|---|
| PRE-001 | Público principal: agentes de IA de codificação (Claude Code e similares) e equipes de engenharia/segurança que os supervisionam | Linguagem imperativa e formatos de resposta prontos |
| PRE-002 | Exemplos regulatórios priorizam Brasil (LGPD, ANPD, Marco Civil), com menções a UE e EUA; toda obrigação legal é marcada "a confirmar com jurídico" | Evita aconselhamento jurídico implícito |
| PRE-003 | Normas pagas (ISO/IEC, PCI DSS) são citadas por identificador de controle, sem reprodução de texto | Respeito a direitos autorais |
| PRE-004 | Ferramentas citadas são exemplos sem endosso; sua disponibilidade no ambiente do usuário não foi verificada | O agente deve verificar antes de usar e nunca instalar fora do escopo |
| PRE-005 | Datas de referência da construção: 2026-12-05 a 2026-12-11 | Datas de verificação no registro de referências |
| PRE-006 | Nenhum sistema real foi testado durante a construção; todos os exemplos são fictícios | Exemplos não contêm segredos nem dados reais |
