# M12 — DevSecOps, CI/CD, repositórios e artefatos

| Campo | Valor |
|---|---|
| ID | M12 |
| Código de requisitos | DSO |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: DevSecOps & Supply Chain |
| Autor | Subagente DevSecOps & Supply Chain (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | SDLC seguro, segurança de repositórios de código, pipelines CI/CD, runners, segredos e permissões no pipeline, registries de artefatos, separação de ambientes e integração de testes no pipeline. |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), [modo-secure-build.md](../core/modo-secure-build.md), M03, M04, M07, M11, M13, M14, M18, M20 |

## Sumário

1. [Objetivo e escopo](#1-objetivo-e-escopo)
2. [Ameaças e riscos cobertos](#2-ameaças-e-riscos-cobertos)
3. [Critérios de aplicabilidade](#3-critérios-de-aplicabilidade)
4. [Requisitos obrigatórios](#4-requisitos-obrigatórios)
5. [Recomendações condicionais](#5-recomendações-condicionais)
6. [Procedimentos passo a passo](#6-procedimentos-passo-a-passo)
7. [Ferramentas de verificação possíveis](#7-ferramentas-de-verificação-possíveis)
8. [Evidências esperadas](#8-evidências-esperadas)
9. [Critérios PASS/FAIL](#9-critérios-passfail)
10. [Exceções e escalonamento](#10-exceções-e-escalonamento)
11. [Riscos de implementação e rollback](#11-riscos-de-implementação-e-rollback)
12. [Exemplos seguros e anti-padrões](#12-exemplos-seguros-e-anti-padrões)
13. [Exemplo de atuação do agente](#13-exemplo-de-atuação-do-agente)
14. [Referências oficiais](#14-referências-oficiais)
15. [Relações com outros módulos](#15-relações-com-outros-módulos)
16. [Histórico de alterações](#16-histórico-de-alterações)

## 1. Objetivo e escopo

**Objetivo.** Definir controles verificáveis para que o caminho do código até a produção (repositório, revisão, pipeline, runner, segredo de CI, registry e promoção entre ambientes) não seja a via mais fácil de comprometer o sistema. O módulo alinha o SDLC ao NIST SSDF (SP 800-218, grupos PO, PS, PW e RV) e usa o OWASP Top 10 CI/CD Security Risks como lista de ameaças do pipeline.

**Cobre:**
- Governança do SDLC seguro e mapeamento aos grupos do SSDF.
- Repositórios em GitHub, GitLab, Bitbucket ou equivalente: autenticação, menor privilégio, *branch protection*, revisão, *checks* obrigatórios, tags, commits assinados (condicional), *secret scanning*, *push protection* e varredura de histórico.
- Pipelines CI/CD: controle de fluxo, IAM do pipeline, *poisoned pipeline execution* (PPE), *runners*, permissões de *token*, OIDC, ações/plugins de terceiros, segredos de CI, ambientes protegidos, logs de build, trilha de auditoria.
- Registries de artefatos e de imagens: acesso, imutabilidade, retenção.
- Separação de credenciais entre dev/stage/prod e integração de testes de segurança no pipeline (limiares de bloqueio).

**Não cobre (módulo dono):**
- Dependências, SCA, *lockfiles*, SBOM, VEX, proveniência SLSA, assinatura e verificação de artefatos, imagens base: M13.
- Cofres, rotação de segredos, política de segredos e playbook de resposta a vazamento: M07 (aqui apenas o uso no CI e a ação no repositório).
- Estratégia e programa de testes (SAST/DAST/SCA/fuzzing), limiares e dados de teste: M20 (aqui a integração e o bloqueio no pipeline).
- IaC (scanning, *state*, *plan*, *drift*), admission control e cluster: M11.
- Ciclo de vida de identidades e SSO: M03. Contas privilegiadas e segregação de funções organizacional: M04.
- Centralização de logs, detecção e resposta a incidentes: M14. Segurança de assistentes de código e agentes de IA: M18.

**Sistemas abrangidos:** repositórios e plataformas de VCS (SaaS ou autogeridas), sistemas de CI/CD (GitHub Actions, GitLab CI, Jenkins, Azure Pipelines, CircleCI, Bitbucket Pipelines e similares), *runners*/agentes, registries de pacotes e containers, ambientes de implantação.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Conta de desenvolvedor comprometida | Credencial de colaborador sem MFA é usada para enviar código malicioso ao `main` (ATT&CK: Valid Accounts; CI/CD Security Risk: Insufficient IAM) | Código malicioso em produção | DSO-002, DSO-003, DSO-004 |
| Fluxo de controle insuficiente | Autor aprova o próprio merge ou altera o pipeline para pular verificações (CICD-SEC-1) | Mudança não revisada chega a produção | DSO-003, DSO-004, DSO-005, DSO-007 |
| *Poisoned pipeline execution* | PR de fork altera o workflow ou usa `pull_request_target` com checkout do código do PR e acessa segredos (CICD-SEC-4) | Roubo de segredos, execução de código no CI | DSO-007, DSO-008, DSO-012 |
| Runner persistente ou compartilhado | Runner auto-hospedado em repositório público executa código de terceiros e retém credenciais entre jobs (CICD-SEC-7) | Persistência, movimento lateral na rede interna | DSO-009 |
| Token de pipeline superprivilegiado | `GITHUB_TOKEN` com escrita ampla; chave de cloud estática no CI (CICD-SEC-2, CICD-SEC-5) | Escalada a partir de um job comprometido | DSO-010, DSO-012, DSO-015 |
| Ação/plugin de terceiros adulterado | Tag mutável de ação é reapontada para código malicioso (CICD-SEC-8) | Execução de código arbitrário com segredos do job | DSO-011 |
| Segredo no repositório ou no histórico | Chave de API em commit antigo, ainda válida (CICD-SEC-6; CWE-798) | Acesso direto a sistemas | DSO-006, DSO-012, DSO-020 |
| Segredo em log de build | `env` ou `set -x` imprime token no log público (CICD-SEC-6, CICD-SEC-10) | Vazamento de credenciais | DSO-017 |
| Deploy sem aprovação ou sem segregação | Mesma pessoa edita, aprova e implanta em produção | Fraude, mudança maliciosa | DSO-013, DSO-015 |
| Artefato adulterado após o build | Imagem sobrescrita no registry; artefato promovido diferente do testado (CICD-SEC-9) | Código não testado em produção | DSO-014, DSO-019 |
| Ausência de trilha de auditoria | Mudança de permissão de repositório sem registro (CICD-SEC-10) | Impossibilidade de investigar | DSO-018 |
| Verificações de segurança ausentes ou contornáveis | SAST/segredos/SCA opcionais; limiares ignorados | Vulnerabilidades chegam a produção | DSO-005, DSO-016 |
| SDLC sem critérios | Segurança tratada caso a caso, sem responsável nem registro | Controles inconsistentes | DSO-001 |

## 3. Critérios de aplicabilidade

**Aplica-se** quando existir qualquer repositório com código ou configuração do sistema, qualquer automação de build/teste/deploy (inclusive scripts locais que publicam em produção) ou qualquer registry de artefatos.

**`NOT_APPLICABLE`** (exige justificativa factual verificável):
- Requisitos de CI/CD (DSO-007 a DSO-013, DSO-016, DSO-017): não há pipeline nem automação; todo deploy é manual. Exemplo aceitável: "inventário T02 e busca nos repositórios confirmam ausência de workflows, `Jenkinsfile`, `.gitlab-ci.yml` e agentes; deploy manual por `scp` documentado". Nesse caso, registrar achado de ausência de automação como recomendação, não como conformidade.
- DSO-014: não há registry de artefatos nem de imagens (código implantado direto do VCS). Registrar a premissa.
- DSO-009: nenhum *runner* auto-hospedado; apenas *runners* gerenciados e efêmeros do provedor (verificar a configuração do provedor).

**Profundidade por perfil:**

| Perfil | Profundidade |
|---|---|
| `P1` | Controles fundamentais: MFA no VCS, `main` protegido sem force-push, ≥ 1 revisão (agente revisor distinto só para código escrito por pessoa e como revisão adicional; código gerado por IA exige ≥ 1 revisor humano, conforme G2-1), *secret scanning* com *push protection*, token de pipeline com permissões mínimas, ações fixadas por SHA, nenhum *runner* auto-hospedado em repositório público. Verificação por inspeção (E2). |
| `P2` | Tudo de `P1` com SSO, ≥ 1 revisão humana, *checks* obrigatórios, ambientes protegidos com aprovador diferente do autor, OIDC para cloud, registry com imutabilidade, trilha de auditoria exportada, testes negativos (E3) em repositório de teste. |
| `P3` | Tudo de `P2` com ≥ 2 revisões ou CODEOWNERS em caminhos sensíveis, *runners* efêmeros isolados com política de rede, proteção de pipeline por CODEOWNERS, segregação formal de funções entre autor/aprovador/implantador, retenção de auditoria conforme M14, revisão independente da configuração do VCS/CI e reverificação trimestral por E3. |

Premissa de partida sem informação: `P2`.

## 4. Requisitos obrigatórios

#### DSO-001 — SDLC seguro documentado e mapeado ao NIST SSDF
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com código ou configuração desenvolvido ou mantido pela organização.
- **Requisito:** Documentar o SDLC seguro do sistema em um registro que mapeie as práticas realmente adotadas aos grupos do NIST SSDF (SP 800-218): PO (preparar a organização: papéis, requisitos, ferramentas), PS (proteger o software: código, artefatos, integridade), PW (produzir software bem protegido: projeto, revisão, testes, configuração segura) e RV (responder a vulnerabilidades: recebimento, análise, correção). O registro DEVE indicar, por grupo, o módulo e o requisito FORTRESS que o implementa, o responsável nomeado e as lacunas com estado `PARTIAL` ou `NOT_TESTED`; o mapeamento é indicativo e não declara conformidade.
- **Verificação:** ACT-1: ler o registro e conferir que os quatro grupos têm responsável, ferramenta ou procedimento e evidência apontada; ACT-1: amostrar duas práticas declaradas e localizar o artefato correspondente (ex.: regra de proteção de branch, relatório de SAST).
- **Evidência:** Registro de mapeamento SSDF com responsáveis (E1); artefatos amostrados (E2).
- **PASS:** Os quatro grupos têm responsável e prática mapeada, e as duas amostras são localizadas.
- **FAIL:** Grupo sem responsável ou prática declarada sem artefato correspondente. PARTIAL quando o registro existe mas cobre apenas parte dos grupos, com lacunas listadas e datadas.
- **Gates:** G0, G2, G7
- **Referências:** NIST SSDF SP 800-218 (PO, PS, PW, RV); NIST CSF 2.0 (ID.IM, PR.PS); OWASP SAMM 2.x (Implementation)

#### DSO-002 — Acesso ao VCS com SSO, MFA e menor privilégio
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo repositório em plataforma de VCS (SaaS ou autogerida), inclusive repositórios privados de equipes pequenas.
- **Requisito:** Exigir MFA para todos os membros da organização/grupo no VCS (em `P2`/`P3`, autenticação por SSO do IdP corporativo, com MFA aplicado no IdP, ver M03), conceder papéis por equipe com o mínimo necessário (leitura por padrão; escrita por repositório; administração restrita a N pessoas nominais definido pela organização em `P2`/`P3`, referência 2–5 e mínimo de 2 para não depender de uma só pessoa), proibir contas compartilhadas, remover acesso de ex-membros no desligamento e revisar membros, convidados externos, *deploy keys* e tokens pessoais com escopo de escrita pelo menos semestralmente (trimestralmente em `P3`).
- **Verificação:** ACT-1: inspecionar *exports* fornecidos pelo usuário (MFA obrigatório, SSO, papel padrão de membro, administradores, colaboradores externos, *deploy keys*, tokens); ACT-2 (consulta direta pelo agente via API/CLI com credencial, com autorização escrita `AUT-`): obter os mesmos dados e comparar a lista de membros com o diretório de RH/IdP para apontar contas órfãs; ACT-3 (com T12, em `P2`/`P3`, conta de teste): confirmar que o login sem MFA/SSO é recusado e que conta de teste fora do SSO/acesso condicional não acessa o repositório.
- **Evidência:** Export redigido da configuração de autenticação e da lista de membros/papéis (E2); registro da última revisão de acessos (E1); teste negativo de acesso sem MFA/SSO (E3, obrigatório em `P2`/`P3`).
- **PASS:** MFA obrigatório para 100% dos membros, nenhuma conta compartilhada ou órfã, administradores dentro de N e revisão dentro do prazo; em `P2`/`P3`, teste negativo (E3) recusado.
- **FAIL:** Membro sem MFA, conta órfã ativa, administrador acima de N sem EXC, ou token de escrita sem dono. PARTIAL quando MFA é exigido mas há contas órfãs sem revogação.
- **Gates:** G0, G2, G7
- **Referências:** NIST SSDF SP 800-218 (PO.5, PS.1); OWASP Top 10 CI/CD Security Risks (CICD-SEC-2); CIS Controls v8.1 (5, 6)

#### DSO-003 — Proteção de branches e tags: sem force-push, sem exclusão, sem push direto
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo repositório cujo código é implantado, publicado ou usado como fonte de verdade (ramo padrão, ramos de release e tags de versão).
- **Requisito:** Configurar regras de proteção (branch protection/rulesets) no ramo padrão e nos ramos de release que exijam *pull request*, bloqueiem *force-push* e exclusão, apliquem as regras também a administradores (sem *bypass* permanente; *bypass* só por papel nomeado, com registro em auditoria) e exijam histórico linear ou *merge* controlado conforme a política do time; proteger tags de versão (padrão `v*`) contra criação, reescrita e exclusão por quem não for o papel de release. ⛔ PARE antes de ativar uma regra que bloqueie entregas em andamento (ver seção 6).
- **Verificação:** ACT-1: exportar as regras do repositório e conferir cada controle; ACT-3 (com T12, em repositório de teste ou ramo descartável): tentar `git push --force` e push direto ao ramo protegido com conta de teste e confirmar a recusa.
- **Evidência:** Export da configuração de proteção do ramo e das tags (E2); saída redigida das tentativas recusadas (E3, em `P2`/`P3`).
- **PASS:** Ramo padrão e de release exigem PR, bloqueiam force-push e exclusão, vale para administradores e as tags de versão estão protegidas; teste negativo recusado.
- **FAIL:** Qualquer ramo implantável aceita push direto ou force-push, ou administradores contornam sem registro. PARTIAL quando o ramo padrão é protegido mas ramos de release ou tags não são.
- **Gates:** G2, G3, G6
- **Referências:** NIST SSDF SP 800-218 (PS.1); OWASP Top 10 CI/CD Security Risks (CICD-SEC-1); OpenSSF Scorecard (Branch-Protection); SLSA v1.2 (Source)

#### DSO-004 — Revisão de código obrigatória por pessoa distinta do autor
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo merge no ramo padrão ou em ramos de release.
- **Requisito:** Exigir aprovação de pelo menos 1 revisor diferente do autor em `P1` e `P2` (em `P1` sem segunda pessoa, agente revisor distinto do que escreveu o código vale só para código escrito por pessoa e como revisão adicional, registrando a limitação, conforme G2; código gerado por IA exige ≥ 1 revisor humano em todos os perfis, G2-1, DEC-026 e AIS-025) e de pelo menos 2 revisores ou aprovação de CODEOWNERS em caminhos sensíveis em `P3` (autenticação, autorização, criptografia, pipelines, IaC, manifestos de dependência, migrações); descartar aprovações antigas quando novos commits forem enviados, bloquear a aprovação do último autor do *push* e exigir resolução de conversas antes do merge. Manter arquivo CODEOWNERS para caminhos sensíveis, incluindo `.github/workflows/`, arquivos de pipeline e Dockerfiles.
- **Verificação:** ACT-1: conferir a regra de revisão, o arquivo CODEOWNERS e os caminhos cobertos; ACT-1: amostrar 10 PRs mesclados nos últimos 90 dias (ou todos se menos de 10) e conferir revisor distinto do autor e aprovação posterior ao último commit; ACT-3 (com T12, repositório de teste): tentar mesclar PR com a própria aprovação e confirmar a recusa.
- **Evidência:** Export da regra e do CODEOWNERS (E2); planilha da amostra de PRs com autor, revisor e data (E2); resultado do teste negativo (E3).
- **PASS:** Regra aplicada, CODEOWNERS cobre os caminhos sensíveis e 100% da amostra tem revisor distinto do autor com aprovação válida.
- **FAIL:** Merge sem revisão independente na amostra, autoaprovação possível, ou caminhos sensíveis sem CODEOWNERS em `P3`. PARTIAL quando a regra existe mas aprovações antigas não são descartadas.
- **Gates:** G2
- **Referências:** NIST SSDF SP 800-218 (PW.7); OWASP Top 10 CI/CD Security Risks (CICD-SEC-1); SLSA v1.2 (Source); OpenSSF Scorecard (Code-Review)

#### DSO-005 — Verificações obrigatórias como condição de merge
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo repositório com *branch protection* (DSO-003).
- **Requisito:** Configurar *status checks* obrigatórios no ramo protegido que incluam, no mínimo, testes automatizados, *secret scanning* do *diff*, SAST no *diff* e verificação de dependências alteradas (por M13), exigir que o branch esteja atualizado com o ramo base, impedir que a mudança do pipeline desative ou torne opcional um *check* sem aprovação de CODEOWNERS, e nunca marcar *checks* como "permitidos a falhar" no ramo protegido sem EXC. O resultado de cada *check* DEVE ser identificável pelo nome estável do job (o nome do *check* obrigatório não pode ser renomeado sem revisão).
- **Verificação:** ACT-1: listar os *checks* obrigatórios e compará-los ao pipeline; ACT-1: procurar em workflows por `continue-on-error`, `|| true` e `allow_failure` em jobs de segurança; ACT-3 (com T12, repositório de teste): abrir PR com falha deliberada e inofensiva (ex.: teste vermelho) e confirmar que o merge é bloqueado.
- **Evidência:** Export dos *checks* obrigatórios (E2); saída da busca por contornos (E2); PR de teste bloqueado (E3).
- **PASS:** Todos os *checks* mínimos são obrigatórios, não há contorno sem EXC e o PR de teste foi bloqueado.
- **FAIL:** *Check* mínimo ausente ou opcional, ou job de segurança com falha ignorada. PARTIAL quando os *checks* existem mas não são obrigatórios no ramo.
- **Gates:** G2, G3
- **Referências:** NIST SSDF SP 800-218 (PW.7, PW.8); OWASP Top 10 CI/CD Security Risks (CICD-SEC-1); OWASP SAMM 2.x (Security Testing)

#### DSO-006 — Secret scanning com push protection e varredura de histórico
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo repositório, inclusive privados e arquivados com credenciais potenciais.
- **Requisito:** Habilitar *secret scanning* no VCS com *push protection* (bloqueio no *push*) e um verificador no *diff* do PR (ex.: gitleaks ou trufflehog (com verificação ativa desligada, ex.: `--no-verification`; a validade é confirmada pelo dono do segredo — PRH-10)), executar varredura do histórico completo de cada repositório ao incorporá-lo (`AH`) e a cada trimestre, cobrir também *forks*, *wikis*, *issues* e artefatos de build quando o provedor permitir, e tratar cada achado válido como incidente de credencial: o segredo DEVE ser considerado comprometido, revogado e rotacionado conforme M07, mesmo que o commit seja removido; falsos positivos conhecidos entram em arquivo de *baseline* revisado.
- **Verificação:** ACT-1: confirmar as configurações de *secret scanning* e *push protection* e o *job* no PR; ACT-2: executar varredura de histórico completo com ferramenta local (somente leitura) com a verificação ativa desligada (ex.: `trufflehog --no-verification`) e listar os achados como candidatos; a classificação (válido, revogado, falso positivo) vem do dono do segredo, nunca do agente (PRH-10); ACT-3 (com T12, repositório de teste): tentar enviar uma string sintética no formato de chave de exemplo e confirmar o bloqueio.
- **Evidência:** Configuração do VCS (E2); relatório redigido da varredura com contagens e status dos achados (E2); teste do bloqueio (E3, `P2`/`P3`).
- **PASS:** *Push protection* ativo, *job* de PR obrigatório, varredura de histórico executada no prazo e todo achado válido tem revogação registrada.
- **FAIL:** *Push protection* desativado, achado válido sem rotação, ou segredo ativo identificado no histórico. O critério de varredura de histórico é `NOT_TESTED` até executar; o requisito agregado é `PARTIAL` somente se os demais critérios estiverem em PASS e `NOT_TESTED` se nenhum foi verificado.
- **Gates:** G2, G3, G7
- **Referências:** NIST SSDF SP 800-218 (PS.1); OWASP Top 10 CI/CD Security Risks (CICD-SEC-6); OWASP Non-Human Identities Top 10 (secret leakage); CWE-798

#### DSO-007 — Pipeline como código revisado e controle de fluxo do CI/CD
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com pipeline (CI, CD ou ambos).
- **Requisito:** Definir pipelines como código versionado no repositório, sujeitos a DSO-003 e DSO-004 com CODEOWNERS sobre os arquivos de pipeline; proibir que um job do CI altere o próprio código de pipeline na ramificação protegida e que pipelines de ramos não revisados executem etapas de deploy; manter etapas de produção em pipeline ou repositório separado, com permissões distintas das de CI, e não permitir edição de definições de pipeline na interface do CI quando houver equivalente versionado. O pipeline de implantação DEVE acionar-se somente por commit/tag protegido em ramo protegido.
- **Verificação:** ACT-1: ler a definição dos pipelines e as condições de gatilho de deploy; ACT-1: conferir CODEOWNERS e configurações da interface do CI que permitam editar o fluxo; ACT-3 (com T12, repositório de teste): enviar PR que altera o pipeline de deploy e confirmar que exige CODEOWNERS e não executa o deploy.
- **Evidência:** Definições de pipeline e CODEOWNERS (E2); PR de teste (E3, `P2`/`P3`).
- **PASS:** Pipelines versionados e protegidos, gatilhos de deploy restritos a ramos/tags protegidos e PR de teste não executa deploy.
- **FAIL:** Deploy acionável de ramo não protegido, definição editável fora do versionamento sem revisão, ou etapas de produção no mesmo contexto de permissões do CI de PR. PARTIAL quando faltam CODEOWNERS nos arquivos de pipeline.
- **Gates:** G2, G3, G6
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-1, CICD-SEC-4); NIST SP 800-204D; NIST SSDF SP 800-218 (PS.1)

#### DSO-008 — Defesa contra poisoned pipeline execution: forks e pull_request_target
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Repositórios que aceitam PRs de forks ou de contribuidores externos, ou cujos workflows usam gatilhos privilegiados (`pull_request_target`, `workflow_run`, `issue_comment` e equivalentes de outros CI).
- **Requisito:** Executar código de PRs de forks apenas em contexto sem segredos e com *token* somente leitura; proibir `checkout` do código do PR (cabeça do PR) em workflows que rodem com segredos ou permissões de escrita (padrão `pull_request_target` com `ref` do PR); exigir aprovação manual de um mantenedor para executar workflows de contribuidores novos ou externos; não interpolar conteúdo controlado pelo atacante (título, corpo, branch, mensagem de commit) diretamente em *scripts* de passos `run:` (usar variáveis de ambiente intermediárias); isolar *caches* por nível de confiança (PR não confiável não grava *cache* restaurado por *workflow* privilegiado) e tratar artefatos de execuções não confiáveis (inclusive os baixados por `workflow_run`) como entrada não confiável; varrer workflows com analisador estático (ex.: zizmor ou actionlint) a cada PR que os altere.
- **Verificação:** ACT-1: buscar gatilhos privilegiados e `checkout` com `ref` do PR em todos os workflows; ACT-1: confirmar a configuração de aprovação de execuções de forks; ACT-2: executar o analisador de workflows (somente leitura) e listar achados; ACT-3 (com T12, repositório de teste): abrir PR de fork de teste que tente ler um segredo sintético e confirmar que o valor não é exposto.
- **Evidência:** Resultado das buscas e do analisador (E2); configuração de aprovação de forks (E2); PR de teste (E3, `P2`/`P3`).
- **PASS:** Nenhum workflow privilegiado executa código de PR externo, entradas não confiáveis não são interpoladas em *scripts* e o teste não expõe o segredo sintético.
- **FAIL:** `pull_request_target` (ou equivalente) com checkout do código do PR e segredos/escrita, execução automática de forks com segredos, ou interpolação de entrada não confiável em `run:`. PARTIAL quando há achado de menor gravidade do analisador sem exploração demonstrável (registrar como risco).
- **Gates:** G2, G3
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-4); GitHub Actions security hardening guide; GitLab CI/CD security documentation

#### DSO-009 — Runners efêmeros, isolados e nunca auto-hospedados em repositórios públicos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo pipeline que executa em *runners*/agentes (gerenciados ou auto-hospedados).
- **Requisito:** Usar *runners* efêmeros (um job por instância/contêiner descartável, sem reuso de disco, cache de credenciais ou rede entre jobs de projetos diferentes); proibir *runners* auto-hospedados registrados em repositórios públicos ou que executem código de forks; em *runners* auto-hospedados, isolar em rede segmentada sem acesso à rede interna além do necessário, sem credenciais permanentes na imagem, com imagem do *runner* atualizada e reconstruída periodicamente (no máximo a cada 30 dias) e sem montar o *socket* do runtime de containers nos jobs. Separar *runners* de CI de PR e de CD de produção.
- **Verificação:** ACT-1: analisar *export* de *runners* (escopo, rótulos, modo efêmero, visibilidade dos repositórios) fornecido pelo usuário e inspecionar a imagem/definição e a política de rede do *runner*; ACT-2 (consulta direta com credencial, com autorização escrita `AUT-`): listar os *runners* e confirmar com consulta somente leitura que nenhum *runner* auto-hospedado está atribuído a repositório público.
- **Evidência:** Lista de *runners* e grupos com escopos (E2); definição de imagem e regras de rede (E2).
- **PASS:** Nenhum *runner* auto-hospedado em repositório público, *runners* são efêmeros ou o uso de persistentes tem EXC com controles compensatórios, e CI de PR está separado do CD de produção.
- **FAIL:** *Runner* auto-hospedado acessível por repositório público ou por PRs de forks, *runner* persistente compartilhado entre níveis de confiança, ou *socket* do runtime montado. PARTIAL quando os *runners* são efêmeros mas sem segmentação de rede.
- **Gates:** G3, G6
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-7); NIST SP 800-204D; GitHub self-hosted runner security guidance

#### DSO-010 — Tokens do pipeline com permissões mínimas e OIDC para cloud
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo pipeline que usa token do CI para acessar o VCS, registries ou provedores de nuvem.
- **Requisito:** Definir o padrão de permissões do token do pipeline como somente leitura em nível de organização e elevar permissões por workflow e por job, apenas com o escopo necessário (ex.: `contents: read`, `packages: write` somente no job de publicação); para acesso à nuvem, usar federação OIDC com credenciais de curta duração em vez de chaves estáticas, com a confiança restringida por *subject* (repositório, ramo/tag ou *environment* específicos) e *audience*, sem curingas amplos como `repo:org/*:*`; papéis de nuvem por ambiente com o mínimo de permissões (ver M11 para o lado cloud). Tokens pessoais e *deploy keys* de longa duração são proibidos no CI quando houver alternativa; se inevitáveis, escopo mínimo, expiração ≤ 90 dias e dono nominal.
- **Verificação:** ACT-1: inspecionar o padrão de permissões da organização, o bloco `permissions` de cada workflow e as condições de confiança do papel OIDC; ACT-1: buscar chaves de nuvem estáticas em segredos de CI e workflows; ACT-3 (com T12, ambiente de teste): disparar o fluxo OIDC a partir de ramo não autorizado e confirmar a negação de assunção do papel.
- **Evidência:** Configuração de permissões e política de confiança redigida (E2); lista de segredos de CI por tipo (E2); teste negativo OIDC (E3).
- **PASS:** Permissão padrão é leitura, escopos elevados são por job, OIDC restrito por *subject* e *audience*, sem chave de nuvem estática ativa e teste negativo recusado.
- **FAIL:** Permissão padrão de escrita, confiança OIDC com curinga amplo ou sem *subject*, ou chave estática de nuvem em uso sem EXC. PARTIAL quando OIDC existe mas ainda restam chaves estáticas com plano de migração datado.
- **Gates:** G3, G6
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-2, CICD-SEC-5); NIST SP 800-204D; OWASP Non-Human Identities Top 10; OpenSSF Scorecard (Token-Permissions)

#### DSO-011 — Ações, plugins e imagens de job de terceiros fixados por identificador imutável
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo pipeline que usa ações, *orbs*, *includes*, plugins, templates ou imagens de job de terceiros.
- **Requisito:** Referenciar ações/plugins/templates de terceiros por SHA de commit completo (40 caracteres) ou *digest* imutável, nunca por tag ou ramo mutável (ex.: `@v4`, `@main`, `latest`); imagens de job por *digest* `sha256`; manter lista de permitidos (*allowlist*) de ações/plugins na organização, com revisão do código antes de incluir uma nova origem; atualizar os SHAs apenas por PR revisado (ex.: Dependabot/Renovate para ações, com leitura do *diff*); em Jenkins, instalar apenas plugins mantidos, com versão fixada, e revisar permissões. Ações de organizações verificadas ou da própria organização também seguem a regra em `P2`/`P3`. A fixação por SHA não impede *impostor commits* (SHA de *fork* da mesma rede de repositórios) nem referências mutáveis transitivas em *composite actions*: verificar o SHA no repositório de origem (ex.: zizmor) e revisar as referências transitivas.
- **Verificação:** ACT-1: buscar nos workflows referências sem SHA/digest; ACT-1: conferir a *allowlist* da organização; ACT-2: executar o analisador de workflows (ex.: zizmor, pinact) e listar referências não fixadas.
- **Evidência:** Saída da busca/analisador com contagem de referências não fixadas (E2); configuração da *allowlist* (E2).
- **PASS:** 0 referências de terceiros por tag/ramo mutável e *allowlist* ativa em `P2`/`P3`.
- **FAIL:** Qualquer ação/plugin/imagem de terceiros usada por referência mutável em pipeline que acessa segredos ou publica artefatos. PARTIAL quando apenas jobs sem segredos usam referência mutável, com plano de correção ≤ 30 dias.
- **Gates:** G2, G3
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-8); OpenSSF Scorecard (Pinned-Dependencies); NIST SSDF SP 800-218 (PS.1, PW.4)

#### DSO-012 — Segredos de CI por ambiente, indisponíveis a forks e com higiene de credenciais
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo pipeline que consome segredos (chaves, tokens, certificados, credenciais de banco ou de cloud).
- **Requisito:** Armazenar segredos de CI no cofre ou no armazenamento de segredos do CI com escopo por ambiente (dev, stage, prod) ou por job, nunca em variáveis de repositório em texto claro, em arquivos versionados ou em imagens; tornar os segredos indisponíveis a PRs de forks e a ramos não protegidos; preferir segredos obtidos em tempo de execução de um cofre (ver M07) a segredos copiados no CI; mascarar valores nos logs; atribuir dono e data de expiração a cada segredo e rotacionar após saída de pessoa com acesso e após suspeita de exposição; inventariar os segredos de CI com dono, escopo e última rotação. A política de rotação e o playbook de vazamento ficam em M07.
- **Verificação:** ACT-1: exportar a lista de segredos de CI (nomes, escopos, datas, sem valores) e comparar com o inventário; ACT-1: conferir regras de disponibilidade por ramo/ambiente e para forks; ACT-3 (com T12, repositório de teste): executar PR de fork de teste que imprime a presença (não o valor) de um segredo sintético e confirmar a ausência.
- **Evidência:** Inventário redigido de segredos de CI com escopo, dono e rotação (E2); teste negativo (E3, `P2`/`P3`).
- **PASS:** Todo segredo tem dono, escopo por ambiente/job e data de rotação dentro da política; fork não recebe segredos.
- **FAIL:** Segredo de produção disponível em ramo/fork não protegido, segredo sem dono ou sem rotação após evento de saída, ou valor em arquivo versionado. PARTIAL quando o escopo é correto mas falta inventário completo.
- **Gates:** G3, G6, G7
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-6); OWASP Non-Human Identities Top 10; NIST SSDF SP 800-218 (PS.1); NIST SP 800-204D

#### DSO-013 — Ambientes protegidos com aprovadores e segregação de funções para produção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo deploy automatizado para homologação ou produção.
- **Requisito:** Configurar *environments* protegidos (`staging`, `production`) com restrição de ramos/tags permitidos, segredos específicos por ambiente e, para produção, aprovação obrigatória por revisor designado diferente de quem enviou a mudança (em `P1` com uma só pessoa, registrar a limitação e usar aprovação explícita com janela e registro em `T07`); impedir autoaprovação; em `P3`, separar formalmente os papéis de autor, aprovador e operador de deploy, conforme M04. Deploy em produção exige `T07` e `T08` aprovados (ACT-6) e o gate G6 `APROVADO` em `P2`/`P3`.
- **Verificação:** ACT-1: inspecionar as regras do *environment* de produção (revisores obrigatórios, ramos permitidos, autoaprovação); ACT-1: amostrar 5 deploys de produção e conferir aprovador distinto do autor e `T07` vinculado; ACT-3 (com T12, ambiente de teste equivalente): tentar acionar o deploy a partir de ramo não permitido e confirmar a recusa.
- **Evidência:** Configuração do *environment* (E2); amostra de deploys com aprovador e T07 (E2); teste negativo (E3).
- **PASS:** Produção exige aprovador distinto do autor, ramos restritos, e 100% da amostra tem aprovação e T07; teste negativo recusado.
- **FAIL:** Deploy de produção sem aprovação, autoaprovação possível, ou ramo qualquer pode acionar produção. PARTIAL quando há aprovação mas sem restrição de ramo.
- **Gates:** G3, G6
- **Referências:** NIST SSDF SP 800-218 (PO.5, PS.1); OWASP Top 10 CI/CD Security Risks (CICD-SEC-1, CICD-SEC-2); NIST SP 800-204D

#### DSO-014 — Registries de artefatos e imagens: acesso mínimo, imutabilidade e retenção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo registry (container, pacotes, binários) em que o sistema publica ou do qual implanta.
- **Requisito:** Restringir escrita no registry à identidade do pipeline de release (nenhuma escrita humana direta em repositórios de produção), conceder leitura por identidade com menor privilégio, proibir acesso anônimo de escrita e acesso anônimo de leitura a artefatos não públicos, habilitar imutabilidade de tags de versão (não sobrescrever `1.4.2`) e implantar sempre por *digest*, definir retenção e limpeza (versões de produção retidas pelo período de *rollback* e de auditoria, e artefatos de PR descartados em ≤ 30 dias) e habilitar varredura contínua e log de acesso. Separar registries (ou repositórios) por ambiente de confiança: artefatos de PR/dev não são promovidos por cópia manual a produção.
- **Verificação:** ACT-1: inspecionar permissões, regras de imutabilidade e retenção do registry; ACT-2 (com autorização, credencial read-only): listar tags mutáveis em repositórios de produção; ACT-3 (com T12, registry de teste): tentar sobrescrever uma tag de versão e publicar com identidade humana comum e confirmar a recusa.
- **Evidência:** Export de permissões e regras do registry (E2); lista de tags mutáveis (E2); teste negativo (E3, `P2`/`P3`).
- **PASS:** Escrita só pela identidade de release, tags de versão imutáveis, retenção definida e implantação por digest.
- **FAIL:** Escrita humana direta em produção, tag de versão sobrescrevível ou acesso anônimo indevido. PARTIAL quando a imutabilidade existe mas a retenção não está definida.
- **Gates:** G3, G6, G7
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-9, CICD-SEC-2); NIST SP 800-204D; NIST SSDF SP 800-218 (PS.2, PS.3)

#### DSO-015 — Separação de credenciais e de identidades entre dev, stage e prod
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com mais de um ambiente.
- **Requisito:** Usar credenciais, identidades de pipeline (papéis OIDC/contas de serviço), segredos e chaves distintos por ambiente, sem reuso entre dev, stage e prod; impedir que jobs de dev/PR assumam identidades de stage/prod; não copiar dados reais de produção para ambientes inferiores sem controle (dados de teste em M20 e M16); registrar o mapa ambiente-identidade-escopo e revisá-lo a cada mudança de pipeline.
- **Verificação:** ACT-1: comparar identificadores de credenciais e papéis usados em cada ambiente e o mapa; ACT-1: verificar as condições de confiança OIDC por ambiente; ACT-3 (com T12, ambiente de teste): tentar usar a credencial de dev contra um recurso de stage/prod de teste e confirmar a recusa.
- **Evidência:** Mapa ambiente-identidade-escopo (E1); export de políticas de confiança/segredos por ambiente (E2); teste negativo (E3, `P2`/`P3`).
- **PASS:** Nenhuma credencial é compartilhada entre ambientes e a credencial de dev é recusada nos ambientes superiores.
- **FAIL:** Mesma credencial ou identidade em dois ambientes, ou job de PR capaz de assumir identidade de produção. PARTIAL quando há separação para produção mas stage e dev compartilham credenciais com acesso a dados reais.
- **Gates:** G3, G6
- **Referências:** NIST CSF 2.0 (PR.AA, PR.PS); OWASP Top 10 CI/CD Security Risks (CICD-SEC-5); NIST SP 800-204D

#### DSO-016 — Testes de segurança no pipeline com limiares de bloqueio
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo pipeline que gera artefato promovível.
- **Requisito:** Integrar ao pipeline, com resultado visível no PR, SAST, *secret scanning*, SCA (por M13) e, quando houver container ou IaC, varredura de imagem e de IaC (por M11); definir limiares de bloqueio versionados no repositório: nenhum achado novo Crítico/Alto de SAST, nenhum segredo válido, nenhuma vulnerabilidade acima do limiar de SCM-003 (M13, dono do limiar e da cadência) e de G3-3 de `core/gates.md` sem exceção nos prazos de `risco-excecoes.md`, e falha da ferramenta tratada como falha do *check* (nunca como sucesso silencioso); em `P2`/`P3`, incluir DAST autenticado em homologação antes de G5 (ACT-3 com T12; estratégia em M20). Registrar versão da ferramenta e do conjunto de regras em cada execução.
- **Verificação:** ACT-1: ler a configuração dos *checks* e dos limiares; ACT-2: reexecutar as ferramentas localmente (somente leitura) sobre o último commit e comparar com o resultado do CI; ACT-3 (com T12, repositório de teste): introduzir achado sintético conhecido (ex.: segredo de exemplo) e confirmar o bloqueio do PR.
- **Evidência:** Configuração e limiares versionados (E2); relatórios de execução com versão de ferramenta e regras (E2); PR de teste bloqueado (E3).
- **PASS:** Ferramentas obrigatórias executam, limiares bloqueiam e falha de ferramenta bloqueia; reexecução local coincide com o resultado do CI.
- **FAIL:** Ferramenta ausente ou não obrigatória, limiar não aplicado, ou falha de ferramenta tratada como sucesso. PARTIAL quando só parte das ferramentas bloqueia (ex.: SAST informativo).
- **Gates:** G2, G3, G5
- **Referências:** NIST SSDF SP 800-218 (PW.7, PW.8); OWASP SAMM 2.x (Security Testing); OWASP Top 10 CI/CD Security Risks (CICD-SEC-1)

#### DSO-017 — Higiene de logs de build e de artefatos de CI
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo pipeline que produz logs, caches ou artefatos de CI.
- **Requisito:** Impedir segredos em logs de build: proibir `set -x`/`env`/`printenv`/depuração de variáveis em jobs com segredos, mascarar valores secretos, executar varredura de segredos nos logs e artefatos publicados (relatórios, `*.zip`, `.env` incluído por engano), restringir o acesso aos logs conforme a sensibilidade do repositório (logs de repositórios privados não públicos), definir retenção de logs e artefatos de CI (≤ 90 dias salvo exigência de auditoria) e não incluir segredos em caches compartilhados entre ramos de confiança diferentes. Modo de depuração do CI não pode ser habilitado em jobs de produção sem aprovação registrada.
- **Verificação:** ACT-1: buscar nos workflows por impressão de variáveis, depuração e upload de artefatos amplos; ACT-2: executar o verificador de segredos sobre uma amostra de 10 logs e artefatos recentes; ACT-1: conferir permissões de leitura de logs e retenção.
- **Evidência:** Resultado da busca e da varredura de logs (E2); configuração de retenção e acesso (E2).
- **PASS:** Nenhum segredo nos logs/artefatos amostrados, sem depuração em jobs com segredos, retenção definida.
- **FAIL:** Segredo em log ou artefato (aciona rotação conforme M07), depuração ativa em job com segredo. PARTIAL quando os logs estão limpos mas a retenção não está definida.
- **Gates:** G3, G7
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-6, CICD-SEC-10); NIST SP 800-92 (guia de gestão de logs); NIST SSDF SP 800-218 (PS.1)

#### DSO-018 — Trilha de auditoria de VCS, CI/CD e registry
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo VCS, sistema de CI/CD e registry usados pelo sistema.
- **Requisito:** Habilitar os logs de auditoria da plataforma de VCS, do CI/CD e do registry e registrar no mínimo: alterações de permissões e papéis, mudanças de regras de proteção, criação/alteração/exclusão de segredos e *environments*, execução de deploys de produção, criação de tokens/*deploy keys*, instalação de integrações/aplicativos e *bypass* de proteção; em `P2`/`P3`, exportar continuamente para o sistema de logs central com retenção e proteção contra alteração definidas em M14, e criar alertas para: desativação de *branch protection*, nova *deploy key* ou segredo de produção, e *bypass* de regras.
- **Verificação:** ACT-1: confirmar a habilitação dos logs e a exportação; ACT-3 (com T12, repositório de teste): alterar uma regra de proteção de teste e confirmar o evento no log central e o alerta correspondente (em `P2`/`P3`).
- **Evidência:** Configuração de auditoria e de exportação (E2); evento de teste no destino (E3).
- **PASS:** Eventos mínimos registrados e exportados, e evento de teste observado no destino.
- **FAIL:** Log de auditoria desabilitado ou eventos mínimos ausentes. PARTIAL quando há log na plataforma mas sem exportação ou retenção definida (`P2`/`P3`).
- **Gates:** G6, G7
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-10); NIST CSF 2.0 (DE.CM, PR.PS); NIST SP 800-204D

#### DSO-019 — Integridade do artefato promovido: construir uma vez, promover o mesmo digest
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistemas com mais de um ambiente e artefatos construídos pelo pipeline (imagens, pacotes, binários, pacotes de função).
- **Requisito:** Construir o artefato uma única vez em pipeline controlado a partir de commit revisado e promovê-lo entre ambientes pelo mesmo *digest*/hash, sem reconstrução por ambiente; registrar a ligação commit-pipeline-digest em metadado do build; impedir que desenvolvedores publiquem artefatos de produção a partir de estações locais; assinatura, proveniência e verificação na implantação são tratadas em M13 e a aplicação em admission control em M11.
- **Verificação:** ACT-1: comparar *digests* implantados em stage e prod com o do build aprovado; ACT-1: procurar etapas que reconstroem o artefato no pipeline de produção; ACT-1: conferir o registro commit-pipeline-digest.
- **Evidência:** Tabela de *digests* por ambiente com ID do pipeline e commit (E2).
- **PASS:** O digest em produção é idêntico ao testado em stage e rastreável a um commit revisado.
- **FAIL:** Artefato de produção reconstruído, de origem desconhecida ou publicado de estação local. PARTIAL quando a promoção usa o mesmo digest mas o metadado de rastreio é incompleto.
- **Gates:** G3, G6
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-9); SLSA v1.2 (Build); NIST SP 800-204D

#### DSO-020 — Resposta a segredo vazado em repositório e revogação de tokens de CI com autorização
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer segredo, token ou chave encontrada em repositório, histórico, log ou artefato de CI.
- **Requisito:** Ao confirmar segredo exposto, executar a sequência: (1) classificar e abrir `INC-NNN` quando houver indício de uso indevido (M14); (2) revogar e rotacionar o segredo conforme M07, que é a ação principal e obrigatória; (3) apenas depois, avaliar a remoção do histórico. Reescrever histórico (`git filter-repo`, BFG, *force-push* de limpeza) é irreversível, invalida clones e *forks* e NÃO substitui a rotação; exige autorização explícita (⛔ PARE). Revogar tokens de CI que estejam em uso exige confirmação humana do impacto (⛔ PARE), plano de substituição (novo token em cofre antes da revogação, quando possível) e janela, com `T07`/`T08` quando afetar produção (ACT-6); em incidente ativo confirmado, seguir o caminho emergencial de `core/autorizacao-mudancas.md` §8 (ordem do comandante, T07 retroativo em 1 dia útil) e DET-021 (M14), e fora de incidente, o caminho normal T07/T08. Registrar linha do tempo, escopo de exposição e verificação de uso indevido nos logs do provedor.
- **Verificação:** ACT-1: ler o procedimento e os registros dos últimos incidentes de segredo; ACT-1: amostrar um caso e conferir ordem das ações (rotação antes ou junto da limpeza) e autorização registrada para reescrita de histórico ou revogação.
- **Evidência:** Procedimento documentado (E1); registro do caso amostrado com datas e aprovação (E2).
- **PASS:** Procedimento documentado com os pontos de parada e caso amostrado mostra rotação registrada e autorização para ações irreversíveis.
- **FAIL:** Segredo removido do histórico sem rotação, reescrita de histórico sem autorização, ou token em uso revogado sem plano de substituição em produção. PARTIAL quando o procedimento existe mas não foi exercitado.
- **Gates:** G2, G6, G7
- **Referências:** NIST SSDF SP 800-218 (RV.1, RV.2); OWASP Top 10 CI/CD Security Risks (CICD-SEC-6); NIST SP 800-61 Rev. 3

## 5. Recomendações condicionais

#### DSO-C01 — Commits e tags assinados
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** `P3`, ou repositórios cujo código é distribuído a terceiros ou cuja autoria precisa ser comprovada (distribuição de software a clientes ou exigência técnica de proveniência).
- **Requisito:** Exigir commits assinados (chave GPG, SSH ou assinatura sem chaves por Sigstore/gitsign) no ramo protegido e tags de release assinadas, com chaves ligadas à identidade verificada no VCS e revogação no desligamento; commits assinados comprovam a origem da chave, não a correção do código, e não substituem a revisão (DSO-004).
- **Verificação:** ACT-1: conferir a regra de assinatura obrigatória; ACT-1: amostrar 10 commits do ramo padrão e confirmar assinatura verificada.
- **Evidência:** Configuração da regra (E2); amostra de commits verificados (E2).
- **PASS:** Regra ativa e 100% da amostra verificada.
- **FAIL:** Commit não assinado no ramo protegido quando a regra é exigida. PARTIAL quando a regra existe mas não se aplica a tags.
- **Gates:** G2, G3
- **Referências:** OpenSSF Scorecard (Signed-Releases); SLSA v1.2 (Source); NIST SSDF SP 800-218 (PS.1, PS.2)

#### DSO-C02 — Assistentes de código por IA no IDE e no CI
- **Nível:** CONDICIONAL
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Uso de assistentes de código, agentes ou revisores automáticos de IA no IDE, em PRs ou no pipeline.
- **Requisito:** Registrar quais assistentes e agentes têm acesso ao repositório e ao CI, com permissões mínimas (sem acesso a segredos de produção, ao *environment* de produção ou ao merge sem revisão humana em `P2`/`P3`), identificar PRs com código gerado por IA para G2 e aplicar a eles os mesmos *checks* de DSO-005 e DSO-016; agentes de CI que executem comandos sobre entradas não confiáveis (issues, PRs externos) rodam em contexto sem segredos (DSO-008). Controles de IA/agentes ficam em M18, e as regras para agentes de codificação em `modo-secure-build.md`, seção 10.
- **Verificação:** ACT-1: listar integrações e aplicativos de IA instalados no VCS com seus escopos; ACT-1: amostrar 5 PRs com marcação de IA e conferir revisão humana e *checks* concluídos.
- **Evidência:** Lista de integrações e escopos (E2); amostra de PRs (E2).
- **PASS:** Integrações inventariadas com escopo mínimo e PRs amostrados revisados e verificados.
- **FAIL:** Agente com permissão de merge/deploy sem revisão humana em `P2`/`P3`, ou com acesso a segredos de produção.
- **Gates:** G2, G3
- **Referências:** NIST SSDF SP 800-218A (práticas para IA generativa); OWASP Top 10 for LLM Applications 2026 (excesso de agência); NIST SSDF SP 800-218 (PW.7)

#### DSO-C03 — Verificação contínua da postura de repositórios (Scorecard e policy as code)
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações com 10 ou mais repositórios ou `P3`.
- **Requisito:** Executar periodicamente (no mínimo semanal) verificação automatizada da postura de repositórios e pipelines (ex.: OpenSSF Scorecard, Allstar ou regras de organização como código) com política versionada, alertar desvios (proteção de branch desligada, permissões amplas, ações não fixadas) e abrir tarefa com dono e prazo conforme `risco-excecoes.md`.
- **Verificação:** ACT-2: executar a ferramenta sobre uma amostra de repositórios e comparar com o relatório do programa; ACT-1: conferir a política versionada e os tickets abertos.
- **Evidência:** Relatório da execução e política versionada (E2).
- **PASS:** Execução regular com desvios tratados nos prazos.
- **FAIL:** Desvio crítico aberto fora do prazo sem EXC.
- **Gates:** G7
- **Referências:** OpenSSF Scorecard; OWASP SAMM 2.x (Governance); NIST CSF 2.0 (ID.IM)

#### DSO-C04 — Runners auto-hospedados: hardening adicional
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Uso de *runners* auto-hospedados (para rede privada, GPU, isolamento ou custo).
- **Requisito:** Provisionar cada *runner* como VM/contêiner efêmero a partir de imagem imutável e assinada, sem identidade de cloud persistente com privilégios, com *egress* restrito a destinos aprovados (registries, VCS, proxy de dependências), monitoramento de processos e rede, grupos de *runners* por nível de confiança e sem execução de PRs de forks; definir prazo máximo de vida do *runner* (≤ 24 h em `P3`).
- **Verificação:** ACT-1: inspecionar imagem, política de rede, identidade anexada e grupos de runners; ACT-2: listar a idade dos *runners* ativos.
- **Evidência:** Definição de imagem, regras de rede e lista de runners (E2).
- **PASS:** Runners efêmeros, com egress restrito e sem identidade persistente ampla.
- **FAIL:** Runner persistente com identidade ampla ou egress irrestrito para a rede interna. PARTIAL quando efêmeros mas com egress irrestrito.
- **Gates:** G3, G7
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-7); NIST SP 800-204D; CIS Controls v8.1 (12, 13)

#### DSO-C05 — Segurança de plataformas de CI/CD autogeridas
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Instâncias autogeridas de Jenkins, GitLab, Gitea, TeamCity ou equivalentes.
- **Requisito:** Manter a plataforma e os plugins em versões suportadas com correções de segurança aplicadas nos prazos de `risco-excecoes.md`, sem exposição administrativa à internet (acesso por VPN/ZTNA, ver M10), com SSO+MFA, console de script desativado ou restrito, segredos em cofre, *backup* da configuração testado (M15) e inventário de plugins com mantenedor ativo.
- **Verificação:** ACT-1: conferir versão, plugins e exposição de rede; ACT-2 (com autorização): verificar, apenas por consulta de configuração, se a interface administrativa responde de rede externa.
- **Evidência:** Inventário de versão e plugins (E2); resultado da checagem de exposição (E2).
- **PASS:** Versões suportadas, sem exposição administrativa pública e MFA ativo.
- **FAIL:** Versão fora de suporte com vulnerabilidade Crítica/Alta conhecida ou console administrativo público.
- **Gates:** G3, G7
- **Referências:** OWASP Top 10 CI/CD Security Risks (CICD-SEC-3, CICD-SEC-7); CIS Controls v8.1 (7); NIST SP 800-204D

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Triagem** (ACT-0): registrar perfil, plataforma de VCS/CI, ambientes, dados tratados e registries no `T01`/`T02`; assumir `P2` sem informação. Artefato: `T01`, `T02`.
2. **Registro SDLC/SSDF** (ACT-0): criar o mapeamento de DSO-001 com responsáveis. Artefato: registro de SDLC (anexo ao `T01`).
3. **Criar o repositório já protegido** (ACT-4): habilitar MFA/SSO (DSO-002), regras de ramo e tag (DSO-003), revisão e CODEOWNERS (DSO-004), *secret scanning* com *push protection* (DSO-006) antes do primeiro commit com código. Em repositório novo e vazio não há entrega a bloquear. Artefato: export de configuração (`T11`).
4. **Escrever o pipeline seguro** (ACT-4): permissões mínimas por padrão (DSO-010), ações fixadas por SHA (DSO-011), sem gatilhos privilegiados com código de PR (DSO-008), *checks* e limiares (DSO-005, DSO-016), logs sem segredos (DSO-017). Rodar analisador de workflows e verificador de segredos localmente (ACT-2). Artefato: pipeline versionado; evidência `EV-NNN`.
5. **Segredos e ambientes** (ACT-4): criar *environments* com aprovadores e segredos por ambiente (DSO-012, DSO-013, DSO-015); configurar OIDC com *subject* restrito (DSO-010) em conjunto com o responsável pela nuvem (M11). ⛔ PARE antes de criar papéis ou permissões em nuvem de produção (ACT-6, `T07`).
6. **Registry** (ACT-4/ACT-5): configurar permissões, imutabilidade e retenção (DSO-014); promover por digest (DSO-019). Artefato: configuração exportada.
7. **Auditoria** (ACT-4): habilitar e exportar logs de auditoria e alertas (DSO-018). Artefato: `T11`.
8. **Verificação com testes negativos** (ACT-3, repositório de teste, com `T12`): force-push, autoaprovação, PR de fork lendo segredo sintético, assunção OIDC por ramo não autorizado, sobrescrita de tag. Registrar estados honestos; o que não foi testado fica `NOT_TESTED`. Artefato: `T09`, `T11`.
9. **Gate** (G2/G3): preparar o pacote para a decisão e, antes de G6, solicitar `T07`/`T08` para qualquer mudança em produção. ⛔ PARE: a decisão de G6 em `P2`/`P3` é humana.

### 6.2 Assess & Harden

1. **Escopo e autorização** (ACT-1): confirmar escopo, direito de uso e a autorização escrita do responsável (`AUT-`, T12 formal em `P3`) para qualquer consulta direta com credencial (ACT-2); sem ela, trabalhar só com *exports* fornecidos (ACT-1). Artefato: escopo no `T01` (G0). Não solicitar credenciais de escrita nesta fase.
2. **Descobrir** (ACT-1): inventariar repositórios, equipes, *runners*, workflows, segredos de CI (nomes e escopos), *environments*, integrações instaladas e registries. Artefato: `T02`.
3. **Avaliar** (ACT-1; ACT-2 somente com a autorização acima): comparar a configuração com DSO-001 a DSO-020 usando exports e ferramentas somente leitura (Scorecard, analisador de workflows, varredura de histórico). Marcar `NOT_TESTED` o que não foi possível inspecionar.
4. **Achados** (ACT-0): registrar `F-NNN` com severidade e confiança; priorizar: segredo válido exposto, `pull_request_target` explorável, *runner* auto-hospedado em repositório público, produção sem aprovação. Segredo exposto válido gera tratamento imediato (DSO-020). Artefato: `T05`, `T04`.
5. **Plano** (ACT-0): montar `T06` com dono e prazo conforme `risco-excecoes.md`; para cada mudança, indicar impacto nas entregas e `rollback`.
6. **⛔ PARE — aprovação**: apresentar o plano e obter aprovação explícita antes de: ativar proteção de branch que bloqueie entregas em andamento; revogar tokens de CI em uso; reescrever histórico git; alterar regras de organização. Mudanças em produção exigem `T07` e `T08`.
7. **Corrigir em etapas** (ACT-4 em dev/ACT-5 em homologação): primeiro modo de auditoria/aviso, depois bloqueio; começar por repositórios de menor criticidade; manter canal de *rollback*.
8. **Revalidar** (ACT-2/ACT-3 com `T12` em repositório de teste): refazer as verificações e fechar achados com E2/E3. Artefato: `T11`; reabrir achado se o controle regredir.
9. **Operação contínua** (G7): ativar DSO-C03 e revisão trimestral de acessos, segredos de CI e *runners*.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| Configuração de VCS | API/CLI do GitHub (`gh`), GitLab, Bitbucket; exports de regras e auditoria | ACT-1 (exports fornecidos pelo usuário); ACT-2 (consulta direta com credencial, com `AUT-`) | Exige token somente leitura; mascarar nomes de pessoas quando não necessário. Algumas configurações exigem plano pago. |
| Postura de repositórios | OpenSSF Scorecard, Allstar | ACT-1/ACT-2 | Pontuação é indicativa; não substitui requisitos nem E3. |
| Análise de workflows | zizmor, actionlint, pinact, regras Semgrep para CI | ACT-2 | Estática, não prova exploração; falsos positivos possíveis. |
| Secret scanning | gitleaks, trufflehog, GitHub/GitLab secret scanning | ACT-2 | Varredura de histórico pode ser demorada; resultado contém segredos: tratar como confidencial e redigir. Rodar com verificação ativa desligada (ex.: `--no-verification`): quem confirma a validade do segredo é o dono dele (PRH-10). |
| SAST | Semgrep, CodeQL, SonarQube | ACT-2 | Cobertura depende da linguagem e das regras; registrar versão. |
| SCA/SBOM no pipeline | OSV-Scanner, Trivy, Grype, Syft (ver M13) | ACT-2 | Escopo detalhado em M13. |
| Linters de IaC/containers | Checkov, KICS, Trivy config, Hadolint (ver M11) | ACT-2 | Escopo detalhado em M11. |
| Testes negativos | Repositório de teste, ramo descartável, conta de teste | ACT-3 (T12) | Não executar em repositório de produção; sem dados reais. |
| Auditoria e logs | Logs de auditoria do VCS/CI, SIEM (M14) | ACT-1 | Retenção e disponibilidade variam por plano do provedor. |
| Registries | CLI do registry, consultas a tags e digests | ACT-1 (exports)/ACT-2 (com credencial e `AUT-`) | Credencial somente leitura. |

Verificar a disponibilidade e a autorização antes de usar qualquer ferramenta; não instalar nem executar nada fora do escopo.

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Registro SDLC/SSDF com responsáveis | E1 | Documento versionado | Remover dados pessoais desnecessários. |
| Export de configuração de organização, ramos, tags e revisão | E2 | API/CLI read-only ou captura da interface com data | Remover tokens, e-mails pessoais e nomes de usuários quando não relevantes. |
| Resultado de testes negativos (force-push, autoaprovação, fork, OIDC, tag) | E3 | Execução em repositório de teste com `T12`, com data, ambiente e resultado | Usar segredos sintéticos; não registrar valores reais. |
| Saída de secret scanning, analisador de workflows, SAST | E2 | Execução da ferramenta com versão e regras | Redigir valores de segredos (manter tipo, localização e hash parcial). |
| Inventário de segredos de CI (nomes, escopos, datas) | E2 | Listagem sem valores | Nunca incluir valores. |
| Lista de runners e escopos | E2 | API/CLI read-only | Remover IPs internos quando enviados a terceiros. |
| Amostra de PRs e deploys com revisor/aprovador | E2 | Consulta ao VCS/CI | Pseudonimizar quando o relatório for distribuído. |
| Digests por ambiente e metadados de build | E2 | Consulta ao registry e ao CI | Sem credenciais de registry. |
| Eventos de auditoria de teste | E3 | Evento gerado em ambiente de teste e localizado no destino | Sem dados pessoais. |
| Procedimento de resposta a segredo vazado e caso amostrado | E1/E2 | Documento e registro do incidente | Remover o segredo, manter datas e ações. |

## 9. Critérios PASS/FAIL

**Agregação.** O domínio DSO é `PASS` quando todos os requisitos obrigatórios aplicáveis ao perfil estão `PASS` ou `NOT_APPLICABLE` justificado. O gate segue a regra 3 de `core/gates.md` §2: qualquer requisito OBRIGATÓRIO em `FAIL`/`PARTIAL` reprova o gate, em qualquer perfil e severidade, salvo exceção vigente (`EXC-NNN`); a severidade só entra na regra adicional de Alto em G5/G6. Requisitos `NOT_TESTED` bloqueiam `PASS` do domínio (gate `BLOQUEADO`, não `REPROVADO`). Um `FAIL` de DSO-006, DSO-008, DSO-009 ou DSO-010 que exponha segredo ou permita execução de código externo com segredos é tratado como tendo severidade mínima Alto.

**Falhas que tipicamente são Crítico/Alto** (orientação; a severidade final segue `risco-excecoes.md`):
- Segredo válido de produção encontrado em repositório, histórico, log ou artefato (Crítico quando ativo; Alto quando já revogado mas sem verificação de uso indevido).
- Workflow com `pull_request_target` (ou equivalente) executando código de PR externo com segredos ou escrita (Crítico em repositório público).
- *Runner* auto-hospedado registrado em repositório público (Crítico/Alto).
- Chave de nuvem estática com privilégios de produção em CI sem rotação (Alto).
- Confiança OIDC sem restrição de *subject* (Alto).
- Ramo implantável aceita force-push ou push direto; produção implantável sem aprovação distinta (Alto).
- Ação de terceiros por tag mutável em job com segredos (Alto em `P2`/`P3`; Médio em `P1`).
- Registry de produção com escrita humana direta ou tag de versão sobrescrevível (Alto).
- Ausência de MFA para membros com escrita em repositório de produção (Alto).

## 10. Exceções e escalonamento

- **Podem ser excepcionados** (com `EXC-NNN`, prazo máximo conforme `risco-excecoes.md` e controles compensatórios): ≥ 2 revisores em `P3` quando a equipe tem menos de 3 pessoas (controle compensatório: revisão por CODEOWNERS externo ou por agente revisor distinto com aprovação humana adicional em caminhos sensíveis); *runner* persistente por necessidade de rede (isolamento de rede, imagem recriada, grupo dedicado, sem fork); commits assinados em repositórios legados; chave estática onde o provedor não suporta OIDC (escopo mínimo, expiração, rotação ≤ 90 dias, alerta de uso); referência mutável em job sem segredos e sem publicação.
- **Não podem ser excepcionados:** *runner* auto-hospedado em repositório público com acesso a rede interna ou segredos; segredos disponíveis a forks; autoaprovação de produção em `P2`/`P3` sem segunda pessoa; desativar *push protection* ou *branch protection* "para fazer passar" o pipeline; manter segredo vazado sem rotação.
- **Quem aprova:** conforme a tabela da seção 8 de `core/risco-excecoes.md` (severidade residual × perfil), sem redefinição local; prazos e duração conforme as seções 4 a 9 do mesmo arquivo.
- **Escalonar imediatamente** ao responsável de segurança e abrir fluxo de incidente (M14): suspeita de uso indevido de token de CI ou segredo vazado, commit malicioso em ramo protegido, alteração não autorizada de pipeline de produção ou de regras de proteção.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Ativar *branch protection* com PR e *checks* obrigatórios | Bloqueio de entregas e hotfixes em andamento | ⛔ PARE e aviso às equipes; começar em modo de avaliação/aviso; definir procedimento de emergência com *bypass* nominal e auditado | Reverter a regra do ramo (export prévio guardado), registrando a razão |
| Tornar permissões do token padrão somente leitura | Workflows que escrevem (releases, comentários) falham | Inventariar escritas e declarar `permissions` por job antes de mudar o padrão | Restaurar o padrão anterior por repositório enquanto corrige |
| Fixar ações por SHA | Atualizações deixam de chegar automaticamente | Habilitar Dependabot/Renovate para ações com revisão | Reverter para a versão anterior fixada |
| Migrar de chaves estáticas para OIDC | Falha de deploy por política de confiança incorreta | Criar o papel OIDC em paralelo, testar em ambiente inferior e só então remover a chave | Manter a chave antiga até o sucesso em produção, depois revogar (⛔ PARE) |
| Revogar token de CI em uso | Pipelines e integrações param | Mapear consumidores; emitir novo token e atualizar antes da revogação | Reemitir token com escopo mínimo |
| Reescrever histórico para remover segredo | Irreversível; invalida clones, forks, PRs e referências; pode quebrar tags | ⛔ PARE; rotacionar primeiro; backup do repositório em espelho; coordenar equipes | Restaurar do espelho; o segredo continua considerado comprometido |
| Runners efêmeros | Cold start, perda de cache, custo | Cache sem segredos e imagem pré-aquecida | Voltar ao grupo anterior de runners apenas com EXC |
| Tornar tags de registry imutáveis | Falha em publicação que reutiliza tags | Usar tags de versão únicas e `latest` apenas fora de produção | Desativar a imutabilidade no repositório não produtivo |
| Exigir aprovação para ambiente de produção | Atraso de deploy | Definir revisores e substitutos e SLA de aprovação | Ajustar lista de revisores, nunca remover a exigência |

## 12. Exemplos seguros e anti-padrões

**Faça (exemplo, GitHub Actions; valores fictícios):**

```yaml
# ci.yml — CI de PR; exemplo seguro e mínimo
name: ci
on:
  pull_request:            # fork roda sem segredos e com token somente leitura
permissions:
  contents: read           # padrão mínimo; elevar por job
jobs:
  test:
    runs-on: ubuntu-24.04  # runner gerenciado e efêmero
    steps:
      - uses: actions/checkout@<SHA_COMPLETO_DE_40_CARACTERES>  # fixado; atualização por PR
        with:
          persist-credentials: false
      - name: Testes
        run: make test
```

```yaml
# deploy.yml — pipeline separado de produção (DSO-007)
name: deploy
on:
  push:
    branches: [main]       # ramo protegido; ou tags protegidas de release
permissions:
  contents: read
jobs:
  deploy:
    environment: production        # aprovador obrigatório e segredos do ambiente
    permissions:
      id-token: write              # OIDC; confiança restrita ao repo/ambiente na nuvem
      contents: read
    runs-on: ubuntu-24.04
    steps:
      - run: echo "assumir papel por OIDC e implantar o digest aprovado"
```

**Faça (política OIDC de nuvem, conceitual):** `subject` igual a `repo:ORG/REPO:environment:production` e `audience` esperada; nunca `repo:ORG/*`.

**Não faça (anti-padrões):**
- `on: pull_request_target` com `actions/checkout` de `github.event.pull_request.head.sha` e acesso a segredos.
- `run: echo "${{ github.event.pull_request.title }}"` com entrada não confiável interpolada no *script*.
- `uses: terceiro/acao@main` ou `@v1` em job que usa segredos ou publica.
- `permissions: write-all` ou omitir `permissions` com o padrão da organização em escrita.
- Chave de nuvem estática em segredo de repositório usada por todos os ambientes.
- `runs-on: self-hosted` em repositório público.
- `git push --force` para "remover" segredo e considerar o assunto encerrado sem rotacionar.
- `continue-on-error: true` no job de SAST ou de segredos no ramo protegido.
- Reconstruir a imagem de produção no deploy em vez de promover o digest testado.

## 13. Exemplo de atuação do agente

**Usuário:** "Pode revisar a segurança do nosso repositório e do pipeline? Usamos GitHub, é um SaaS com clientes."

**Agente (modo `AH`, perfil assumido `P2` por falta de dados; premissa registrada):**
> Triagem: SaaS com clientes, assumo `P2`; confirme se há dados regulados (elevaria a `P3`). Para avaliar, trabalho primeiro com *exports* e workflows que você me enviar (`ACT-1`). Consulta direta à organização com credencial é `ACT-2` e exige autorização escrita do responsável (`AUT-`, T12 formal em `P3`), com token somente leitura, janela e contatos; uma frase no chat de quem pede a revisão não substitui a conferência de que o autorizante é o responsável pela organização. Não altero nada nem executo testes ativos sem autorização.
>
> Resultado parcial (inspeção de exports e workflows, `E2`):
> - DSO-002 `PARTIAL` — MFA obrigatório verificado (E2); 3 contas órfãs ativas (F-001). Teste negativo (E3) ainda não feito.
> - DSO-003 proteção de ramo: `FAIL` (ramo `main` aceita push direto por administradores; F-002, Alto).
> - DSO-008 PPE: `FAIL` (workflow `docs.yml` usa `pull_request_target` com checkout da cabeça do PR e acesso a segredo; F-003, Alto, confiança Média (configuração lida sem reprodução); repositório privado, mas aceita contribuidores externos).
> - DSO-011 ações fixadas: `PARTIAL` (14 de 31 referências por tag mutável).
> - DSO-006 varredura de histórico: `NOT_TESTED` (precisa do histórico completo; posso rodar a ferramenta local sobre o clone que você fornecer, `ACT-2`, após a autorização).
> - DSO-009, DSO-013, DSO-014: `NOT_TESTED` (sem acesso a *runners*, *environments* e registry).
>
> Artefatos: `T05` (3 achados), `T06` (rascunho de plano) e `T11` (exports redigidos).
>
> ⛔ **PARE:** o plano inclui (a) ativar proteção do `main` sem exceção para administradores, o que pode bloquear entregas hoje, (b) rotacionar o segredo exposto ao `docs.yml`, o que pode interromper integrações. Não executo nenhum dos dois sem sua aprovação explícita, janela e responsável. Aprova o plano no `T06`, ou prefere começar em modo de aviso?

## 14. Referências oficiais

- NIST SP 800-218 — Secure Software Development Framework (SSDF) v1.1 (a v1.2 permanece em draft) — NIST — https://csrc.nist.gov/pubs/sp/800/218/final — registro: REF-002. Base dos grupos PO, PS, PW e RV (DSO-001 e demais).
- NIST SP 800-218A — SSDF Community Profile para IA generativa — NIST — https://csrc.nist.gov/pubs/sp/800/218/a/final — registro: REF-004. Contexto de DSO-C02.
- NIST SP 800-204D — Software Supply Chain Security in DevSecOps CI/CD Pipelines — NIST — https://csrc.nist.gov/pubs/sp/800/204/d/final — registro: REF-020. Estratégias de CI/CD de DSO-007 a DSO-019.
- OWASP Top 10 CI/CD Security Risks (CICD-SEC-1 a 10) — OWASP — https://owasp.org/www-project-top-10-ci-cd-security-risks/ — registro: REF-042. Catálogo de ameaças da seção 2.
- OWASP Non-Human Identities Top 10 2025 — OWASP — https://owasp.org/www-project-non-human-identities-top-10/2025/ — registro: REF-044. Tokens e segredos de pipeline (DSO-010, DSO-012).
- OWASP Cheat Sheet Series — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. Apoio prático de CI/CD e segredos.
- OWASP SAMM v2 — OWASP — https://owaspsamm.org/ — registro: REF-045. Maturidade do SDLC (DSO-001, DSO-C03).
- SLSA v1.2 (Build e Source) — OpenSSF — https://slsa.dev/spec/v1.2/ — registro: REF-058. Requisitos de fonte (DSO-003, DSO-004) e build (DSO-019); detalhes em M13.
- OpenSSF Scorecard — OpenSSF — https://scorecard.dev/ — registro: REF-062. Verificações de postura (DSO-C03).
- Sigstore — OpenSSF — https://www.sigstore.dev/ — registro: REF-061. Assinatura sem chaves de commits (DSO-C01).
- CIS Critical Security Controls v8.1 — CIS — https://www.cisecurity.org/controls/v8-1 — registro: REF-046. Mapeamento de controles de acesso e inventário.
- NIST Cybersecurity Framework 2.0 — NIST — https://www.nist.gov/cyberframework — registro: REF-001. Taxonomia de cobertura.
- NIST SP 800-92 — Guide to Computer Security Log Management (edição 2006 vigente) — NIST — https://csrc.nist.gov/projects/log-management — registro: REF-016. Higiene de logs (DSO-017).
- NIST SP 800-61 Rev. 3 — Incident Response — NIST — https://csrc.nist.gov/pubs/sp/800/61/r3/final — registro: REF-010. Resposta a vazamento (DSO-020).
- OWASP Top 10 for LLM Applications 2026 — OWASP GenAI Security Project — https://genai.owasp.org/top-10-for-llm-applications-2026/ — registro: REF-039. Excesso de agência em assistentes de CI (DSO-C02).
- MITRE ATT&CK v20 — MITRE — https://attack.mitre.org/ — registro: REF-048. Técnicas citadas na seção 2.
- Documentação de endurecimento de GitHub Actions e de CI do GitLab — GitHub/GitLab — https://docs.github.com/actions/security-guides ; https://docs.gitlab.com/ee/ci/ — registro: REF-124. Orientação de fornecedor para DSO-008 e DSO-009.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M03 — Identidade | SSO, MFA e ciclo de vida das identidades de desenvolvedores | DSO-002 |
| M04 — PAM e SoD | Segregação de autor, aprovador e implantador; contas privilegiadas do VCS/CI | DSO-013 |
| M07 — Dados, chaves e segredos | Cofre, rotação e playbook de vazamento; DSO cobre uso no CI e ação no repositório | DSO-006, DSO-012, DSO-020 |
| M11 — Cloud, containers e IaC | Papéis OIDC na nuvem, varredura de IaC, admission control | DSO-010, DSO-016, DSO-019 |
| M13 — Cadeia de suprimentos | SCA, SBOM, assinatura, proveniência e imagens base; DSO fornece o pipeline que os executa | DSO-005, DSO-016, DSO-019 |
| M14 — Logging e resposta | Retenção e detecção sobre logs de auditoria; incidentes de segredo | DSO-018, DSO-020 |
| M18 — IA/LLM e agentes | Segurança de assistentes e agentes de código | DSO-C02 |
| M20 — Testes e auditoria | Estratégia de testes e limiares; DSO integra e bloqueia | DSO-005, DSO-016 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente DevSecOps & Supply Chain (construção 2026-12-11) | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-C (RC-007, RC-008, RC-009, RC-010, RC-020 a RC-026, RC-079) |
