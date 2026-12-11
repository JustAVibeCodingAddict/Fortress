# M10 — Redes, DNS, TLS, segmentação e perímetro

| Campo | Valor |
|---|---|
| ID | M10 |
| Código de requisitos | NET |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Cloud & Infrastructure Security |
| Autor | Subagente Cloud & Infrastructure Security — instância Plataforma e Rede (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Segmentação, firewalls, WAF, DDoS, DNS, autenticação de e-mail, TLS e certificados, VPN/ZTNA, dispositivos de rede, redes sem fio, controle de saída e superfície de ataque externa. |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), M02, M03, M04, M06, M07, M09, M11, M14, M20 |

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

Este módulo define como segmentar redes, controlar tráfego de entrada e saída, proteger nomes (DNS) e e-mail, configurar TLS e o ciclo de vida de certificados, e reduzir a superfície de ataque externa, de modo que o comprometimento de um componente não se propague livremente e que a identidade do domínio não possa ser sequestrada.

**Cobre:** zonas (internet, DMZ, aplicação, dados, gestão); controle leste-oeste e microssegmentação; *firewalls* com política *default deny*; regras temporárias; paridade IPv6; controle de saída (*egress*); WAF; mitigação de DDoS; DNS (registrador, CAA, *subdomain takeover*, DNSSEC, DNS protetivo); SPF, DKIM, DMARC, MTA-STS/TLS-RPT; TLS, HSTS e certificados (ACME, expiração, Certificate Transparency, PKI privada); VPN/ZTNA; *hardening* de dispositivos de rede; NAC; redes sem fio; telemetria de rede; gestão da superfície de ataque externa.

**Não cobre (módulo dono):**
- Princípios de Zero Trust, fronteiras de confiança e revisão de arquitetura: M02. Autenticação, MFA e SSO de usuários: M03.
- Segurança de APIs, *gateways*, CORS e *rate limiting* de aplicação: M06; cabeçalhos HTTP de segurança (exceto HSTS) e código de aplicação: M05.
- Política de criptografia, algoritmos e custódia de chaves privadas (KMS/HSM): M07.
- *Hardening* de SO, SSH/RDP e *firewall* de host: M09. Rede em nuvem (VPC/VNet, *security groups*, Kubernetes *network policies*) como IaC: M11, aplicando aqui os princípios.
- Coleta de *logs*, SIEM, regras de detecção e resposta a incidentes: M14 (aqui apenas a geração de telemetria de rede).
- Programa de varredura contínua de vulnerabilidades: M20.

**Sistemas abrangidos:** redes locais e *datacenters*, redes em nuvem, perímetro e acesso remoto, domínios e zonas DNS, serviços de e-mail do domínio, endpoints TLS públicos e internos, redes sem fio.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Movimento lateral (ATT&CK: Lateral Movement, Remote Services) | Servidor web comprometido alcança o banco e a rede de gestão | Escalada para dados e controle de infraestrutura | NET-001, NET-002, NET-004 |
| Exposição de serviço e de interface administrativa (ATT&CK: Exploit Public-Facing Application) | Painel de gestão ou banco acessível da internet | Acesso inicial, vazamento | NET-002, NET-007, NET-020 |
| Exfiltração e comando e controle por saída livre (ATT&CK: Exfiltration, Command and Control) | Servidor comprometido contata destino arbitrário | Vazamento, controle remoto | NET-006, NET-013, NET-021 |
| Sequestro de domínio ou de subdomínio (*subdomain takeover*) | Registro CNAME apontando para recurso de nuvem já excluído; conta do registrador sem MFA | Desvio do site, emissão de certificado, *phishing* | NET-011, NET-012 |
| Falsificação de e-mail do domínio (*spoofing*, BEC) | Mensagem com remetente do domínio da empresa | Fraude, *phishing*, dano à marca | NET-014, NET-015, NET-C03 |
| Interceptação ou rebaixamento de TLS | Cliente aceita TLS 1.0 ou certificado inválido | Exposição de tráfego | NET-016, NET-C01 |
| Certificado expirado ou emitido indevidamente | Certificado vencido derruba o serviço; CA emite certificado para domínio da empresa sem autorização | Indisponibilidade; personificação | NET-017 |
| Negação de serviço volumétrica ou de aplicação (DDoS) | Inundação de requisições HTTP ou UDP | Indisponibilidade | NET-009, NET-010 |
| Acesso remoto fraco e dispositivo de rede comprometido | VPN sem MFA, roteador com firmware vulnerável e credencial padrão | Acesso à rede interna | NET-008, NET-018 |
| Rede sem fio mal isolada | Convidado alcança a rede corporativa; PSK compartilhada | Acesso lateral | NET-019, NET-C05 |
| Ponto cego por paridade IPv6 ausente | Regras só em IPv4; IPv6 aberto | Bypass do *firewall* | NET-005 |

