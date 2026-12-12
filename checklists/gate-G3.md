# Checklist do gate G3 — Build e dependências

> Arquivo **gerado** por `tools/validate_fortress.py --generate` a partir dos blocos de requisito dos módulos. Não edite manualmente: altere o módulo e gere de novo.

Critérios de decisão, responsáveis e ação em caso de falha: [core/gates.md](../core/gates.md). Estados permitidos: `PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED` ([core/evidencias-estados.md](../core/evidencias-estados.md)).

Como usar: (1) filtre pelos módulos aplicáveis e pelo perfil do sistema; (2) preencha `Estado` e `Evidência` (IDs `EV-NNN`); (3) nunca marque `PASS` sem evidência de força adequada; (4) itens `FAIL`, `PARTIAL`, `NOT_TESTED` ou `BLOCKED` sem exceção aprovada impedem a decisão `APROVADO`.

## M07 — DAT

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DAT-005](../modules/M07-dados-criptografia-chaves-segredos.md#dat-005--algoritmos-aprovados-e-proibidos) | Algoritmos aprovados e proibidos | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-006](../modules/M07-dados-criptografia-chaves-segredos.md#dat-006--bibliotecas-maduras-sem-cripto-caseira-csprng-e-uso-correto-de-nonce) | Bibliotecas maduras, sem cripto caseira, CSPRNG e uso correto de *nonce* | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-010](../modules/M07-dados-criptografia-chaves-segredos.md#dat-010--inventário-criptográfico-cbom-e-agilidade-criptográfica) | Inventário criptográfico (CBOM) e agilidade criptográfica | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-011](../modules/M07-dados-criptografia-chaves-segredos.md#dat-011--segredos-em-cofre-nunca-em-código-imagens-ou-arquivos-versionados) | Segredos em cofre, nunca em código, imagens ou arquivos versionados | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-C02](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c02--módulos-criptográficos-validados-fips-140-3) | Módulos criptográficos validados (FIPS 140-3) | COND. | P3 |  |  |  |

## M11 — CLD

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [CLD-006](../modules/M11-cloud-containers-kubernetes-iac.md#cld-006--identidade-de-workload-e-federação-oidc-sem-credenciais-de-longa-duração) | Identidade de workload e federação OIDC sem credenciais de longa duração | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-013](../modules/M11-cloud-containers-kubernetes-iac.md#cld-013--imagens-de-container-mínimas-e-execução-sem-privilégios) | Imagens de container mínimas e execução sem privilégios | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-014](../modules/M11-cloud-containers-kubernetes-iac.md#cld-014--varredura-de-imagens-e-de-configuração-no-build-e-no-registry) | Varredura de imagens e de configuração no build e no registry | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-019](../modules/M11-cloud-containers-kubernetes-iac.md#cld-019--secrets-do-kubernetes-criptografados-em-repouso-e-segredos-externos) | *Secrets* do Kubernetes criptografados em repouso e segredos externos | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-022](../modules/M11-cloud-containers-kubernetes-iac.md#cld-022--varredura-de-iac-e-policy-as-code-como-gate) | Varredura de IaC e *policy as code* como gate | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-023](../modules/M11-cloud-containers-kubernetes-iac.md#cld-023--state-de-iac-protegido) | *State* de IaC protegido | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-025](../modules/M11-cloud-containers-kubernetes-iac.md#cld-025--sem-segredos-em-iac-e-detecção-de-drift) | Sem segredos em IaC e detecção de *drift* | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-C03](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c03--verificação-de-assinatura-de-imagens-na-admissão) | Verificação de assinatura de imagens na admissão | COND. | P2, P3 |  |  |  |

## M12 — DSO

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DSO-003](../modules/M12-devsecops-cicd-repositorios.md#dso-003--proteção-de-branches-e-tags-sem-force-push-sem-exclusão-sem-push-direto) | Proteção de branches e tags: sem force-push, sem exclusão, sem push direto | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-005](../modules/M12-devsecops-cicd-repositorios.md#dso-005--verificações-obrigatórias-como-condição-de-merge) | Verificações obrigatórias como condição de merge | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-006](../modules/M12-devsecops-cicd-repositorios.md#dso-006--secret-scanning-com-push-protection-e-varredura-de-histórico) | Secret scanning com push protection e varredura de histórico | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-007](../modules/M12-devsecops-cicd-repositorios.md#dso-007--pipeline-como-código-revisado-e-controle-de-fluxo-do-cicd) | Pipeline como código revisado e controle de fluxo do CI/CD | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-008](../modules/M12-devsecops-cicd-repositorios.md#dso-008--defesa-contra-poisoned-pipeline-execution-forks-e-pull_request_target) | Defesa contra poisoned pipeline execution: forks e pull_request_target | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-009](../modules/M12-devsecops-cicd-repositorios.md#dso-009--runners-efêmeros-isolados-e-nunca-auto-hospedados-em-repositórios-públicos) | Runners efêmeros, isolados e nunca auto-hospedados em repositórios públicos | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-010](../modules/M12-devsecops-cicd-repositorios.md#dso-010--tokens-do-pipeline-com-permissões-mínimas-e-oidc-para-cloud) | Tokens do pipeline com permissões mínimas e OIDC para cloud | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-011](../modules/M12-devsecops-cicd-repositorios.md#dso-011--ações-plugins-e-imagens-de-job-de-terceiros-fixados-por-identificador-imutável) | Ações, plugins e imagens de job de terceiros fixados por identificador imutável | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-012](../modules/M12-devsecops-cicd-repositorios.md#dso-012--segredos-de-ci-por-ambiente-indisponíveis-a-forks-e-com-higiene-de-credenciais) | Segredos de CI por ambiente, indisponíveis a forks e com higiene de credenciais | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-013](../modules/M12-devsecops-cicd-repositorios.md#dso-013--ambientes-protegidos-com-aprovadores-e-segregação-de-funções-para-produção) | Ambientes protegidos com aprovadores e segregação de funções para produção | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-014](../modules/M12-devsecops-cicd-repositorios.md#dso-014--registries-de-artefatos-e-imagens-acesso-mínimo-imutabilidade-e-retenção) | Registries de artefatos e imagens: acesso mínimo, imutabilidade e retenção | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-015](../modules/M12-devsecops-cicd-repositorios.md#dso-015--separação-de-credenciais-e-de-identidades-entre-dev-stage-e-prod) | Separação de credenciais e de identidades entre dev, stage e prod | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-016](../modules/M12-devsecops-cicd-repositorios.md#dso-016--testes-de-segurança-no-pipeline-com-limiares-de-bloqueio) | Testes de segurança no pipeline com limiares de bloqueio | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-017](../modules/M12-devsecops-cicd-repositorios.md#dso-017--higiene-de-logs-de-build-e-de-artefatos-de-ci) | Higiene de logs de build e de artefatos de CI | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-019](../modules/M12-devsecops-cicd-repositorios.md#dso-019--integridade-do-artefato-promovido-construir-uma-vez-promover-o-mesmo-digest) | Integridade do artefato promovido: construir uma vez, promover o mesmo digest | OBRIG. | P2, P3 |  |  |  |
| [DSO-C01](../modules/M12-devsecops-cicd-repositorios.md#dso-c01--commits-e-tags-assinados) | Commits e tags assinados | COND. | P2, P3 |  |  |  |
| [DSO-C02](../modules/M12-devsecops-cicd-repositorios.md#dso-c02--assistentes-de-código-por-ia-no-ide-e-no-ci) | Assistentes de código por IA no IDE e no CI | COND. | P1, P2, P3 |  |  |  |
| [DSO-C04](../modules/M12-devsecops-cicd-repositorios.md#dso-c04--runners-auto-hospedados-hardening-adicional) | Runners auto-hospedados: hardening adicional | COND. | P2, P3 |  |  |  |
| [DSO-C05](../modules/M12-devsecops-cicd-repositorios.md#dso-c05--segurança-de-plataformas-de-cicd-autogeridas) | Segurança de plataformas de CI/CD autogeridas | COND. | P2, P3 |  |  |  |

## M13 — SCM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [SCM-001](../modules/M13-cadeia-suprimentos-dependencias.md#scm-001--avaliação-de-uma-dependência-antes-de-adicioná-la) | Avaliação de uma dependência antes de adicioná-la | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-002](../modules/M13-cadeia-suprimentos-dependencias.md#scm-002--inventário-completo-de-dependências-diretas-e-transitivas) | Inventário completo de dependências diretas e transitivas | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-003](../modules/M13-cadeia-suprimentos-dependencias.md#scm-003--sca-contínuo-no-pr-no-build-e-em-agendamento) | SCA contínuo no PR, no build e em agendamento | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-004](../modules/M13-cadeia-suprimentos-dependencias.md#scm-004--lockfiles-com-hashes-e-instalação-estrita) | Lockfiles com hashes e instalação estrita | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-005](../modules/M13-cadeia-suprimentos-dependencias.md#scm-005--versões-fixadas-e-sem-referências-flutuantes) | Versões fixadas e sem referências flutuantes | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-006](../modules/M13-cadeia-suprimentos-dependencias.md#scm-006--registry-privado-ou-proxy-e-defesa-contra-dependency-confusion) | Registry privado ou proxy e defesa contra dependency confusion | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-007](../modules/M13-cadeia-suprimentos-dependencias.md#scm-007--validação-de-nome-existência-reputação-e-idade-de-pacotes-typosquatting-e-slopsquatting) | Validação de nome, existência, reputação e idade de pacotes (typosquatting e slopsquatting) | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-008](../modules/M13-cadeia-suprimentos-dependencias.md#scm-008--scripts-de-instalação-e-de-ciclo-de-vida-desativados-ou-revisados) | Scripts de instalação e de ciclo de vida desativados ou revisados | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-009](../modules/M13-cadeia-suprimentos-dependencias.md#scm-009--detecção-de-pacotes-maliciosos-e-resposta) | Detecção de pacotes maliciosos e resposta | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-010](../modules/M13-cadeia-suprimentos-dependencias.md#scm-010--política-de-atualização-de-dependências-com-revisão) | Política de atualização de dependências com revisão | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-011](../modules/M13-cadeia-suprimentos-dependencias.md#scm-011--dependências-em-fim-de-vida-abandonadas-ou-sem-mantenedor) | Dependências em fim de vida, abandonadas ou sem mantenedor | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-012](../modules/M13-cadeia-suprimentos-dependencias.md#scm-012--vendoring-e-código-de-terceiros-copiado) | Vendoring e código de terceiros copiado | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-013](../modules/M13-cadeia-suprimentos-dependencias.md#scm-013--sbom-por-release-armazenado-e-consultável) | SBOM por release, armazenado e consultável | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-014](../modules/M13-cadeia-suprimentos-dependencias.md#scm-014--proveniência-de-build-slsa-com-nível-proporcional-ao-perfil) | Proveniência de build (SLSA) com nível proporcional ao perfil | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-015](../modules/M13-cadeia-suprimentos-dependencias.md#scm-015--assinatura-de-artefatos-e-verificação-antes-do-deploy) | Assinatura de artefatos e verificação antes do deploy | OBRIG. | P2, P3 |  |  |  |
| [SCM-016](../modules/M13-cadeia-suprimentos-dependencias.md#scm-016--imagens-base-confiáveis-mínimas-e-fixadas-por-digest) | Imagens base confiáveis, mínimas e fixadas por digest | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-017](../modules/M13-cadeia-suprimentos-dependencias.md#scm-017--prazos-de-correção-para-vulnerabilidades-em-dependências) | Prazos de correção para vulnerabilidades em dependências | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-019](../modules/M13-cadeia-suprimentos-dependencias.md#scm-019--publicação-segura-em-registries-públicos-contas-tokens-e-proveniência) | Publicação segura em registries públicos (contas, tokens e proveniência) | OBRIG. | P2, P3 |  |  |  |
| [SCM-C01](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c01--análise-de-acessibilidade-reachability-para-priorização) | Análise de acessibilidade (reachability) para priorização | COND. | P2, P3 |  |  |  |
| [SCM-C02](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c02--período-de-espera-para-novas-versões) | Período de espera para novas versões | COND. | P2, P3 |  |  |  |
| [SCM-C03](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c03--builds-reproduzíveis) | Builds reproduzíveis | COND. | P3 |  |  |  |
| [SCM-C04](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c04--vex-vulnerability-exploitability-exchange) | VEX (Vulnerability Exploitability eXchange) | COND. | P2, P3 |  |  |  |
| [SCM-C05](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c05--inventário-técnico-de-licenças-oss) | Inventário técnico de licenças OSS | COND. | P2, P3 |  |  |  |

## M17 — TPR

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TPR-015](../modules/M17-terceiros-fornecedores.md#tpr-015--fornecedores-de-software-sbom-vulnerabilidades-e-atualização) | Fornecedores de software: SBOM, vulnerabilidades e atualização | OBRIG. | P2, P3 |  |  |  |

## M18 — AIS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [AIS-010](../modules/M18-ia-llm-agentes.md#ais-010--segredos-nunca-em-prompts-system-prompt-não-é-segredo-nem-controle) | Segredos nunca em prompts; system prompt não é segredo nem controle | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-015](../modules/M18-ia-llm-agentes.md#ais-015--cadeia-de-suprimentos-de-modelos-proveniência-formato-seguro-e-versões-fixadas) | Cadeia de suprimentos de modelos: proveniência, formato seguro e versões fixadas | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-016](../modules/M18-ia-llm-agentes.md#ais-016--servidores-mcp-e-plugins-confiança-autenticação-versões-e-consentimento) | Servidores MCP e *plugins*: confiança, autenticação, versões e consentimento | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-025](../modules/M18-ia-llm-agentes.md#ais-025--código-gerado-por-ia-e-agentes-de-codificação) | Código gerado por IA e agentes de codificação | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-C02](../modules/M18-ia-llm-agentes.md#ais-c02--treino-ajuste-fino-ou-modelos-próprios) | Treino, ajuste fino ou modelos próprios | COND. | P2, P3 |  |  |  |

## M20 — TST

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TST-006](../modules/M20-testes-validacao-auditoria.md#tst-006--varreduras-de-dependências-segredos-iac-e-containers-execução-e-cobertura) | Varreduras de dependências, segredos, IaC e containers: execução e cobertura | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-010](../modules/M20-testes-validacao-auditoria.md#tst-010--evidência-de-configuração-e-qualidade-das-ferramentas-de-teste) | Evidência de configuração e qualidade das ferramentas de teste | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-011](../modules/M20-testes-validacao-auditoria.md#tst-011--triagem-de-falsos-positivos-e-supressões-com-justificativa-e-expiração) | Triagem de falsos positivos e supressões com justificativa e expiração | OBRIG. | P1, P2, P3 |  |  |  |
