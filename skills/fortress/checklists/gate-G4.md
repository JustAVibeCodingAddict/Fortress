# Checklist do gate G4 — Infraestrutura como código

> Arquivo **gerado** por `tools/validate_fortress.py --generate` a partir dos blocos de requisito dos módulos. Não edite manualmente: altere o módulo e gere de novo.

Critérios de decisão, responsáveis e ação em caso de falha: [core/gates.md](../core/gates.md). Estados permitidos: `PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED` ([core/evidencias-estados.md](../core/evidencias-estados.md)).

Como usar: (1) filtre pelos módulos aplicáveis e pelo perfil do sistema; (2) preencha `Estado` e `Evidência` (IDs `EV-NNN`); (3) nunca marque `PASS` sem evidência de força adequada; (4) itens `FAIL`, `PARTIAL`, `NOT_TESTED` ou `BLOCKED` sem exceção aprovada impedem a decisão `APROVADO`.

## M02 — TMA

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TMA-007](../modules/M02-modelagem-ameacas-arquitetura.md#tma-007--defesa-em-profundidade-compartimentalização-e-menor-privilégio-no-desenho) | Defesa em profundidade, compartimentalização e menor privilégio no desenho | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-009](../modules/M02-modelagem-ameacas-arquitetura.md#tma-009--seguro-por-padrão-e-redução-de-superfície) | Seguro por padrão e redução de superfície | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-010](../modules/M02-modelagem-ameacas-arquitetura.md#tma-010--separação-de-ambientes-no-desenho) | Separação de ambientes no desenho | OBRIG. | P1, P2, P3 |  |  |  |

## M07 — DAT

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DAT-004](../modules/M07-dados-criptografia-chaves-segredos.md#dat-004--criptografia-em-repouso-proporcional-à-classificação) | Criptografia em repouso proporcional à classificação | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-007](../modules/M07-dados-criptografia-chaves-segredos.md#dat-007--kmshsm-hierarquia-de-chaves-e-envelope-encryption) | KMS/HSM, hierarquia de chaves e *envelope encryption* | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-C01](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c01--byokhyok-e-controle-de-chaves-pelo-cliente) | BYOK/HYOK e controle de chaves pelo cliente | COND. | P2, P3 |  |  |  |

## M08 — DBS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DBS-001](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-001--inventário-de-serviços-de-dados-e-ausência-de-exposição-pública) | Inventário de serviços de dados e ausência de exposição pública | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-005](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-005--criptografia-em-repouso-dos-serviços-de-dados-conforme-m07) | Criptografia em repouso dos serviços de dados conforme M07 | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-007](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-007--baseline-de-hardening-e-gestão-de-patches) | Baseline de hardening e gestão de patches | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-011](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-011--filas-e-streams-autenticação-tls-e-acls) | Filas e streams: autenticação, TLS e ACLs | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-013](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-013--object-storage-bloqueio-de-acesso-público-e-políticas-mínimas) | Object storage: bloqueio de acesso público e políticas mínimas | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-015](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-015--compartilhamentos-de-arquivos-smb-e-nfs) | Compartilhamentos de arquivos: SMB e NFS | OBRIG. | P2, P3 |  |  |  |
| [DBS-016](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-016--motores-de-busca-e-bancos-vetoriais-sem-exposição-e-com-autenticação) | Motores de busca e bancos vetoriais sem exposição e com autenticação | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-C03](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c03--imutabilidade-e-object-lock-para-dados-e-logs-críticos) | Imutabilidade e *object lock* para dados e logs críticos | COND. | P2, P3 |  |  |  |
| [DBS-C04](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c04--acesso-privado-ao-serviço-private-endpoints-e-controle-de-saída) | Acesso privado ao serviço (private endpoints) e controle de saída | COND. | P2, P3 |  |  |  |
| [DBS-C05](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c05--isolamento-forte-por-tenant-banco-conta-ou-chave-dedicada) | Isolamento forte por *tenant* (banco, conta ou chave dedicada) | COND. | P3 |  |  |  |
| [DBS-C06](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-c06--segurança-de-backups-e-dumps-acessados-via-serviços-de-dados) | Segurança de *backups* e *dumps* acessados via serviços de dados | COND. | P2, P3 |  |  |  |