## 3. Critérios de aplicabilidade

**Aplica-se** a qualquer sistema com rede, domínio, endpoint TLS ou e-mail do domínio, inclusive o de projeto 100% em nuvem (aplicar os princípios às construções do provedor).

**`NOT_APPLICABLE` aceitável (com justificativa verificável):** (a) NET-019 quando não há rede sem fio sob gestão do projeto (ex.: operação 100% remota, sem escritório); (b) NET-008 quando não há acesso remoto à rede privada (tudo é SaaS/público autenticado); (c) NET-C03 quando o domínio não envia nem recebe e-mail (neste caso exige-se SPF `-all` e DMARC `p=reject` para impedir *spoofing*); (d) NET-C04 sem mTLS interno. Domínios que não enviam e-mail ainda recebem NET-014.

**Profundidade por perfil:**

| Perfil | Profundidade |
|---|---|
| `P1` | Duas zonas lógicas (público e privado) com *default deny* de entrada, MFA em todo acesso administrativo, bloqueio de registrador e MFA, TLS 1.2+ com certificados automatizados, SPF/DKIM/DMARC, CDN/provedor com proteção DDoS padrão. Inventário em planilha. |
| `P2` | Zonas explícitas e *default deny* leste-oeste, regras com dono e expiração, egress allowlist em servidores, WAF, DMARC em trajetória até `p=reject`, monitoramento de CT e de *dangling* DNS, EASM periódica. |
| `P3` | Microssegmentação por identidade ou carga, PKI privada para mTLS, NAC, DNSSEC onde cabível, monitoramento contínuo de superfície externa, revisão independente de regras, DDoS com plano de resposta testado. |

## 4. Requisitos obrigatórios

#### NET-001 — Zonas de rede definidas e fluxos entre zonas documentados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo ambiente (local, nuvem ou híbrido); em `P1` bastam duas zonas lógicas (exposta e privada).
- **Requisito:** Definir zonas para internet, DMZ/borda, aplicação, dados e gestão (consolidar zonas só em `P1`, nunca juntar dados com internet), documentar em diagrama os fluxos permitidos entre zonas (origem, destino, porta, protocolo, finalidade e dono) e proibir acesso direto da internet às zonas de aplicação interna, dados e gestão.
- **Verificação:** ACT-1: inspecionar diagrama, matriz de fluxos e regras reais e comparar com a matriz; ACT-2 (com autorização, rede própria): consultar tabelas de roteamento e regras (somente leitura).
- **Evidência:** Diagrama de zonas e matriz de fluxos (E1); export de regras que a corrobora (E2).
- **PASS:** Zonas definidas e toda regra entre zonas corresponde a um fluxo documentado.
- **FAIL:** Regra sem fluxo documentado ou rota direta da internet para dados ou gestão. PARTIAL quando a matriz existe mas está desatualizada.
- **Gates:** G1, G4, G7
- **Referências:** NIST SP 800-207; NIST SP 800-53 Rev. 5 (SC-7); CIS Controls v8.1 (12); NIST CSF 2.0 (PR.IR)

#### NET-002 — *Firewalls* com *default deny*, dono e revisão periódica
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo *firewall* de rede, *security group*, NSG, ACL de nuvem e regra de borda.
- **Requisito:** Configurar política padrão de negar entrada e entre zonas, exigir que cada regra permita apenas origens, destinos e portas específicos (proibido `any/any` e `0.0.0.0/0` em portas de gestão, banco e *cache*), registrar dono, finalidade e data de criação em cada regra e revisar o conjunto ao menos semestralmente (trimestralmente em `P3`), removendo regras sem tráfego ou sem dono.
- **Verificação:** ACT-1: exportar regras, procurar `any` e `0.0.0.0/0`, regras sem dono e data da última revisão; ACT-2 (com autorização): consultar contadores de uso das regras.
- **Evidência:** Export de regras redigido (E2); ata da última revisão (E1).
- **PASS:** *Default deny* ativo, nenhuma regra ampla sem EXC, todas com dono e revisão em dia.
- **FAIL:** Porta de gestão, banco ou *cache* aberta a `0.0.0.0/0` (Crítico quando alcançável). PARTIAL quando faltam donos ou a revisão está vencida.
- **Gates:** G1, G4, G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (SC-7, CM-7); CIS Controls v8.1 (4, 12); CIS Benchmarks (firewalls)

