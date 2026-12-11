# Checklist do gate G6 — Deploy e mudança em produção

> Arquivo **gerado** por `tools/validate_fortress.py --generate` a partir dos blocos de requisito dos módulos. Não edite manualmente: altere o módulo e gere de novo.

Critérios de decisão, responsáveis e ação em caso de falha: [core/gates.md](../core/gates.md). Estados permitidos: `PASS`, `FAIL`, `PARTIAL`, `NOT_TESTED`, `NOT_APPLICABLE`, `BLOCKED` ([core/evidencias-estados.md](../core/evidencias-estados.md)).

Como usar: (1) filtre pelos módulos aplicáveis e pelo perfil do sistema; (2) preencha `Estado` e `Evidência` (IDs `EV-NNN`); (3) nunca marque `PASS` sem evidência de força adequada; (4) itens `FAIL`, `PARTIAL`, `NOT_TESTED` ou `BLOCKED` sem exceção aprovada impedem a decisão `APROVADO`.

## M02 — TMA

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TMA-010](../modules/M02-modelagem-ameacas-arquitetura.md#tma-010--separação-de-ambientes-no-desenho) | Separação de ambientes no desenho | OBRIG. | P1, P2, P3 |  |  |  |
| [TMA-017](../modules/M02-modelagem-ameacas-arquitetura.md#tma-017--risco-residual-registrado-com-dono-e-prazo) | Risco residual registrado com dono e prazo | OBRIG. | P1, P2, P3 |  |  |  |

## M04 — PAM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [PAM-003](../modules/M04-pam-sod-insider-risk.md#pam-003--cofre-pam-e-fim-de-credenciais-privilegiadas-compartilhadas-e-estáticas) | Cofre PAM e fim de credenciais privilegiadas compartilhadas e estáticas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-004](../modules/M04-pam-sod-insider-risk.md#pam-004--intermediação-e-gravação-de-sessões-privilegiadas) | Intermediação e gravação de sessões privilegiadas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-005](../modules/M04-pam-sod-insider-risk.md#pam-005--acesso-just-in-time-e-just-enough-sem-privilégio-permanente) | Acesso just-in-time e just-enough, sem privilégio permanente | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-006](../modules/M04-pam-sod-insider-risk.md#pam-006--contas-break-glass-seladas-monitoradas-e-testadas) | Contas break-glass seladas, monitoradas e testadas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-007](../modules/M04-pam-sod-insider-risk.md#pam-007--administração-somente-a-partir-de-dispositivos-gerenciados-e-endurecidos-paw-em-p3) | Administração somente a partir de dispositivos gerenciados e endurecidos; PAW em P3 | OBRIG. | P2, P3 |  |  |  |
| [PAM-008](../modules/M04-pam-sod-insider-risk.md#pam-008--tiering-de-diretório-e-modelo-de-acesso-corporativo) | Tiering de diretório e modelo de acesso corporativo | OBRIG. | P2, P3 |  |  |  |
| [PAM-009](../modules/M04-pam-sod-insider-risk.md#pam-009--proteção-reforçada-de-ativos-tier-0) | Proteção reforçada de ativos Tier 0 | OBRIG. | P2, P3 |  |  |  |
| [PAM-010](../modules/M04-pam-sod-insider-risk.md#pam-010--matriz-de-segregação-de-funções-e-combinações-tóxicas) | Matriz de segregação de funções e combinações tóxicas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-011](../modules/M04-pam-sod-insider-risk.md#pam-011--quatro-olhos-para-operações-críticas) | Quatro olhos para operações críticas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-014](../modules/M04-pam-sod-insider-risk.md#pam-014--acesso-de-desenvolvedores-à-produção) | Acesso de desenvolvedores à produção | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-015](../modules/M04-pam-sod-insider-risk.md#pam-015--rotação-e-governança-de-credenciais-de-nhis-privilegiadas) | Rotação e governança de credenciais de NHIs privilegiadas | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-020](../modules/M04-pam-sod-insider-risk.md#pam-020--acesso-privilegiado-de-terceiros-e-msp) | Acesso privilegiado de terceiros e MSP | OBRIG. | P1, P2, P3 |  |  |  |
| [PAM-C04](../modules/M04-pam-sod-insider-risk.md#pam-c04--credenciais-efêmeras-e-acesso-sem-segredo-secretless) | Credenciais efêmeras e acesso sem segredo (secretless) | COND. | P2, P3 |  |  |  |

## M06 — API

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [API-002](../modules/M06-apis-integracoes.md#api-002--versionamento-descontinuação-e-eliminação-de-apis-sombra-e-zumbi) | Versionamento, descontinuação e eliminação de APIs sombra e zumbi | OBRIG. | P1, P2, P3 |  |  |  |
| [API-010](../modules/M06-apis-integracoes.md#api-010--validação-de-resposta-e-erros-sem-vazamento) | Validação de resposta e erros sem vazamento | OBRIG. | P1, P2, P3 |  |  |  |
| [API-015](../modules/M06-apis-integracoes.md#api-015--cors-restritivo-e-configuração-segura-do-ponto-de-acesso) | CORS restritivo e configuração segura do ponto de acesso | OBRIG. | P1, P2, P3 |  |  |  |
| [API-016](../modules/M06-apis-integracoes.md#api-016--gateway-ou-camada-equivalente-como-ponto-de-aplicação-sem-acesso-direto-ao-backend) | Gateway ou camada equivalente como ponto de aplicação, sem acesso direto ao backend | OBRIG. | P2, P3 |  |  |  |
| [API-C02](../modules/M06-apis-integracoes.md#api-c02--grpc-tlsmtls-reflection-desligada-e-autorização-por-método) | gRPC: TLS/mTLS, reflection desligada e autorização por método | COND. | P1, P2, P3 |  |  |  |

## M07 — DAT

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DAT-008](../modules/M07-dados-criptografia-chaves-segredos.md#dat-008--ciclo-de-vida-de-chaves-rotação-revogação-backup-e-destruição) | Ciclo de vida de chaves: rotação, revogação, backup e destruição | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-011](../modules/M07-dados-criptografia-chaves-segredos.md#dat-011--segredos-em-cofre-nunca-em-código-imagens-ou-arquivos-versionados) | Segredos em cofre, nunca em código, imagens ou arquivos versionados | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-012](../modules/M07-dados-criptografia-chaves-segredos.md#dat-012--segredos-de-curta-duração-menor-privilégio-e-rotação) | Segredos de curta duração, menor privilégio e rotação | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-013](../modules/M07-dados-criptografia-chaves-segredos.md#dat-013--playbook-de-vazamento-de-segredo-e-de-chave) | Playbook de vazamento de segredo e de chave | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-017](../modules/M07-dados-criptografia-chaves-segredos.md#dat-017--retenção-técnica-exclusão-segura-e-crypto-shredding) | Retenção técnica, exclusão segura e *crypto-shredding* | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-018](../modules/M07-dados-criptografia-chaves-segredos.md#dat-018--sanitização-de-mídia-e-de-volumes-ao-descartar-ou-reaproveitar) | Sanitização de mídia e de volumes ao descartar ou reaproveitar | OBRIG. | P1, P2, P3 |  |  |  |
| [DAT-C06](../modules/M07-dados-criptografia-chaves-segredos.md#dat-c06--hsm-dedicado-e-cerimônias-de-chaves-para-raízes-de-confiança) | HSM dedicado e cerimônias de chaves para raízes de confiança | COND. | P3 |  |  |  |

## M08 — DBS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DBS-008](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-008--isolamento-multi-tenant-imposto-na-camada-de-armazenamento) | Isolamento multi-tenant imposto na camada de armazenamento | OBRIG. | P2, P3 |  |  |  |
| [DBS-009](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-009--baas-regras-do-firebase-rls-do-supabase-e-chaves-anônima-vs-de-serviço) | BaaS: regras do Firebase, RLS do Supabase e chaves anônima vs. de serviço | OBRIG. | P1, P2, P3 |  |  |  |
| [DBS-018](../modules/M08-bancos-caches-filas-armazenamento.md#dbs-018--acesso-administrativo-e-ad-hoc-a-dados-de-produção) | Acesso administrativo e ad hoc a dados de produção | OBRIG. | P1, P2, P3 |  |  |  |

## M09 — SYS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [SYS-003](../modules/M09-sistemas-operacionais-endpoints.md#sys-003--imagens-douradas-e-reconstrução-em-vez-de-reparo) | Imagens douradas e reconstrução em vez de reparo | OBRIG. | P2, P3 |  |  |  |
| [SYS-004](../modules/M09-sistemas-operacionais-endpoints.md#sys-004--programa-de-patching-com-prazos-por-severidade-e-anéis-de-teste) | Programa de *patching* com prazos por severidade e anéis de teste | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-005](../modules/M09-sistemas-operacionais-endpoints.md#sys-005--resposta-de-emergência-para-vulnerabilidades-exploradas-cisa-kev) | Resposta de emergência para vulnerabilidades exploradas (CISA KEV) | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-006](../modules/M09-sistemas-operacionais-endpoints.md#sys-006--firmware-biosuefi-e-software-em-fim-de-vida) | *Firmware*, BIOS/UEFI e software em fim de vida | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-007](../modules/M09-sistemas-operacionais-endpoints.md#sys-007--edrantimalware-ativo-gerenciado-e-protegido-contra-desativação) | EDR/antimalware ativo, gerenciado e protegido contra desativação | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-009](../modules/M09-sistemas-operacionais-endpoints.md#sys-009--sem-administrador-local-permanente-e-senha-local-única-por-host) | Sem administrador local permanente e senha local única por host | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-010](../modules/M09-sistemas-operacionais-endpoints.md#sys-010--criptografia-de-disco-em-notebooks-estações-e-servidores-com-dados-sensíveis) | Criptografia de disco em notebooks, estações e servidores com dados sensíveis | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-011](../modules/M09-sistemas-operacionais-endpoints.md#sys-011--firewall-de-host-serviços-mínimos-e-superfície-reduzida) | Firewall de host, serviços mínimos e superfície reduzida | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-012](../modules/M09-sistemas-operacionais-endpoints.md#sys-012--secure-boot-tpm-e-proteção-de-integridade-de-inicialização) | *Secure boot*, TPM e proteção de integridade de inicialização | OBRIG. | P2, P3 |  |  |  |
| [SYS-013](../modules/M09-sistemas-operacionais-endpoints.md#sys-013--ssh-e-rdp-sem-exposição-pública-e-com-autenticação-forte) | SSH e RDP: sem exposição pública e com autenticação forte | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-014](../modules/M09-sistemas-operacionais-endpoints.md#sys-014--mídia-removível-e-byod-sob-controle) | Mídia removível e BYOD sob controle | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-015](../modules/M09-sistemas-operacionais-endpoints.md#sys-015--agente-de-log-e-sincronização-de-tempo) | Agente de *log* e sincronização de tempo | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-016](../modules/M09-sistemas-operacionais-endpoints.md#sys-016--hardening-e-isolamento-de-hipervisores-e-plataforma-de-virtualização) | Hardening e isolamento de hipervisores e plataforma de virtualização | OBRIG. | P2, P3 |  |  |  |
| [SYS-017](../modules/M09-sistemas-operacionais-endpoints.md#sys-017--iot-e-embarcados-inventário-credenciais-firmware-e-isolamento) | IoT e embarcados: inventário, credenciais, *firmware* e isolamento | OBRIG. | P1, P2, P3 |  |  |  |
| [SYS-018](../modules/M09-sistemas-operacionais-endpoints.md#sys-018--mdm-e-conformidade-de-dispositivos-finais) | MDM e conformidade de dispositivos finais | OBRIG. | P2, P3 |  |  |  |
| [SYS-C01](../modules/M09-sistemas-operacionais-endpoints.md#sys-c01--allowlisting-de-aplicações) | *Allowlisting* de aplicações | COND. | P3 |  |  |  |
| [SYS-C02](../modules/M09-sistemas-operacionais-endpoints.md#sys-c02--hardening-de-navegador-corporativo) | *Hardening* de navegador corporativo | COND. | P2, P3 |  |  |  |
| [SYS-C04](../modules/M09-sistemas-operacionais-endpoints.md#sys-c04--correção-a-quente-e-infraestrutura-imutável-completa) | Correção a quente e infraestrutura imutável completa | COND. | P3 |  |  |  |
| [SYS-C06](../modules/M09-sistemas-operacionais-endpoints.md#sys-c06--sistemas-legados-que-não-podem-ser-corrigidos) | Sistemas legados que não podem ser corrigidos | COND. | P1, P2, P3 |  |  |  |

## M10 — NET

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [NET-002](../modules/M10-redes-dns-tls-segmentacao.md#net-002--firewalls-com-default-deny-dono-e-revisão-periódica) | *Firewalls* com *default deny*, dono e revisão periódica | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-003](../modules/M10-redes-dns-tls-segmentacao.md#net-003--regras-temporárias-com-expiração-e-aprovação) | Regras temporárias com expiração e aprovação | OBRIG. | P2, P3 |  |  |  |
| [NET-004](../modules/M10-redes-dns-tls-segmentacao.md#net-004--controle-leste-oeste-e-microssegmentação) | Controle leste-oeste e microssegmentação | OBRIG. | P2, P3 |  |  |  |
| [NET-006](../modules/M10-redes-dns-tls-segmentacao.md#net-006--egress-restrito-para-servidores) | *Egress* restrito para servidores | OBRIG. | P2, P3 |  |  |  |
| [NET-007](../modules/M10-redes-dns-tls-segmentacao.md#net-007--interfaces-administrativas-não-expostas-à-internet) | Interfaces administrativas não expostas à internet | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-008](../modules/M10-redes-dns-tls-segmentacao.md#net-008--vpn-e-ztna-com-mfa-e-política-por-aplicação) | VPN e ZTNA com MFA e política por aplicação | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-009](../modules/M10-redes-dns-tls-segmentacao.md#net-009--waf-em-aplicações-web-expostas-sem-substituir-correção) | WAF em aplicações web expostas, sem substituir correção | OBRIG. | P2, P3 |  |  |  |
| [NET-010](../modules/M10-redes-dns-tls-segmentacao.md#net-010--mitigação-de-ddos-por-provedor-ou-cdn) | Mitigação de DDoS por provedor ou CDN | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-011](../modules/M10-redes-dns-tls-segmentacao.md#net-011--proteção-da-conta-do-registrador-e-dos-domínios) | Proteção da conta do registrador e dos domínios | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-012](../modules/M10-redes-dns-tls-segmentacao.md#net-012--caa-e-prevenção-de-dangling-dns-e-subdomain-takeover) | CAA e prevenção de *dangling* DNS e *subdomain takeover* | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-014](../modules/M10-redes-dns-tls-segmentacao.md#net-014--spf-dkim-e-dmarc-no-domínio) | SPF, DKIM e DMARC no domínio | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-015](../modules/M10-redes-dns-tls-segmentacao.md#net-015--trajetória-de-dmarc-até-preject) | Trajetória de DMARC até `p=reject` | OBRIG. | P2, P3 |  |  |  |
| [NET-016](../modules/M10-redes-dns-tls-segmentacao.md#net-016--tls-moderno-12-apenas-suítes-fortes-e-validação-de-certificado) | TLS moderno: 1.2+ apenas, suítes fortes e validação de certificado | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-017](../modules/M10-redes-dns-tls-segmentacao.md#net-017--ciclo-de-vida-de-certificados-automação-expiração-e-certificate-transparency) | Ciclo de vida de certificados: automação, expiração e Certificate Transparency | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-018](../modules/M10-redes-dns-tls-segmentacao.md#net-018--hardening-de-dispositivos-de-rede-e-plano-de-gestão-isolado) | *Hardening* de dispositivos de rede e plano de gestão isolado | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-019](../modules/M10-redes-dns-tls-segmentacao.md#net-019--redes-sem-fio-autenticação-forte-e-isolamento-de-convidados) | Redes sem fio: autenticação forte e isolamento de convidados | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-021](../modules/M10-redes-dns-tls-segmentacao.md#net-021--telemetria-de-rede-para-detecção) | Telemetria de rede para detecção | OBRIG. | P2, P3 |  |  |  |
| [NET-022](../modules/M10-redes-dns-tls-segmentacao.md#net-022--hsts-em-endpoints-web-servidos-por-https) | HSTS em endpoints web servidos por HTTPS | OBRIG. | P1, P2, P3 |  |  |  |
| [NET-C01](../modules/M10-redes-dns-tls-segmentacao.md#net-c01--includesubdomains-e-preload-de-hsts) | `includeSubDomains` e *preload* de HSTS | COND. | P1, P2, P3 |  |  |  |
| [NET-C02](../modules/M10-redes-dns-tls-segmentacao.md#net-c02--dnssec) | DNSSEC | COND. | P2, P3 |  |  |  |
| [NET-C03](../modules/M10-redes-dns-tls-segmentacao.md#net-c03--mta-sts-e-tls-rpt) | MTA-STS e TLS-RPT | COND. | P2, P3 |  |  |  |
| [NET-C04](../modules/M10-redes-dns-tls-segmentacao.md#net-c04--pki-privada-para-mtls-interno) | PKI privada para mTLS interno | COND. | P2, P3 |  |  |  |
| [NET-C05](../modules/M10-redes-dns-tls-segmentacao.md#net-c05--nac-e-autenticação-de-dispositivos-na-rede) | NAC e autenticação de dispositivos na rede | COND. | P3 |  |  |  |
| [NET-C06](../modules/M10-redes-dns-tls-segmentacao.md#net-c06--idsips-em-pontos-de-passagem) | IDS/IPS em pontos de passagem | COND. | P3 |  |  |  |

## M11 — CLD

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [CLD-002](../modules/M11-cloud-containers-kubernetes-iac.md#cld-002--proteção-da-conta-raiz-e-do-administrador-global-do-tenant) | Proteção da conta raiz e do administrador global do tenant | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-003](../modules/M11-cloud-containers-kubernetes-iac.md#cld-003--guardrails-preventivos-na-organização) | Guardrails preventivos na organização | OBRIG. | P2, P3 |  |  |  |
| [CLD-004](../modules/M11-cloud-containers-kubernetes-iac.md#cld-004--menor-privilégio-em-iam-de-cloud-sem-curingas-em-ações-e-recursos-sensíveis) | Menor privilégio em IAM de cloud sem curingas em ações e recursos sensíveis | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-005](../modules/M11-cloud-containers-kubernetes-iac.md#cld-005--boundaries-analisadores-de-acesso-e-prevenção-de-escalada-de-privilégio) | Boundaries, analisadores de acesso e prevenção de escalada de privilégio | OBRIG. | P2, P3 |  |  |  |
| [CLD-006](../modules/M11-cloud-containers-kubernetes-iac.md#cld-006--identidade-de-workload-e-federação-oidc-sem-credenciais-de-longa-duração) | Identidade de workload e federação OIDC sem credenciais de longa duração | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-007](../modules/M11-cloud-containers-kubernetes-iac.md#cld-007--proteção-do-serviço-de-metadados-de-instância) | Proteção do serviço de metadados de instância | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-009](../modules/M11-cloud-containers-kubernetes-iac.md#cld-009--sem-exposição-pública-não-intencional-e-criptografia-por-padrão) | Sem exposição pública não intencional e criptografia por padrão | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-011](../modules/M11-cloud-containers-kubernetes-iac.md#cld-011--construções-de-rede-em-cloud-grupos-de-segurança-private-endpoints-e-sub-redes) | Construções de rede em cloud: grupos de segurança, *private endpoints* e sub-redes | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-012](../modules/M11-cloud-containers-kubernetes-iac.md#cld-012--serverless-e-serviços-gerenciados-permissões-por-função-segredos-e-eventos-não-confiáveis) | *Serverless* e serviços gerenciados: permissões por função, segredos e eventos não confiáveis | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-013](../modules/M11-cloud-containers-kubernetes-iac.md#cld-013--imagens-de-container-mínimas-e-execução-sem-privilégios) | Imagens de container mínimas e execução sem privilégios | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-014](../modules/M11-cloud-containers-kubernetes-iac.md#cld-014--varredura-de-imagens-e-de-configuração-no-build-e-no-registry) | Varredura de imagens e de configuração no build e no registry | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-015](../modules/M11-cloud-containers-kubernetes-iac.md#cld-015--api-server-do-kubernetes-privado-e-autenticado) | API server do Kubernetes privado e autenticado | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-016](../modules/M11-cloud-containers-kubernetes-iac.md#cld-016--rbac-mínimo-e-tokens-de-service-account) | RBAC mínimo e tokens de *service account* | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-017](../modules/M11-cloud-containers-kubernetes-iac.md#cld-017--pod-security-standards-restricted-com-admission-control) | Pod Security Standards `restricted` com admission control | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-018](../modules/M11-cloud-containers-kubernetes-iac.md#cld-018--networkpolicy-com-default-deny) | NetworkPolicy com *default deny* | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-019](../modules/M11-cloud-containers-kubernetes-iac.md#cld-019--secrets-do-kubernetes-criptografados-em-repouso-e-segredos-externos) | *Secrets* do Kubernetes criptografados em repouso e segredos externos | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-020](../modules/M11-cloud-containers-kubernetes-iac.md#cld-020--proteção-do-etcd-e-audit-logging-do-kubernetes) | Proteção do etcd e *audit logging* do Kubernetes | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-021](../modules/M11-cloud-containers-kubernetes-iac.md#cld-021--versões-suportadas-e-hardening-de-nós-conforme-cis-kubernetes-benchmark) | Versões suportadas e *hardening* de nós conforme CIS Kubernetes Benchmark | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-023](../modules/M11-cloud-containers-kubernetes-iac.md#cld-023--state-de-iac-protegido) | *State* de IaC protegido | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-024](../modules/M11-cloud-containers-kubernetes-iac.md#cld-024--plan-revisado-e-aprovado-módulos-confiáveis-e-apply-controlado) | *Plan* revisado e aprovado, módulos confiáveis e *apply* controlado | OBRIG. | P1, P2, P3 |  |  |  |
| [CLD-C01](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c01--segurança-de-runtime-em-clusters-falco-ou-equivalente) | Segurança de *runtime* em clusters (Falco ou equivalente) | COND. | P2, P3 |  |  |  |
| [CLD-C02](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c02--multi-tenancy-em-clusters) | Multi-tenancy em clusters | COND. | P2, P3 |  |  |  |
| [CLD-C03](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c03--verificação-de-assinatura-de-imagens-na-admissão) | Verificação de assinatura de imagens na admissão | COND. | P2, P3 |  |  |  |
| [CLD-C05](../modules/M11-cloud-containers-kubernetes-iac.md#cld-c05--recursos-de-computação-efêmeros-e-imutáveis-sem-acesso-interativo) | Recursos de computação efêmeros e imutáveis, sem acesso interativo | COND. | P2, P3 |  |  |  |

## M12 — DSO

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DSO-003](../modules/M12-devsecops-cicd-repositorios.md#dso-003--proteção-de-branches-e-tags-sem-force-push-sem-exclusão-sem-push-direto) | Proteção de branches e tags: sem force-push, sem exclusão, sem push direto | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-007](../modules/M12-devsecops-cicd-repositorios.md#dso-007--pipeline-como-código-revisado-e-controle-de-fluxo-do-cicd) | Pipeline como código revisado e controle de fluxo do CI/CD | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-009](../modules/M12-devsecops-cicd-repositorios.md#dso-009--runners-efêmeros-isolados-e-nunca-auto-hospedados-em-repositórios-públicos) | Runners efêmeros, isolados e nunca auto-hospedados em repositórios públicos | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-010](../modules/M12-devsecops-cicd-repositorios.md#dso-010--tokens-do-pipeline-com-permissões-mínimas-e-oidc-para-cloud) | Tokens do pipeline com permissões mínimas e OIDC para cloud | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-012](../modules/M12-devsecops-cicd-repositorios.md#dso-012--segredos-de-ci-por-ambiente-indisponíveis-a-forks-e-com-higiene-de-credenciais) | Segredos de CI por ambiente, indisponíveis a forks e com higiene de credenciais | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-013](../modules/M12-devsecops-cicd-repositorios.md#dso-013--ambientes-protegidos-com-aprovadores-e-segregação-de-funções-para-produção) | Ambientes protegidos com aprovadores e segregação de funções para produção | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-014](../modules/M12-devsecops-cicd-repositorios.md#dso-014--registries-de-artefatos-e-imagens-acesso-mínimo-imutabilidade-e-retenção) | Registries de artefatos e imagens: acesso mínimo, imutabilidade e retenção | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-015](../modules/M12-devsecops-cicd-repositorios.md#dso-015--separação-de-credenciais-e-de-identidades-entre-dev-stage-e-prod) | Separação de credenciais e de identidades entre dev, stage e prod | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-018](../modules/M12-devsecops-cicd-repositorios.md#dso-018--trilha-de-auditoria-de-vcs-cicd-e-registry) | Trilha de auditoria de VCS, CI/CD e registry | OBRIG. | P1, P2, P3 |  |  |  |
| [DSO-019](../modules/M12-devsecops-cicd-repositorios.md#dso-019--integridade-do-artefato-promovido-construir-uma-vez-promover-o-mesmo-digest) | Integridade do artefato promovido: construir uma vez, promover o mesmo digest | OBRIG. | P2, P3 |  |  |  |
| [DSO-020](../modules/M12-devsecops-cicd-repositorios.md#dso-020--resposta-a-segredo-vazado-em-repositório-e-revogação-de-tokens-de-ci-com-autorização) | Resposta a segredo vazado em repositório e revogação de tokens de CI com autorização | OBRIG. | P1, P2, P3 |  |  |  |

## M13 — SCM

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [SCM-013](../modules/M13-cadeia-suprimentos-dependencias.md#scm-013--sbom-por-release-armazenado-e-consultável) | SBOM por release, armazenado e consultável | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-014](../modules/M13-cadeia-suprimentos-dependencias.md#scm-014--proveniência-de-build-slsa-com-nível-proporcional-ao-perfil) | Proveniência de build (SLSA) com nível proporcional ao perfil | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-015](../modules/M13-cadeia-suprimentos-dependencias.md#scm-015--assinatura-de-artefatos-e-verificação-antes-do-deploy) | Assinatura de artefatos e verificação antes do deploy | OBRIG. | P2, P3 |  |  |  |
| [SCM-016](../modules/M13-cadeia-suprimentos-dependencias.md#scm-016--imagens-base-confiáveis-mínimas-e-fixadas-por-digest) | Imagens base confiáveis, mínimas e fixadas por digest | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-018](../modules/M13-cadeia-suprimentos-dependencias.md#scm-018--resposta-a-componente-ou-pacote-comprometido) | Resposta a componente ou pacote comprometido | OBRIG. | P1, P2, P3 |  |  |  |
| [SCM-019](../modules/M13-cadeia-suprimentos-dependencias.md#scm-019--publicação-segura-em-registries-públicos-contas-tokens-e-proveniência) | Publicação segura em registries públicos (contas, tokens e proveniência) | OBRIG. | P2, P3 |  |  |  |
| [SCM-C03](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c03--builds-reproduzíveis) | Builds reproduzíveis | COND. | P3 |  |  |  |
| [SCM-C05](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c05--conformidade-de-licenças-oss) | Conformidade de licenças OSS | COND. | P2, P3 |  |  |  |
| [SCM-C07](../modules/M13-cadeia-suprimentos-dependencias.md#scm-c07--requisitos-de-fabricante-sob-o-eu-cyber-resilience-act) | Requisitos de fabricante sob o EU Cyber Resilience Act | COND. | P2, P3 |  |  |  |

## M14 — DET

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [DET-005](../modules/M14-logging-deteccao-resposta.md#det-005--integridade-e-imutabilidade-dos-logs) | Integridade e imutabilidade dos logs | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-014](../modules/M14-logging-deteccao-resposta.md#det-014--triagem-de-alertas-slas-e-plantão) | Triagem de alertas, SLAs e plantão | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-017](../modules/M14-logging-deteccao-resposta.md#det-017--plano-de-resposta-a-incidentes-e-papéis) | Plano de resposta a incidentes e papéis | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-019](../modules/M14-logging-deteccao-resposta.md#det-019--playbooks-por-cenário) | Playbooks por cenário | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-020](../modules/M14-logging-deteccao-resposta.md#det-020--preservação-de-evidências-e-cadeia-de-custódia) | Preservação de evidências e cadeia de custódia | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-021](../modules/M14-logging-deteccao-resposta.md#det-021--contenção-autorizada-e-papel-do-agente-de-ia) | Contenção autorizada e papel do agente de IA | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-022](../modules/M14-logging-deteccao-resposta.md#det-022--comunicação-e-notificação-de-incidentes) | Comunicação e notificação de incidentes | OBRIG. | P1, P2, P3 |  |  |  |
| [DET-C02](../modules/M14-logging-deteccao-resposta.md#det-c02--cobertura-24x7-por-equipe-interna-ou-mssp) | Cobertura 24x7 por equipe interna ou MSSP | COND. | P2, P3 |  |  |  |
| [DET-C04](../modules/M14-logging-deteccao-resposta.md#det-c04--capacidade-forense-pré-autorizada) | Capacidade forense pré-autorizada | COND. | P2, P3 |  |  |  |
| [DET-C05](../modules/M14-logging-deteccao-resposta.md#det-c05--automação-de-resposta-soar) | Automação de resposta (SOAR) | COND. | P2, P3 |  |  |  |

## M15 — RES

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [RES-006](../modules/M15-backup-continuidade-resiliencia.md#res-006--isolamento-do-acesso-aos-backups) | Isolamento do acesso aos backups | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-010](../modules/M15-backup-continuidade-resiliencia.md#res-010--validação-da-recuperação-integridade-e-varredura) | Validação da recuperação (integridade e varredura) | OBRIG. | P2, P3 |  |  |  |
| [RES-011](../modules/M15-backup-continuidade-resiliencia.md#res-011--resiliência-a-ransomware-e-recuperação-em-ambiente-limpo) | Resiliência a ransomware e recuperação em ambiente limpo | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-012](../modules/M15-backup-continuidade-resiliencia.md#res-012--planos-de-dr-e-runbooks) | Planos de DR e runbooks | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-013](../modules/M15-backup-continuidade-resiliencia.md#res-013--failover-de-região-ou-site) | Failover de região ou site | OBRIG. | P3 |  |  |  |
| [RES-021](../modules/M15-backup-continuidade-resiliencia.md#res-021--coordenação-da-recuperação-com-a-resposta-a-incidentes) | Coordenação da recuperação com a resposta a incidentes | OBRIG. | P1, P2, P3 |  |  |  |
| [RES-C05](../modules/M15-backup-continuidade-resiliencia.md#res-c05--imutabilidade-em-modo-de-conformidade) | Imutabilidade em modo de conformidade | COND. | P3 |  |  |  |

## M17 — TPR

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [TPR-009](../modules/M17-terceiros-fornecedores.md#tpr-009--acesso-de-fornecedores-nominal-com-mfa-temporário-e-monitorado) | Acesso de fornecedores: nominal, com MFA, temporário e monitorado | OBRIG. | P1, P2, P3 |  |  |  |
| [TPR-014](../modules/M17-terceiros-fornecedores.md#tpr-014--offboarding-do-fornecedor-revogação-e-exclusão-comprovada) | Offboarding do fornecedor: revogação e exclusão comprovada | OBRIG. | P1, P2, P3 |  |  |  |

## M18 — AIS

| ID | Requisito | Nível | Perfis | Estado | Evidência | Observações |
|---|---|---|---|---|---|---|
| [AIS-007](../modules/M18-ia-llm-agentes.md#ais-007--aprovação-humana-para-ações-consequentes) | Aprovação humana para ações consequentes | OBRIG. | P1, P2, P3 |  |  |  |
| [AIS-023](../modules/M18-ia-llm-agentes.md#ais-023--monitoramento-de-abuso-e-playbook-de-incidente-de-ia) | Monitoramento de abuso e playbook de incidente de IA | OBRIG. | P2, P3 |  |  |  |