## M09 — SYS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [SYS-001](../modules/M09-sistemas-operacionais-endpoints.md#sys-001--baseline-de-hardening-documentado-e-aplicado-por-classe-de-sistema) | Baseline de hardening documentado e aplicado por classe de sistema | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-002](../modules/M09-sistemas-operacionais-endpoints.md#sys-002--gestão-de-configuração-como-código-e-detecção-de-drift) | Gestão de configuração como código e detecção de *drift* | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-003](../modules/M09-sistemas-operacionais-endpoints.md#sys-003--imagens-douradas-e-reconstrução-em-vez-de-reparo) | Imagens douradas e reconstrução em vez de reparo | OBRIG. | P2, P3 |  |  |  |
| [SYS-008](../modules/M09-sistemas-operacionais-endpoints.md#sys-008--execução-de-código-restrita-no-endpoint) | Execução de código restrita no endpoint | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-011](../modules/M09-sistemas-operacionais-endpoints.md#sys-011--firewall-de-host-serviços-mínimos-e-superfície-reduzida) | Firewall de host, serviços mínimos e superfície reduzida | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-012](../modules/M09-sistemas-operacionais-endpoints.md#sys-012--secure-boot-tpm-e-proteção-de-integridade-de-inicialização) | *Secure boot*, TPM e proteção de integridade de inicialização | OBRIG. | P2, P3 |  |  |  |
| [SYS-013](../modules/M09-sistemas-operacionais-endpoints.md#sys-013--ssh-e-rdp-sem-exposição-pública-e-com-autenticação-forte) | SSH e RDP: sem exposição pública e com autenticação forte | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-016](../modules/M09-sistemas-operacionais-endpoints.md#sys-016--hardening-e-isolamento-de-hipervisores-e-plataforma-de-virtualização) | Hardening e isolamento de hipervisores e plataforma de virtualização | OBRIG. | P2, P3 |  |  |  |
| [SYS-C01](../modules/M09-sistemas-operacionais-endpoints.md#sys-c01--allowlisting-de-aplicações) | *Allowlisting* de aplicações | COND. | P3 |  |  |  |
| [SYS-C03](../modules/M09-sistemas-operacionais-endpoints.md#sys-c03--certificados-ssh-de-curta-duração) | Certificados SSH de curta duração | COND. | P2, P3 |  |  |  |
| [SYS-C04](../modules/M09-sistemas-operacionais-endpoints.md#sys-c04--correção-a-quente-e-infraestrutura-imutável-completa) | Correção a quente e infraestrutura imutável completa | COND. | P3 |  |  |  |

## M10 — NET

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [NET-001](../modules/M10-redes-dns-tls-segmentacao.md#net-001--zonas-de-rede-definidas-e-fluxos-entre-zonas-documentados) | Zonas de rede definidas e fluxos entre zonas documentados | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-002](../modules/M10-redes-dns-tls-segmentacao.md#net-002--firewalls-com-default-deny-dono-e-revisão-periódica) | *Firewalls* com *default deny*, dono e revisão periódica | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-004](../modules/M10-redes-dns-tls-segmentacao.md#net-004--controle-leste-oeste-e-microssegmentação) | Controle leste-oeste e microssegmentação | OBRIG. | P2, P3 |  |  |  |
| [NET-005](../modules/M10-redes-dns-tls-segmentacao.md#net-005--paridade-de-controles-entre-ipv4-e-ipv6) | Paridade de controles entre IPv4 e IPv6 | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-006](../modules/M10-redes-dns-tls-segmentacao.md#net-006--egress-restrito-para-servidores) | *Egress* restrito para servidores | OBRIG. | P2, P3 |  |  |  |
| [NET-013](../modules/M10-redes-dns-tls-segmentacao.md#net-013--dns-protetivo-interno-e-proteção-do-resolvedor) | DNS protetivo interno e proteção do resolvedor | OBRIG. | P2, P3 |  |  |  |
| [NET-016](../modules/M10-redes-dns-tls-segmentacao.md#net-016--tls-moderno-12-apenas-suítes-fortes-e-validação-de-certificado) | TLS moderno: 1.2+ apenas, suítes fortes e validação de certificado | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-018](../modules/M10-redes-dns-tls-segmentacao.md#net-018--hardening-de-dispositivos-de-rede-e-plano-de-gestão-isolado) | *Hardening* de dispositivos de rede e plano de gestão isolado | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-C04](../modules/M10-redes-dns-tls-segmentacao.md#net-c04--pki-privada-para-mtls-interno) | PKI privada para mTLS interno | COND. | P2, P3 |  |  |  |
| [NET-C05](../modules/M10-redes-dns-tls-segmentacao.md#net-c05--nac-e-autenticação-de-dispositivos-na-rede) | NAC e autenticação de dispositivos na rede | COND. | P3 |  |  |  |

## M11 — CLD

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [CLD-001](../modules/M11-cloud-containers-kubernetes-iac.md#cld-001--organização-de-contas-separação-por-ambiente-responsabilidade-compartilhada-e-propriedade) | Organização de contas, separação por ambiente, responsabilidade compartilhada e propriedade | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-003](../modules/M11-cloud-containers-kubernetes-iac.md#cld-003--guardrails-preventivos-na-organização) | Guardrails preventivos na organização | OBRIG. | P2, P3 |  |  |  |
| [CLD-004](../modules/M11-cloud-containers-kubernetes-iac.md#cld-004--menor-privilégio-em-iam-de-cloud-sem-curingas-em-ações-e-recursos-sensíveis) | Menor privilégio em IAM de cloud sem curingas em ações e recursos sensíveis | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-005](../modules/M11-cloud-containers-kubernetes-iac.md#cld-005--boundaries-analisadores-de-acesso-e-prevenção-de-escalada-de-privilégio) | Boundaries, analisadores de acesso e prevenção de escalada de privilégio | OBRIG. | P2, P3 |  |  |  |
| [CLD-006](../modules/M11-cloud-containers-kubernetes-iac.md#cld-006--identidade-de-workload-e-federação-oidc-sem-credenciais-de-longa-duração) | Identidade de workload e federação OIDC sem credenciais de longa duração | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-007](../modules/M11-cloud-containers-kubernetes-iac.md#cld-007--proteção-do-serviço-de-metadados-de-instância) | Proteção do serviço de metadados de instância | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-008](../modules/M11-cloud-containers-kubernetes-iac.md#cld-008--logs-de-auditoria-do-provedor-habilitados-na-organização-e-protegidos) | Logs de auditoria do provedor habilitados na organização e protegidos | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-009](../modules/M11-cloud-containers-kubernetes-iac.md#cld-009--sem-exposição-pública-não-intencional-e-criptografia-por-padrão) | Sem exposição pública não intencional e criptografia por padrão | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-011](../modules/M11-cloud-containers-kubernetes-iac.md#cld-011--construções-de-rede-em-cloud-grupos-de-segurança-private-endpoints-e-sub-redes) | Construções de rede em cloud: grupos de segurança, *private endpoints* e sub-redes | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-012](../modules/M11-cloud-containers-kubernetes-iac.md#cld-012--serverless-e-serviços-gerenciados-permissões-por-função-segredos-e-eventos-não-confiáveis) | *Serverless* e serviços gerenciados: permissões por função, segredos e eventos não confiáveis | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-013](../modules/M11-cloud-containers-kubernetes-iac.md#cld-013--imagens-de-container-mínimas-e-execução-sem-privilégios) | Imagens de container mínimas e execução sem privilégios | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-015](../modules/M11-cloud-containers-kubernetes-iac.md#cld-015--api-server-do-kubernetes-privado-e-autenticado) | API server do Kubernetes privado e autenticado | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-016](../modules/M11-cloud-containers-kubernetes-iac.md#cld-016--rbac-mínimo-e-tokens-de-service-account) | RBAC mínimo e tokens de *service account* | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-017](../modules/M11-cloud-containers-kubernetes-iac.md#cld-017--pod-security-standards-restricted-com-admission-control) | Pod Security Standards `restricted` com admission control | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-018](../modules/M11-cloud-containers-kubernetes-iac.md#cld-018--networkpolicy-com-default-deny) | NetworkPolicy com *default deny* | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-019](../modules/M11-cloud-containers-kubernetes-iac.md#cld-019--secrets-do-kubernetes-criptografados-em-repouso-e-segredos-externos) | *Secrets* do Kubernetes criptografados em repouso e segredos externos | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-020](../modules/M11-cloud-containers-kubernetes-iac.md#cld-020--proteção-do-etcd-e-audit-logging-do-kubernetes) | Proteção do etcd e *audit logging* do Kubernetes | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-022](../modules/M11-cloud-containers-kubernetes-iac.md#cld-022--varredura-de-iac-e-policy-as-code-como-gate) | Varredura de IaC e *policy as code* como gate | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-023](../modules/M11-cloud-containers-kubernetes-iac.md#cld-023--state-de-iac-protegido) | *State* de IaC protegido | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-024](../modules/M11-cloud-containers-kubernetes-iac.md#cld-024--plan-revisado-e-aprovado-módulos-confiáveis-e-apply-controlado) | *Plan* revisado e aprovado, módulos confiáveis e *apply* controlado | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-025](../modules/M11-cloud-containers-kubernetes-iac.md#cld-025--sem-segredos-em-iac-e-detecção-de-drift) | Sem segredos em IaC e detecção de *drift* | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-C05](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c05--recursos-de-computação-efêmeros-e-imutáveis-sem-acesso-interativo) | Recursos de computação efêmeros e imutáveis, sem acesso interativo | COND. | P2, P3 |  |  |  |

## M18 — AIS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [AIS-009](../modules/M18-ia-llm-agentes.md#ais-009--sandbox-para-execução-de-código-e-ferramentas-arriscadas) | Sandbox para execução de código e ferramentas arriscadas | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-C03](../modules/M18-ia-llm-agentes.md#ais-c03--modelos-hospedados-localmente-self-hosted-inference) | Modelos hospedados localmente (*self-hosted inference*) | COND. | P2, P3 |  |  |  |
| [AIS-C04](../modules/M18-ia-llm-agentes.md#ais-c04--gateway-de-llm-com-políticas) | Gateway de LLM com políticas | COND. | P2, P3 |  |  |  |

## M20 — TST

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TST-006](../modules/M20-testes-validacao-auditoria.md#tst-006--varreduras-de-dependências-segredos-iac-e-containers-execução-e-cobertura) | Varreduras de dependências, segredos, IaC e containers: execução e cobertura | OBRIG. | P1, P2, P3 |  |  |  |
| [TST-C07](../modules/M20-testes-validacao-auditoria.md#tst-c07--revisão-de-configuração-cloud-e-kubernetes-por-varredura-de-benchmarks) | Revisão de configuração cloud e Kubernetes por varredura de benchmarks | COND. | P2, P3 |  |  |  |