#### NET-003 — Regras temporárias com expiração e aprovação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Qualquer abertura excepcional de acesso (depuração, parceiro, migração, suporte de fornecedor).
- **Requisito:** Registrar toda regra temporária em T07 com aprovador, motivo, escopo mínimo e data de expiração ≤ 30 dias, implementar a expiração de forma automática (TTL na regra, *pipeline* de remoção) e listar mensalmente as regras temporárias vencidas, que devem ser removidas em ≤ 2 dias úteis.
- **Verificação:** ACT-1: inspecionar tags/campos de expiração e o relatório de vencidas; ACT-2: listar regras com marcador temporário e sem expiração.
- **Evidência:** Relatório de regras temporárias e expirações (E2); T07 por amostra (E1).
- **PASS:** Toda regra temporária tem expiração automática e nenhuma vencida permanece.
- **FAIL:** Regra temporária sem expiração ou vencida há mais de 2 dias úteis. PARTIAL quando a expiração é manual.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (CM-3, SC-7); CIS Controls v8.1 (12)

#### NET-004 — Controle leste-oeste e microssegmentação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Ambientes com mais de uma camada (aplicação, dados, gestão), incluindo nuvem; `P3` exige microssegmentação por carga ou identidade.
- **Requisito:** Aplicar *default deny* também entre hosts e serviços da mesma zona e entre zonas internas, permitindo apenas fluxos da matriz de NET-001 (por *security group* por função, *network policy*, *firewall* distribuído ou ZTNA), e impedir que estações de usuários alcancem diretamente a camada de dados e a gestão; `P3` usa regras baseadas em identidade ou rótulo de carga em vez de IPs fixos.
- **Verificação:** ACT-1: inspecionar regras entre camadas e políticas de rede; ACT-3 (com T12, em homologação): a partir de um host de uma camada tentar alcançar um serviço de outra camada fora da matriz e confirmar o bloqueio, e depois um fluxo permitido para confirmar o acesso.
- **Evidência:** Export de regras leste-oeste (E2); registro dos testes negativo e positivo (E3).
- **PASS:** Fluxos fora da matriz são bloqueados e os permitidos funcionam.
- **FAIL:** Livre trânsito dentro da zona, ou acesso direto de estação a banco ou gestão. PARTIAL quando o bloqueio existe só entre algumas camadas.
- **Gates:** G1, G4, G5, G6
- **Referências:** NIST SP 800-207; NIST SP 800-53 Rev. 5 (SC-7(5)); CISA Zero Trust Maturity Model v2.0 (Networks); CIS Controls v8.1 (12)

#### NET-005 — Paridade de controles entre IPv4 e IPv6
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer rede ou serviço com IPv6 habilitado, inclusive endereços atribuídos automaticamente pelo provedor.
- **Requisito:** Aplicar as mesmas regras de *firewall*, listas de acesso, WAF e monitoramento a IPv4 e IPv6, ou desabilitar o IPv6 explicitamente onde não for gerido; incluir registros AAAA nas verificações de exposição de NET-020.
- **Verificação:** ACT-1: comparar o conjunto de regras IPv4 e IPv6; ACT-2 (com autorização, ativos próprios): resolver AAAA e verificar se as mesmas portas respondem.
- **Evidência:** Export de regras por família de endereço (E2); resultado comparativo de portas (E2).
- **PASS:** Regras equivalentes ou IPv6 desabilitado onde não gerido; portas idênticas por família.
- **FAIL:** Serviço acessível por IPv6 sem a regra equivalente. PARTIAL quando a regra existe sem monitoramento.
- **Gates:** G1, G4, G7
- **Referências:** NIST SP 800-53 Rev. 5 (SC-7); CIS Benchmarks (firewalls e SO); NIST SP 500-267 (IPv6)

#### NET-006 — *Egress* restrito para servidores
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Servidores e cargas de produção; estações em `P3`.
- **Requisito:** Negar saída por padrão em servidores de produção e permitir apenas destinos e portas justificados (repositórios de pacote, serviços de identidade, APIs de terceiros), por *allowlist* de FQDN/IP via proxy, NAT com filtro ou *firewall* de saída, registrando as conexões negadas e as permitidas para destinos novos; tráfego DNS passa pelo resolvedor interno de NET-013.
- **Verificação:** ACT-1: inspecionar regras de saída e proxy; ACT-3 (com T12, em homologação): tentar conexão de um servidor a destino externo não listado e confirmar o bloqueio e o *log*.
- **Evidência:** Regras de saída (E2); registro do teste negativo e do evento (E3).
- **PASS:** Saída de servidores restrita à *allowlist* e destino não listado bloqueado.
- **FAIL:** Servidor de produção com saída irrestrita para a internet. PARTIAL quando há filtro por porta mas não por destino.
- **Gates:** G4, G5, G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (SC-7(5)); CIS Controls v8.1 (12, 13); MITRE ATT&CK (Exfiltration over C2 Channel)

#### NET-007 — Interfaces administrativas não expostas à internet
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Painéis, consoles, bancos, filas, *dashboards* (Kubernetes, Grafana, Jenkins), SSH, RDP, gestão de *firewall* e de nuvem.
- **Requisito:** Manter toda interface administrativa e de dados acessível apenas por rede privada, VPN/ZTNA com MFA ou bastion com sessão registrada, nunca por IP público direto, e verificar periodicamente a ausência de portas administrativas conhecidas nos endereços públicos.
- **Verificação:** ACT-1: inspecionar regras de borda e listas de endpoints; ACT-2 (com autorização, apenas ativos próprios): consultar uma lista fixa de portas administrativas nos IPs públicos próprios, com poucas requisições.
- **Evidência:** Relatório de exposição externa com data (E2); regras de borda (E2).
- **PASS:** Nenhuma interface administrativa ou de dados acessível da internet.
- **FAIL:** Interface administrativa acessível publicamente (Crítico se sem MFA ou com versão vulnerável). PARTIAL quando acessível só de IP allowlisted mas sem MFA.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (AC-17, SC-7); CIS Controls v8.1 (4, 12); OWASP Top 10:2025 (Security Misconfiguration)

#### NET-008 — VPN e ZTNA com MFA e política por aplicação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer acesso remoto à rede privada ou a aplicações internas; MFA resistente a *phishing* em `P3` e para contas administrativas em `P2`.
- **Requisito:** Exigir MFA na autenticação (resistente a *phishing* para administradores em `P2`/`P3`, ver M03), conceder acesso por aplicação ou segmento (não rede inteira) em ZTNA ou VPN com perfis por grupo, verificar a postura do dispositivo (M09) em `P2`/`P3`, desabilitar *split tunnel* quando exigir inspeção de saída, manter o *gateway* em versão corrigida e registrar autenticações e sessões.
- **Verificação:** ACT-1: inspecionar política de acesso, método de MFA, perfis e versão do *gateway*; ACT-3 (com T12, em homologação): autenticar com conta de teste só com senha e confirmar recusa; com dispositivo não conforme e confirmar bloqueio.
- **Evidência:** Export de política e versão (E2); registro dos testes negativos (E3 em `P2`/`P3`).
- **PASS:** MFA obrigatório, acesso por perfil e teste negativo recusado.
- **FAIL:** Acesso sem MFA, ou perfil que concede rede inteira a todos. PARTIAL quando o acesso é por grupo mas sem verificação de postura em `P2`/`P3`.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-207; CISA Zero Trust Maturity Model v2.0; NIST SP 800-53 Rev. 5 (AC-17); CIS Controls v8.1 (6, 12)

#### NET-009 — WAF em aplicações web expostas, sem substituir correção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Aplicações web e APIs expostas à internet em `P2`/`P3`; em `P1`, recomenda-se se o provedor oferecer sem custo relevante.
- **Requisito:** Colocar WAF (CDN, provedor de nuvem ou *appliance*) na frente de toda aplicação web/API pública com regras gerenciadas atualizadas, modo de bloqueio após período de observação, restrição da origem para aceitar tráfego apenas do WAF/CDN (lista de IPs ou autenticação de origem) e tratamento de falso positivo por regra específica, e registrar que o WAF é camada adicional: vulnerabilidade confirmada continua com prazo de `core/risco-excecoes.md`.
- **Verificação:** ACT-1: inspecionar política, modo (bloqueio ou detecção) e restrição de origem; ACT-3 (com T12, em homologação): enviar requisição de teste inofensiva que a regra gerenciada deva bloquear e confirmar o bloqueio e o *log*, e tentar acessar a origem diretamente, confirmando a recusa.
- **Evidência:** Configuração do WAF e da origem (E2); registro dos testes (E3).
- **PASS:** WAF em bloqueio, origem acessível só pelo WAF e teste de bloqueio confirmado.
- **FAIL:** Aplicação pública sem WAF, ou origem acessível diretamente sem EXC. PARTIAL quando o WAF está só em modo de detecção após o prazo de observação.
- **Gates:** G5, G6, G7
- **Referências:** OWASP Top 10:2025; OWASP Cheat Sheet Series; NIST SP 800-53 Rev. 5 (SC-7); OWASP API Security Top 10 2023

#### NET-010 — Mitigação de DDoS por provedor ou CDN
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Serviços públicos cuja indisponibilidade tenha impacto; em `P1`, a proteção padrão do provedor/CDN atende.
- **Requisito:** Usar proteção de DDoS de provedor ou CDN com capacidade para ataque volumétrico e de camada 7, ocultar IPs de origem (NET-009), definir limites e alertas de tráfego, documentar contatos e procedimento de acionamento do provedor e, em `P2`/`P3`, revisar o plano a cada 12 meses; testes de estresse **nunca** são executados em produção nem contra a rede do provedor sem autorização contratual dele.
- **Verificação:** ACT-1: inspecionar contrato/habilitação, limites, alertas e plano; ACT-1: revisar o registro do último acionamento ou exercício de mesa.
- **Evidência:** Habilitação do serviço e alertas (E2); plano de resposta e registro de exercício (E1).
- **PASS:** Proteção ativa, origem protegida e plano revisado.
- **FAIL:** Serviço crítico sem proteção de DDoS, ou origem exposta que permite contornar a proteção. PARTIAL quando o plano de resposta não existe.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (SC-5); CIS Controls v8.1 (12); NIST CSF 2.0 (PR.IR)

#### NET-011 — Proteção da conta do registrador e dos domínios
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo domínio da organização, inclusive os de reserva e de marca.
- **Requisito:** Habilitar MFA (resistente a *phishing* em `P2`/`P3`) na conta do registrador e do provedor de DNS, restringir a poucas contas nominais com papéis mínimos, ativar o bloqueio de registrador (*registrar lock*/*client transfer prohibited*) e, em `P3`, o bloqueio de registro (*registry lock*), manter contatos e e-mail de recuperação sob controle corporativo, renovação automática com alerta ≥ 60 dias antes do vencimento e inventário de todos os domínios com dono.
- **Verificação:** ACT-1: inspecionar configuração de MFA, papéis, estados de bloqueio (consulta RDAP/`whois` de leitura) e datas de vencimento.
- **Evidência:** Captura redigida de configurações da conta e do estado do domínio (E2); inventário de domínios (E1).
- **PASS:** MFA ativo, bloqueio de registrador ativo e renovação com alerta.
- **FAIL:** Conta do registrador sem MFA (Alto/Crítico), domínio sem bloqueio de transferência, ou vencimento sem alerta. PARTIAL quando o bloqueio está ativo mas o e-mail de recuperação é pessoal.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (SC-20, SC-22); ICANN (transferência de domínios); CIS Controls v8.1 (3, 6)

#### NET-012 — CAA e prevenção de *dangling* DNS e *subdomain takeover*
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todas as zonas DNS públicas da organização.
- **Requisito:** Publicar registros CAA que limitem as CAs autorizadas a emitir certificados (com `iodef` quando possível), listar periodicamente (semanal em `P2`/`P3`, mensal em `P1`) todos os registros CNAME, A, AAAA e NS e verificar se os alvos ainda existem e pertencem à organização, remover registros apontando para recursos excluídos ou não reivindicados antes de desprovisionar o recurso e incluir a remoção de DNS no procedimento de desligamento de serviços.
- **Verificação:** ACT-1: exportar a zona e comparar com o inventário de recursos; ACT-2 (com autorização, domínios próprios): resolver cada alvo e identificar NXDOMAIN ou respostas de *takeover* conhecidas, e consultar CAA com `dig`.
- **Evidência:** Export da zona e relatório de verificação com data (E2); consulta CAA (E2).
- **PASS:** CAA publicado, nenhum registro pendente e processo de desligamento inclui DNS.
- **FAIL:** Registro apontando para recurso sem dono (Alto, Crítico se permitir emitir certificado ou servir conteúdo no domínio principal). PARTIAL quando não há CAA ou a verificação não é periódica.
- **Gates:** G1, G6, G7
- **Referências:** RFC 8659 (CAA); OWASP Cheat Sheet Series; NIST SP 800-53 Rev. 5 (SC-20); MITRE ATT&CK (Acquire Infrastructure: Domains)

#### NET-013 — DNS protetivo interno e proteção do resolvedor
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Redes corporativas e ambientes de servidores com resolvedores próprios ou do provedor.
- **Requisito:** Usar resolvedores recursivos controlados (não abertos à internet), com filtragem de domínios maliciosos conhecidos (DNS protetivo), registro de consultas para M14, bloqueio de DNS de saída direto (porta 53/853) por *firewall* exceto para os resolvedores corporativos, e DoH de terceiros só quando autorizado, além de separar DNS interno e público (*split horizon*) sem vazar nomes internos.
- **Verificação:** ACT-1: inspecionar a configuração dos resolvedores e as regras de saída; ACT-3 (com T12, em homologação): resolver um domínio de teste bloqueado e confirmar o bloqueio, e tentar consulta DNS direta a resolvedor externo e confirmar a recusa.
- **Evidência:** Configuração e política de filtragem (E2); registro dos testes (E3).
- **PASS:** Resolvedores restritos e DNS externo direto bloqueado.
- **FAIL:** Resolvedor aberto à internet, ou saída DNS livre sem EXC. PARTIAL quando há filtragem sem registro de consultas.
- **Gates:** G4, G5, G7
- **Referências:** NIST SP 800-81 Rev. 3 (Secure DNS); CIS Controls v8.1 (9); NIST SP 800-53 Rev. 5 (SC-20, SC-21)

#### NET-014 — SPF, DKIM e DMARC no domínio
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todos os domínios, inclusive os que não enviam e-mail (publicar SPF `v=spf1 -all` e DMARC de rejeição).
- **Requisito:** Publicar SPF listando apenas remetentes autorizados com `-all` (ou `~all` durante a migração, com data de troca), assinar mensagens com DKIM com chaves de ≥ 2048 bits (≥ 1024 em domínios legados com plano de troca) e rotação anual, publicar DMARC com `rua` para relatórios e alinhamento SPF/DKIM, e manter o limite de 10 consultas DNS do SPF.
- **Verificação:** ACT-1: consultar registros TXT (SPF, DKIM, DMARC) com `dig` e inspecionar relatórios agregados; ACT-2 (com autorização): enviar mensagem de teste a caixa própria e verificar os cabeçalhos de autenticação.
- **Evidência:** Registros e relatório de `checkdmarc` redigido (E2); cabeçalhos de autenticação da mensagem de teste (E2).
- **PASS:** SPF, DKIM e DMARC publicados e alinhados no teste.
- **FAIL:** Ausência de qualquer dos três, ou SPF com `+all`/`?all`. PARTIAL quando falta DKIM em algum remetente legítimo.
- **Gates:** G1, G6, G7
- **Referências:** RFC 7208 (SPF); RFC 6376 (DKIM); RFC 7489 (DMARC); M3AAWG (práticas de autenticação)

#### NET-015 — Trajetória de DMARC até `p=reject`
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Domínios que enviam e-mail; em `P1`, recomenda-se.
- **Requisito:** Conduzir a política DMARC por etapas (`p=none` com relatórios; `p=quarantine` com `pct` crescente; `p=reject`) com critério de promoção de cada etapa (todas as fontes legítimas identificadas, falhas de alinhamento ≤ 1% por 30 dias) e meta de `p=reject` em ≤ 180 dias (`P3`: ≤ 120 dias) após o `p=none`, aplicar `sp=reject` aos subdomínios e domínios sem e-mail desde o início; nenhuma elevação de política sem análise dos relatórios agregados.
- **Verificação:** ACT-1: inspecionar o registro DMARC atual, o histórico de mudanças e os relatórios agregados; ACT-1: comparar a data de início com as metas.
- **Evidência:** Registro DMARC e plano de trajetória (E2/E1); relatório agregado com taxa de alinhamento (E2).
- **PASS:** Política em `p=reject` com alinhamento sustentado ou em etapa dentro do cronograma registrado.
- **FAIL:** `p=none` além do cronograma sem EXC, ou elevação feita sem análise de relatórios. PARTIAL quando está em `quarantine` dentro do prazo.
- **Gates:** G1, G6, G7
- **Referências:** RFC 7489 (DMARC); NIST SP 800-177 Rev. 1 (e-mail); M3AAWG

#### NET-016 — TLS moderno: 1.2+ apenas, suítes fortes e validação de certificado
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo endpoint TLS público ou interno e todo cliente que valide servidores.
- **Requisito:** Aceitar apenas TLS 1.2 e superior (TLS 1.3 preferido e obrigatório em `P3` para endpoints novos), desabilitar SSLv3, TLS 1.0/1.1, compressão, renegociação insegura, *cipher suites* nulas, de exportação, RC4, 3DES e CBC com SHA-1 quando houver alternativa, usar troca de chaves efêmera (ECDHE/DHE) com AEAD (AES-GCM/ChaCha20-Poly1305), chaves RSA ≥ 2048 ou ECDSA P-256 e proibir clientes de desabilitar a validação de certificado; a política de algoritmos e a preparação pós-quântica pertencem a M07.
- **Verificação:** ACT-2 (com autorização, endpoints próprios): `testssl.sh` ou `sslyze` contra os endpoints, com poucas requisições; ACT-1: inspecionar perfis de TLS em LB/CDN e busca por `verify=False`/`InsecureSkipVerify` no código de clientes.
- **Evidência:** Saída de varredura TLS com data (E2).
- **PASS:** Somente TLS 1.2+ com suítes fortes e nenhum cliente com validação desabilitada.
- **FAIL:** Protocolo ou suíte proibidos habilitados em endpoint público, ou certificado inválido aceito. PARTIAL quando só endpoints internos estão fora do perfil, com plano.
- **Gates:** G4, G5, G6, G7
- **Referências:** NIST SP 800-52 Rev. 2; RFC 8446 (TLS 1.3); Mozilla Server Side TLS (perfis); OWASP Cheat Sheet Series (Transport Layer Security)

#### NET-017 — Ciclo de vida de certificados: automação, expiração e Certificate Transparency
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo certificado público e interno de propriedade da organização.
- **Requisito:** Automatizar emissão e renovação (ACME ou equivalente do provedor), manter inventário de certificados com dono e data de expiração, alertar com ≥ 30 e ≥ 7 dias de antecedência (≥ 14 em certificados manuais), proteger chaves privadas conforme M07 (sem repositório, sem e-mail), revogar e substituir certificado comprometido em ≤ 24 h, e monitorar Certificate Transparency (CT) para os domínios próprios, investigando qualquer certificado não esperado em ≤ 2 dias úteis.
- **Verificação:** ACT-1: inspecionar inventário, regras de renovação e alertas; ACT-2 (com autorização): consultar expiração dos endpoints próprios e os registros de CT dos domínios próprios (consulta pública, somente leitura).
- **Evidência:** Inventário de certificados (E2); alertas configurados (E2); relatório de CT com data (E2).
- **PASS:** Renovação automática ou alertas ativos, nenhum vencido e CT monitorado.
- **FAIL:** Certificado expirado em produção, ou emitido sem autorização e não investigado. PARTIAL quando há inventário mas sem alertas ou sem monitoramento de CT.
- **Gates:** G6, G7
- **Referências:** RFC 8555 (ACME); RFC 9162 (Certificate Transparency 2.0); NIST SP 800-52 Rev. 2; CA/Browser Forum Baseline Requirements

#### NET-018 — *Hardening* de dispositivos de rede e plano de gestão isolado
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Roteadores, *switches*, *firewalls*, controladores sem fio, balanceadores, VPN *gateways* e equipamentos virtuais.
- **Requisito:** Isolar o plano de gestão em rede ou VRF dedicados, acessível só por bastion/PAW (M04) com MFA e contas nominais, desabilitar Telnet, HTTP, SNMPv1/v2c (usar SNMPv3), serviços não usados e credenciais padrão, manter *firmware* em versão com suporte e corrigida (prazos de `core/risco-excecoes.md`, equipamentos em fim de vida conforme M09), fazer *backup* cifrado e versionado da configuração a cada mudança e enviar *logs* a M14.
- **Verificação:** ACT-1: inspecionar configuração, versões e política de acesso; ACT-2 (com autorização): validar versão e serviços ativos por consulta somente leitura; ACT-1: confirmar o último *backup* de configuração e uma restauração de teste em laboratório.
- **Evidência:** Configuração redigida e versões (E2); registro do *backup* e do teste de restauração (E2).
- **PASS:** Gestão isolada, protocolos inseguros desativados, *firmware* suportado e *backup* verificado.
- **FAIL:** Interface de gestão exposta, protocolo inseguro ativo ou credencial padrão (Crítico se exposto). PARTIAL quando falta *backup* de configuração testado.
- **Gates:** G4, G6, G7
- **Referências:** CIS Benchmarks (dispositivos de rede); NIST SP 800-53 Rev. 5 (CM-6, AC-17); NIST SP 800-40 Rev. 4; CISA (orientação de segurança de dispositivos de rede)

#### NET-019 — Redes sem fio: autenticação forte e isolamento de convidados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Redes Wi-Fi sob gestão do projeto (escritório, filiais, ambientes de produção); NAC completo é condicional (NET-C05).
- **Requisito:** Usar WPA3 (WPA3-Enterprise com 802.1X e certificados ou EAP-TLS em `P2`/`P3`; WPA3-Personal com senha forte e rotacionada em `P1`) e proibir WEP/WPA/WPA2-TKIP, isolar a rede de convidados (VLAN própria, isolamento de clientes, acesso só à internet, sem rota para zonas internas), separar a rede de dispositivos IoT (M09) e desabilitar WPS e gestão pelo ar.
- **Verificação:** ACT-1: inspecionar SSIDs, métodos de segurança e VLANs; ACT-3 (com T12, em ambiente próprio): conectar um dispositivo à rede de convidados e confirmar que não alcança recursos internos.
- **Evidência:** Configuração do controlador e mapeamento de VLANs (E2); registro do teste de isolamento (E3 em `P2`/`P3`).
- **PASS:** Métodos fortes em todos os SSIDs e convidados sem acesso interno.
- **FAIL:** SSID com WEP/WPA/WPA2-TKIP, ou convidado com acesso à rede interna. PARTIAL quando WPA2-Enterprise está em transição para WPA3 com plano.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-153; NIST SP 800-97; CIS Controls v8.1 (12); Wi-Fi Alliance (WPA3)

#### NET-020 — Gestão da superfície de ataque externa
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações com ativos expostos à internet; em `P1`, uma verificação trimestral manual atende (NET-007).
- **Requisito:** Manter inventário contínuo de domínios, subdomínios, IPs, portas e serviços expostos (EASM ou verificação periódica) com dono e finalidade, comparar com o inventário de ativos (T02), tratar ativo desconhecido ou serviço não previsto como achado e executar a verificação apenas contra ativos próprios autorizados: ACT-2 para consultas leves de configuração e ACT-3 com T12 para varredura ativa (janela, taxa limitada e critérios de parada), nunca contra terceiros nem com técnicas de negação de serviço.
- **Verificação:** ACT-1: inspecionar o inventário externo, o relatório de EASM e os achados; ACT-3 (com T12, preferir fora do horário de pico) executar varredura ativa de portas apenas nos intervalos próprios autorizados e comparar com o inventário.
- **Evidência:** Relatório de superfície externa com data e escopo (E2); T12 aprovado (E1).
- **PASS:** Superfície inventariada, sem ativo desconhecido sem tratamento e varredura dentro do escopo autorizado.
- **FAIL:** Ativo exposto desconhecido sem dono, ou verificação feita fora do escopo (violação de processo). PARTIAL quando a verificação não é periódica.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-115; CIS Controls v8.1 (1, 12); NIST SP 800-53 Rev. 5 (CA-7, RA-5)

#### NET-021 — Telemetria de rede para detecção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Ambientes com zonas e acesso externo; a detecção, os alertas e a retenção pertencem a M14.
- **Requisito:** Habilitar e enviar a M14 *flow logs* (VPC/NSG/NetFlow), *logs* de *firewall* (permitido e negado para fluxos sensíveis), *logs* de DNS, de WAF e de VPN/ZTNA, com sincronização de tempo (M09) e retenção definida em M14; em `P3`, adicionar captura ou IDS/IPS nos pontos de passagem entre zonas conforme NET-C06.
- **Verificação:** ACT-1: inspecionar a habilitação das fontes e o recebimento no destino; ACT-2: gerar tráfego de teste inofensivo permitido e negado e confirmar os eventos correspondentes.
- **Evidência:** Configuração das fontes (E2); registro de recebimento do evento de teste (E3).
- **PASS:** Todas as fontes exigidas ativas e eventos de teste recebidos.
- **FAIL:** Fonte exigida desabilitada, ou sem destino. PARTIAL quando só parte das zonas gera telemetria.
- **Gates:** G5, G6, G7
- **Referências:** NIST SP 800-92; NIST SP 800-53 Rev. 5 (AU-2, SI-4); CIS Controls v8.1 (8, 13)

