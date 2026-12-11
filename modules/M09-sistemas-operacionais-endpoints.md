# M09 — Sistemas operacionais, endpoints, hardening e patching

| Campo | Valor |
|---|---|
| ID | M09 |
| Código de requisitos | SYS |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Cloud & Infrastructure Security |
| Autor | Subagente Cloud & Infrastructure Security — instância Plataforma e Rede (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Hardening, configuração, patching, proteção de endpoint, criptografia de disco, acesso remoto ao SO, virtualização e IoT/embarcados em servidores, estações, dispositivos móveis e hipervisores. |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), M04, M07, M10, M11, M14, M19, M20 |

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

Este módulo define como endurecer, configurar, atualizar e proteger sistemas operacionais e dispositivos finais (Linux, Windows, macOS, dispositivos móveis gerenciados), hipervisores e dispositivos IoT/embarcados, de modo que um host comprometido ou mal configurado não seja o caminho mais curto até dados e identidades.

**Cobre:** baselines de hardening (CIS Benchmarks, DISA STIGs); gestão de configuração e *drift*; imagens douradas e infraestrutura imutável; *patching* de SO, *firmware*, BIOS/UEFI e software em fim de vida; EDR/antimalware; *allowlisting* de aplicações; remoção de administrador local; *firewall* de host; criptografia de disco; *secure boot*/TPM; MDM e BYOD; mídia removível; *hardening* de navegador; sincronização de tempo; SSH e RDP; serviços mínimos; hipervisores; IoT/embarcados.

**Não cobre (módulo dono):**
- Política de criptografia, algoritmos, KMS e custódia de chaves, incluindo escrow de chaves de disco: M07.
- Contas privilegiadas, PAM, *tiering* de diretório e PAW: M04. Autenticação e MFA de usuários: M03.
- Programa de varredura contínua de vulnerabilidades e verificação de correções: M20 (aqui só se exige que os resultados alimentem o *patching*).
- Infraestrutura de *logs*, SIEM, regras de detecção e resposta a incidentes: M14 (aqui só o agente de coleta no host).
- Rede, DNS, TLS e segmentação: M10. Containers e Kubernetes (nós gerenciados, imagens de container): M11. Segurança física e descarte de equipamentos: M19.
- OT/ICS em profundidade: fora do escopo; usar ISA/IEC 62443 e NIST SP 800-82 Rev. 3 como base e tratar com especialista do domínio.

**Sistemas abrangidos:** servidores físicos e virtuais, estações de trabalho, notebooks, dispositivos móveis corporativos e BYOD, hipervisores, appliances, dispositivos IoT/embarcados e imagens de VM usadas em nuvem.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Exploração de vulnerabilidade sem correção (ATT&CK: Exploit Public-Facing Application, Exploitation for Privilege Escalation) | Servidor exposto sem o *patch* de uma falha presente no CISA KEV | Execução remota, ponto de apoio na rede | SYS-004, SYS-005, SYS-006 |
| Configuração insegura ou padrão | Serviço legado habilitado, SMBv1, senha padrão em dispositivo | Movimento lateral, acesso inicial | SYS-001, SYS-002, SYS-011, SYS-017 |
| *Malware* e *ransomware* (ATT&CK: Data Encrypted for Impact) | Execução de binário não autorizado em estação | Indisponibilidade, perda de dados | SYS-007, SYS-008, SYS-014 |
| Abuso de privilégio local (ATT&CK: Valid Accounts) | Senha de administrador local igual em todas as máquinas | Movimento lateral em larga escala | SYS-009 |
| Perda ou roubo de dispositivo | Notebook sem criptografia de disco | Exposição de dados e credenciais em cache | SYS-010, SYS-012 |
| Acesso remoto exposto (ATT&CK: Remote Services) | RDP ou SSH com senha aberto à internet | Força bruta, comprometimento direto | SYS-013, SYS-C03 |
| Adulteração de *boot* e *firmware* | *Bootkit* ou *firmware* malicioso | Persistência abaixo do SO | SYS-006, SYS-012 |
| *Drift* e alteração não rastreada | Alteração manual em produção que desfaz o baseline | Perda de garantia de configuração | SYS-002, SYS-003 |
| Comprometimento via hipervisor ou dispositivo embarcado | Interface de gestão do hipervisor na rede de usuários; câmera com credencial padrão | Comprometimento de todas as VMs; ponto de pivô | SYS-016, SYS-017 |
| Falta de telemetria e de relógio confiável | Hosts sem agente ou com hora divergente | Incidente sem rastreabilidade | SYS-015 |

## 3. Critérios de aplicabilidade

**Aplica-se** a qualquer projeto que possua ou administre sistemas operacionais, estações ou dispositivos, inclusive VMs em nuvem (o cliente responde pelo SO convidado) e BYOD que acesse dados corporativos.

**`NOT_APPLICABLE` aceitável (com justificativa verificável):** (a) projeto 100% SaaS/PaaS/*serverless* sem SO sob gestão do projeto, desde que a lista de ativos comprove isso e as estações dos administradores estejam cobertas por outro escopo registrado; (b) ausência de hipervisor próprio (SYS-016); (c) ausência de dispositivos IoT/embarcados no inventário (SYS-017). Estações de quem administra o ambiente nunca são `NOT_APPLICABLE` sem registro do escopo que as cobre.

**Profundidade por perfil:**

| Perfil | Profundidade |
|---|---|
| `P1` | Poucos hosts: baseline do fornecedor ou CIS Nível 1 aplicado por gestão de configuração simples, atualizações automáticas com reinício agendado, antimalware nativo ativo, criptografia de disco, sem administrador local permanente, SSH por chave. Inventário em planilha. |
| `P2` | Baseline CIS Nível 1 (ou equivalente) com medição de *drift* contínua, imagens douradas, anéis de teste de *patch*, EDR com gestão central, MDM para dispositivos que acessam dados corporativos, LAPS ou equivalente. |
| `P3` | CIS Nível 2/STIG conforme o caso, *allowlisting* de aplicações (SYS-C01), infraestrutura imutável, atestação de integridade de boot, gestão de *firmware*, EDR com resposta 24x7 (M14), revisão independente de exceções de baseline. |

## 4. Requisitos obrigatórios

#### SYS-001 — Baseline de hardening documentado e aplicado por classe de sistema
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo SO sob gestão do projeto (Linux, Windows, macOS, appliances com SO acessível).
- **Requisito:** Definir, para cada classe de sistema (servidor Linux, servidor Windows, estação Windows, estação macOS, hipervisor), um baseline versionado derivado de CIS Benchmark ou DISA STIG (Nível 1 em `P1`/`P2`; Nível 2 ou STIG em `P3` quando o impacto operacional for aceito), registrar cada desvio como exceção justificada e aplicar o baseline na criação do sistema.
- **Verificação:** ACT-1: inspecionar o documento de baseline, a lista de desvios e a versão do benchmark; ACT-2 (com autorização do proprietário): executar ferramenta de avaliação em modo somente leitura em amostra de hosts de cada classe.
- **Evidência:** Baseline versionado com desvios justificados (E1); relatório da ferramenta de avaliação, redigido (E2).
- **PASS:** Toda classe tem baseline; amostra mostra conformidade integral ou desvios com exceção registrada.
- **FAIL:** Classe sem baseline, ou desvio sem justificativa. PARTIAL quando o baseline existe mas não é medido.
- **Gates:** G4, G7
- **Referências:** CIS Benchmarks; DISA STIGs; CIS Controls v8.1 (4); NIST SP 800-53 Rev. 5 (CM-6)

#### SYS-002 — Gestão de configuração como código e detecção de *drift*
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo SO gerenciado; em `P1` com poucos hosts, um *script* versionado ou política de MDM satisfaz o requisito.
- **Requisito:** Aplicar a configuração dos hosts por ferramenta declarativa versionada (Ansible, DSC, GPO, Intune, Puppet, Chef ou equivalente), proibir alteração manual persistente em produção e medir *drift* contra o baseline com frequência mínima semanal (`P2`/`P3`) ou mensal (`P1`); *drift* em controle do baseline gera correção automática ou item de remediação com prazo de `core/risco-excecoes.md`.
- **Verificação:** ACT-1: inspecionar o repositório de configuração, o histórico de execuções e o relatório de *drift*; ACT-4 (host de desenvolvimento/teste) ou ACT-3 com T12 (host de homologação): alterar de forma reversível um parâmetro e confirmar a detecção; nunca em produção.
- **Evidência:** Repositório e histórico de execução (E2); relatório de *drift* com data (E2); registro do teste de detecção (E3 em `P2`/`P3`).
- **PASS:** Configuração aplicada por código, *drift* medido na frequência exigida e tratado.
- **FAIL:** Alterações manuais sem registro, ou nenhuma medição de *drift*. PARTIAL quando a medição cobre parte dos hosts.
- **Gates:** G4, G7
- **Referências:** CIS Controls v8.1 (4); NIST SP 800-53 Rev. 5 (CM-2, CM-3, CM-6); NIST SP 800-128

#### SYS-003 — Imagens douradas e reconstrução em vez de reparo
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Frotas de servidores, VMs e estações com mais de cerca de dez sistemas da mesma classe, ou qualquer produção em `P3`.
- **Requisito:** Construir imagens base a partir de fonte confiável por *pipeline* automatizado (Packer, Image Builder ou equivalente), já com o baseline de SYS-001 e sem segredos embutidos, reconstruir as imagens ao menos mensalmente e a cada correção Crítica, registrar identidade (*hash* ou versão) da imagem implantada e, para servidores de aplicação, preferir substituição por reimplantação a *patch* manual no lugar.
- **Verificação:** ACT-1: inspecionar o *pipeline* de imagens, a data da última reconstrução e o inventário de versões de imagem em uso; ACT-2: verificar por amostra que hosts em execução correspondem a uma imagem vigente.
- **Evidência:** Definição do *pipeline* e histórico de *builds* (E2); relatório de versões de imagem em uso (E2).
- **PASS:** Imagem reconstruída no prazo e hosts de produção derivados de imagem vigente, sem segredos.
- **FAIL:** Imagem com mais de 60 dias sem reconstrução, imagem entre 30 e 60 dias sem reconstrução agendada, segredo embutido ou hosts de origem desconhecida. PARTIAL quando a imagem tem entre 30 e 60 dias com reconstrução agendada, ou só parte da frota usa imagem (o prazo da política da organização prevalece se for menor).
- **Gates:** G4, G6, G7
- **Referências:** CIS Controls v8.1 (4); NIST SP 800-53 Rev. 5 (CM-2); NIST SP 800-190

#### SYS-004 — Programa de *patching* com prazos por severidade e anéis de teste
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo SO, hipervisor, *firmware* e software de endpoint sob gestão do projeto.
- **Requisito:** Manter processo de *patching* com responsável, inventário de ativos como base e prazos de contenção/mitigação e de correção por severidade conforme a tabela de `core/risco-excecoes.md` §6 (não repetida aqui; contados da confirmação do achado). Em `P2`/`P3`, distribuir por anéis (teste, piloto, produção em ondas) com critério de promoção e de parada; em `P1`, atualização automática com reinício agendado cumpre o requisito. A atualização automática é uma configuração aprovada uma vez (T07, mudança padrão) e executada pelo sistema; não constitui aprovação permanente para o agente (DEC-035).
- **Verificação:** ACT-1: inspecionar política, calendário de janelas, relatório de conformidade de *patch* e *tickets* de itens fora do prazo; ACT-2 (com autorização): consultar a versão e a data de atualização de uma amostra de hosts.
- **Evidência:** Relatório de conformidade de *patch* por severidade e idade (E2); registros de anéis e promoção (E2); lista de vencidos com EXC ou plano (E1).
- **PASS:** Nenhum item vencido sem exceção aprovada e o processo cobre 100% dos hosts inventariados.
- **FAIL:** Item vencido sem EXC, host sem cobertura de gestão de *patch*. PARTIAL quando o processo existe mas há hosts fora do alcance.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-40 Rev. 4; CIS Controls v8.1 (7); CISA KEV; NIST SP 800-53 Rev. 5 (SI-2)

#### SYS-005 — Resposta de emergência para vulnerabilidades exploradas (CISA KEV)
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer software de SO ou endpoint presente no inventário que conste no catálogo CISA KEV ou tenha exploração ativa confirmada.
- **Requisito:** Cruzar o inventário com o catálogo CISA KEV ao menos semanalmente (diariamente em `P3`) e tratar correspondência em ativo exposto como no mínimo severidade Alto quanto ao prazo (`core/risco-excecoes.md` §6: mitigação em ≤ 7 dias e correção em ≤ 30 dias, ou o prazo de severidade maior se a pontuação o exigir) e aplicar contenção imediata (isolamento, desativação do serviço ou regra de bloqueio) quando o prazo de mitigação não puder ser cumprido; a execução do *patch* em produção segue ACT-6 com T07 e T08. Em emergência aplica-se o caminho de `core/autorizacao-mudancas.md` §8 (ordem do comandante do incidente ou do aprovador emergencial designado, registrada como T13, e T07 retroativo no prazo do core); não existe rito pré-aprovado permanente.
- **Verificação:** ACT-1: inspecionar o cruzamento KEV x inventário e o histórico das últimas três entradas aplicáveis com datas de detecção e correção.
- **Evidência:** Relatório de cruzamento com data (E2); linha do tempo de tratamento por CVE (E2).
- **PASS:** Cruzamento na periodicidade e itens expostos tratados no prazo, ou contidos e com EXC.
- **FAIL:** Ausência de cruzamento, ou item KEV exposto sem tratamento no prazo. PARTIAL quando o cruzamento ocorre mas sem prazo medido.
- **Gates:** G6, G7
- **Referências:** CISA KEV; CISA BOD 26-04 (substitui a BOD 22-01); NIST SP 800-40 Rev. 4; FIRST EPSS

#### SYS-006 — *Firmware*, BIOS/UEFI e software em fim de vida
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo ativo com *firmware* atualizável e todo SO ou software com data de fim de suporte conhecida.
- **Requisito:** Registrar no inventário versão de *firmware*/BIOS/UEFI e data de fim de suporte de cada SO e produto; incluir atualizações de *firmware* assinadas pelo fabricante no processo de SYS-004; substituir ou migrar o ativo em fim de vida antes do término do suporte e, se isso não for possível, isolá-lo em segmento dedicado (M10) com acesso mínimo, proteção compensatória e EXC com prazo máximo conforme `core/risco-excecoes.md`.
- **Verificação:** ACT-1: inspecionar o inventário, o relatório de fim de vida e as exceções; ACT-2 (com autorização): consultar versões de *firmware* por amostra.
- **Evidência:** Inventário com campos de versão e fim de suporte (E2); lista de ativos EoL com destino (E1); regras de isolamento (E2).
- **PASS:** Nenhum ativo em fim de vida em rede de produção sem isolamento e EXC vigente; *firmware* com plano de atualização.
- **FAIL:** SO sem suporte em rede geral ou exposto à internet. PARTIAL quando isolado, mas sem EXC ou sem plano de saída.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-40 Rev. 4; NIST SP 800-193; CIS Controls v8.1 (2, 7); NIST SP 800-53 Rev. 5 (SA-22)

#### SYS-007 — EDR/antimalware ativo, gerenciado e protegido contra desativação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Estações e servidores com suporte a agente; para sistemas sem suporte (appliances), registrar a limitação e o controle compensatório.
- **Requisito:** Instalar proteção de endpoint (antimalware nativo em `P1`; EDR com gestão central em `P2`/`P3`) com atualização automática de assinaturas e engine, proteção contra adulteração habilitada, exclusões de varredura registradas com justificativa e dono, alertas encaminhados ao destino definido em M14 e cobertura de 100% dos hosts do inventário com suporte a agente, ou EXC para cada exceção (a meta operacional de cobertura ≥ 95% é apenas indicador de gestão, não critério de PASS).
- **Verificação:** ACT-1: inspecionar console, política de proteção contra adulteração, lista de exclusões e cobertura; ACT-3 (com T12, em host de teste): gerar o arquivo de teste inofensivo EICAR e confirmar detecção e alerta.
- **Evidência:** Relatório de cobertura e política (E2); registro do teste EICAR e do alerta recebido (E3 em `P2`/`P3`).
- **PASS:** 100% dos hosts com agente ou EXC vigente, proteção contra adulteração ativa e alerta confirmado no teste.
- **FAIL:** Host sem agente e sem EXC, proteção contra adulteração desativada, ou exclusão ampla sem dono (ex.: unidade inteira). PARTIAL quando todo host sem agente tem EXC vigente mas sem plano de saída, ou a proteção contra adulteração cobre só parte dos hosts.
- **Gates:** G6, G7
- **Referências:** CIS Controls v8.1 (10); NIST SP 800-53 Rev. 5 (SI-3); NIST CSF 2.0 (DE.CM)

#### SYS-008 — Execução de código restrita no endpoint
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Estações e servidores; o *allowlisting* completo é condicional (SYS-C01).
- **Requisito:** Aplicar controles de redução de superfície de execução: bloqueio de macros de Office vindas da internet, desativação de execução automática de mídia, restrição de interpretadores de *script* (PowerShell em modo restrito ou registrado, WSH desativado quando não usado), proteção contra exploração do SO (DEP/ASLR e equivalentes, Gatekeeper no macOS, SELinux/AppArmor em modo *enforcing* em Linux quando suportado) e bloqueio de execução em diretórios graváveis por usuário em servidores; exigir bloqueio de tela por inatividade em estações e móveis em ≤ 15 minutos (valor de referência: CIS Benchmarks e PCI DSS 8.2.8 quando aplicável; a política da organização pode fixar valor menor e deve declará-lo); em `P2`/`P3`, habilitar proteção LSA (RunAsPPL) e Credential Guard em estações e servidores Windows compatíveis e restringir NTLM (ameaça de *credential dumping*, M04).
- **Verificação:** ACT-1: inspecionar GPO/perfil MDM/política equivalente (incluindo o tempo de bloqueio de tela) e o estado de SELinux/AppArmor; ACT-2 (consulta com credencial, autorização escrita do responsável): consultar o estado em amostra de hosts (`getenforce`, `Get-MpPreference`, `spctl --status`).
- **Evidência:** Exports de política e saídas de consulta redigidas (E2).
- **PASS:** Controles habilitados na amostra e desvios com justificativa.
- **FAIL:** SELinux/AppArmor desativado sem justificativa, macros da internet permitidas, ou bloqueio de tela ausente ou acima do limite da política (referência 15 minutos) sem EXC. PARTIAL quando só parte das classes tem os controles.
- **Gates:** G4, G7
- **Referências:** CIS Benchmarks; DISA STIGs; CIS Controls v8.1 (2, 10); NIST SP 800-53 Rev. 5 (CM-7)

#### SYS-009 — Sem administrador local permanente e senha local única por host
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Estações e servidores com contas locais; governança das contas privilegiadas em M04.
- **Requisito:** Remover usuários comuns do grupo de administradores locais (elevação sob demanda e registrada), randomizar a senha da conta de administrador local de cada host com Windows LAPS (ou equivalente em Linux/macOS) com rotação ≤ 30 dias e leitura restrita e auditada, e desabilitar `root` interativo e contas padrão não usadas.
- **Verificação:** ACT-1: inspecionar GPO/política LAPS, membros do grupo de administradores locais por amostra e permissões de leitura das senhas; ACT-2 (consulta com credencial, com autorização): confirmar por metadados (política LAPS aplicada, data de última rotação e de expiração por host, auditoria de leitura de senhas) que cada host rotaciona a própria senha, sem ler nem exibir valores de senha.
- **Evidência:** Export da política LAPS e lista de membros do grupo (E2); metadados de rotação por host e auditoria de leitura, sem valores de segredo (E2).
- **PASS:** Nenhum usuário comum com administração local permanente e senha de administrador local única e rotacionada.
- **FAIL:** Senha de administrador local compartilhada, ou usuários comuns como administradores. PARTIAL quando LAPS cobre apenas parte dos hosts.
- **Gates:** G6, G7
- **Referências:** CIS Controls v8.1 (5, 6); NIST SP 800-53 Rev. 5 (AC-6); Microsoft Windows LAPS

#### SYS-010 — Criptografia de disco em notebooks, estações e servidores com dados sensíveis
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo notebook e dispositivo móvel; estações fixas e servidores físicos conforme classificação (M07); em nuvem, volumes criptografados são tratados em M11/M07.
- **Requisito:** Habilitar criptografia de disco completo (BitLocker, FileVault, LUKS ou equivalente) com chave protegida por TPM quando disponível, depositar a chave de recuperação em local controlado pela organização (custódia em M07) e verificar o estado de criptografia como critério de conformidade do dispositivo para acesso a dados corporativos.
- **Verificação:** ACT-1: inspecionar relatório de MDM/gestão com estado de criptografia e destino das chaves de recuperação; ACT-2 (com autorização): consultar estado por amostra (`manage-bde -status`, `fdesetup status`, `lsblk -f`).
- **Evidência:** Relatório de conformidade de criptografia (E2); comprovação do depósito de chaves de recuperação, sem exibir os valores (E2).
- **PASS:** 100% dos notebooks e dispositivos móveis criptografados com chave custodiada.
- **FAIL:** Notebook sem criptografia, ou chave de recuperação apenas com o usuário. PARTIAL quando o relatório não cobre todos os dispositivos.
- **Gates:** G6, G7
- **Referências:** CIS Controls v8.1 (3); NIST SP 800-111; NIST SP 800-53 Rev. 5 (SC-28)

#### SYS-011 — Firewall de host, serviços mínimos e superfície reduzida
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo SO.
- **Requisito:** Habilitar o *firewall* de host (Windows Defender Firewall, `nftables`/`firewalld`/`ufw`, PF) com política de entrada *default deny* e exceções por serviço e origem, desativar serviços, protocolos legados (SMBv1, Telnet, FTP, NTLMv1) e pacotes não usados, e manter por host a lista de portas em escuta justificadas.
- **Verificação:** ACT-1: inspecionar regras do *firewall* de host e lista de serviços habilitados; ACT-2 (com autorização, host próprio): listar portas em escuta (`ss -tlnp`, `Get-NetTCPConnection`) e comparar com a lista justificada.
- **Evidência:** Export de regras e lista de portas em escuta, redigida (E2).
- **PASS:** *Firewall* ativo com *default deny* e sem portas ou protocolos legados fora da lista justificada.
- **FAIL:** *Firewall* desativado, ou protocolo legado habilitado sem EXC. PARTIAL quando há *default deny* mas com regras amplas (ex.: `any/any`).
- **Gates:** G4, G6, G7
- **Referências:** CIS Controls v8.1 (4); NIST SP 800-53 Rev. 5 (CM-7, SC-7); CIS Benchmarks

#### SYS-012 — *Secure boot*, TPM e proteção de integridade de inicialização
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Hardware e VMs com suporte a UEFI/TPM; hardware sem suporte vai para plano de substituição (SYS-006).
- **Requisito:** Habilitar UEFI *secure boot* e TPM 2.0 (vTPM em VMs quando disponível), proteger a configuração de BIOS/UEFI com senha ou política do fabricante, desabilitar inicialização por mídia externa em estações quando não necessária e, em `P3`, coletar atestação de integridade de boot (ex.: medições TPM) para o *score* de conformidade do dispositivo; manter atualizadas as bases de *Secure Boot* (DB/DBX/KEK) conforme o fabricante e o SO, incluindo as revogações de gerenciadores de *boot* vulneráveis (ex.: CVE-2023-24932/BlackLotus), e inventariar os dispositivos sem as CAs vigentes de *Secure Boot* (as CAs Microsoft de 2011 expiram em 2026; confirmar datas e procedimento com o fabricante e o SO), com plano junto ao OEM.
- **Verificação:** ACT-1: inspecionar relatório de MDM/inventário com estado de *secure boot*/TPM; ACT-2 (com autorização): consultar estado local (`Confirm-SecureBootUEFI`, `mokutil --sb-state`).
- **Evidência:** Relatório de estado de *secure boot*/TPM, versão da DBX e situação das CAs por dispositivo (E2).
- **PASS:** Dispositivos compatíveis com *secure boot* e TPM ativos, versão da DBX aplicada registrada e dispositivos sem as CAs vigentes listados com plano; incompatíveis listados com plano.
- **FAIL:** *Secure boot* desativado em dispositivo compatível sem justificativa. PARTIAL quando não há inventário do estado.
- **Gates:** G4, G6, G7
- **Referências:** NIST SP 800-193; CIS Benchmarks; UEFI Forum (Secure Boot); NIST SP 800-147

#### SYS-013 — SSH e RDP: sem exposição pública e com autenticação forte
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com acesso remoto interativo; o certificado SSH é condicional (SYS-C03).
- **Requisito:** Em SSH, desabilitar login de `root` e autenticação por senha, exigir chaves (Ed25519 ou equivalente) com passphrase ou chaves em *hardware*, restringir usuários e origens permitidos e remover chaves de ex-membros; nunca expor RDP (3389) nem SSH de gestão diretamente à internet: o acesso remoto passa por ZTNA, VPN com MFA ou bastion com sessão registrada (M10, M04), e RDP usa NLA e MFA (nível de MFA conforme M03 IAM-004).
- **Verificação:** ACT-1: inspecionar `sshd_config` efetivo (`sshd -T`), política de RDP e regras de borda; ACT-2: consultar regras de borda e o atributo de IP público dos hosts (somente leitura, com autorização); ACT-3 (com T12, apenas alvos inventariados, poucas tentativas): conexão de prova às portas 3389 e 22 a partir de origem externa autorizada e, em homologação, tentativa de autenticação com senha, confirmando a recusa.
- **Evidência:** Saída de `sshd -T` redigida (E2); consulta de regras de borda (E2); registro dos testes de conexão externa e de senha negada (E3 em `P2`/`P3`).
- **PASS:** Sem senha nem `root` em SSH, nenhuma porta de gestão aberta à internet, acesso por canal protegido.
- **FAIL:** RDP ou SSH com senha exposto à internet (severidade pontuada pelo método do core; ver §9). PARTIAL quando há restrição por IP mas sem MFA ou sem registro.
- **Gates:** G4, G6, G7
- **Referências:** CIS Benchmarks; NIST SP 800-53 Rev. 5 (AC-17); NIST SP 800-207; CIS Controls v8.1 (4, 12)

#### SYS-014 — Mídia removível e BYOD sob controle
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Estações e dispositivos móveis; o BYOD aplica-se apenas se dispositivos pessoais acessarem dados corporativos.
- **Requisito:** Desabilitar execução automática e restringir mídia removível de armazenamento (bloqueio ou somente leitura por padrão, exceção por perfil com varredura); permitir BYOD somente com MDM ou proteção de aplicativo (separação de dados corporativos, PIN, criptografia, apagamento seletivo, bloqueio de dispositivo com *root*/*jailbreak*) ou, sem isso, acesso só por navegador sem *download*, e registrar os dispositivos autorizados.
- **Verificação:** ACT-1: inspecionar política de mídia removível, política de conformidade de dispositivo e lista de dispositivos registrados; ACT-3 (com T12, em dispositivo de teste): conectar mídia de teste e confirmar o bloqueio, e tentar acessar dado corporativo com dispositivo não conforme e confirmar a recusa.
- **Evidência:** Políticas exportadas (E2); registro dos testes positivo e negativo (E3 em `P2`/`P3`).
- **PASS:** Mídia restrita e dispositivo não conforme sem acesso a dados corporativos.
- **FAIL:** Mídia livre em servidores ou BYOD sem controle acessando dados corporativos. PARTIAL quando há política sem aplicação técnica.
- **Gates:** G6, G7
- **Referências:** CIS Controls v8.1 (4, 10); NIST SP 800-124 Rev. 2; NIST SP 800-53 Rev. 5 (MP-7, AC-19)

#### SYS-015 — Agente de *log* e sincronização de tempo
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo SO sob gestão; a infraestrutura de coleta, retenção e detecção é de M14.
- **Requisito:** Instalar e manter em cada host o agente ou *forwarder* que envie eventos de segurança do SO (autenticação, elevação, mudança de conta, serviço, EDR) ao destino de M14, e sincronizar o relógio com ao menos quatro fontes de tempo independentes (NTP/chrony/w32time) ou o serviço de tempo do provedor de nuvem, usando NTS (RFC 8915) quando suportado, com alerta para deriva superior a 5 segundos.
- **Verificação:** ACT-1: inspecionar a lista de hosts com agente e a configuração de tempo; ACT-2: verificar deriva por amostra (`chronyc tracking`, `w32tm /query /status`) e confirmar chegada de um evento de teste no destino.
- **Evidência:** Relatório de cobertura do agente (E2); saída de tempo redigida (E2).
- **PASS:** Hosts do inventário com agente ativo, deriva abaixo do limite e evento de teste recebido.
- **FAIL:** Host sem agente e sem EXC, ou deriva acima de 5 segundos sem alerta. PARTIAL quando a cobertura de agente é parcial.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-92; CIS Controls v8.1 (8); NIST SP 800-53 Rev. 5 (AU-8)

#### SYS-016 — Hardening e isolamento de hipervisores e plataforma de virtualização
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Ambientes com hipervisor próprio (VMware ESXi, Hyper-V, KVM/Proxmox, Xen); em nuvem pública, a camada do provedor é responsabilidade dele.
- **Requisito:** Isolar a rede de gestão do hipervisor e do *vCenter*/gerenciador em segmento dedicado acessível só por bastion ou PAW (M10, M04), aplicar baseline do fabricante/CIS ao host, manter *patching* (SYS-004) e *firmware* em dia, desativar serviços de gestão não usados (SSH/Shell local fora de janelas), usar MFA e contas nominais no gerenciador, criptografar *snapshots*/discos de VMs sensíveis e proteger o *backup* da plataforma contra *ransomware* (M15).
- **Verificação:** ACT-1: inspecionar regras de rede da gestão, baseline, versão e contas administrativas; ACT-2: consultar regras de rede da gestão; ACT-3 (com T12): conexão de prova a partir de uma estação comum, confirmando que a interface de gestão não responde.
- **Evidência:** Diagrama e regras de rede de gestão (E2); relatório de versão e baseline (E2); teste negativo de acesso (E3).
- **PASS:** Gestão isolada, MFA ativo, plataforma na versão suportada e corrigida.
- **FAIL:** Gestão acessível da rede de usuários ou da internet, ou versão sem suporte. PARTIAL quando o isolamento existe sem MFA.
- **Gates:** G4, G6, G7
- **Referências:** CIS Benchmarks (hipervisores); DISA STIGs; NIST SP 800-125; NIST SP 800-125A Rev. 1

#### SYS-017 — IoT e embarcados: inventário, credenciais, *firmware* e isolamento
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Qualquer dispositivo conectado que não seja computador ou servidor convencional (câmeras, impressoras, roteadores, sensores, painéis, TVs corporativas); OT/ICS em profundidade está fora do escopo.
- **Requisito:** Manter inventário de cada dispositivo (fabricante, modelo, versão de *firmware*, local, dono, fim de suporte), trocar credenciais padrão no provisionamento, desabilitar interfaces e serviços não usados (UPnP, Telnet, administração pela internet), aceitar apenas *firmware* assinado e atualizável (preferir produtos com atualização assinada, *secure boot* e canal de correção ativo; registrar dispositivo sem isso como risco com plano de substituição), e isolar em VLAN/segmento próprio sem acesso à rede corporativa nem saída irrestrita (M10).
- **Verificação:** ACT-1: inspecionar inventário, política de provisionamento, regras de segmento e exports de DHCP/ARP fornecidos pelo responsável; ACT-3 (com T12, apenas segmentos inventariados, taxa limitada): *scan* ou descoberta ativa do segmento para comparar com o inventário e, em homologação, tentar acessar a interface com credencial padrão e confirmar a recusa.
- **Evidência:** Inventário de dispositivos (E2); regras de isolamento (E2); registro do teste de credencial padrão (E3 em `P2`/`P3`).
- **PASS:** Todo dispositivo inventariado, sem credencial padrão, *firmware* atualizável ou plano de saída e segmento isolado.
- **FAIL:** Dispositivo não inventariado, credencial padrão ativa, ou administração exposta à internet (severidade pontuada pelo método do core; ver §9). PARTIAL quando há isolamento mas *firmware* sem política.
- **Gates:** G1, G6, G7
- **Referências:** NIST IR 8259 (série); ETSI EN 303 645; NIST SP 800-82 Rev. 3 (referência para OT); ISA/IEC 62443

#### SYS-018 — MDM e conformidade de dispositivos finais
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Organizações com estações ou móveis que acessem dados corporativos; em `P1`, as proteções de SYS-007/009/010 aplicadas por gestão mínima cobrem o requisito.
- **Requisito:** Inscrever notebooks e dispositivos móveis corporativos em MDM/UEM (Intune, Jamf, Workspace ONE, Google Endpoint ou equivalente), com política de conformidade que verifique criptografia, versão mínima de SO, *firewall*, EDR ativo e bloqueio de tela por inatividade (limite de SYS-008); dispositivo não conforme perde acesso condicional a dados corporativos após prazo de graça ≤ 24 h (≤ 72 h para correções de SO) e a capacidade de apagamento remoto está testada.
- **Verificação:** ACT-1: inspecionar políticas de conformidade, acesso condicional e relatório de inscrição; ACT-3 (com T12, em dispositivo de teste): marcar o dispositivo como não conforme e confirmar bloqueio de acesso e a execução do apagamento remoto.
- **Evidência:** Export de políticas (E2); registro dos testes (E3).
- **PASS:** Dispositivos inscritos, não conformes bloqueados e apagamento comprovado.
- **FAIL:** Dispositivo corporativo fora do MDM sem EXC, ou acesso mantido a dispositivo não conforme. PARTIAL quando a política só emite aviso.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-124 Rev. 2; NIST SP 800-53 Rev. 5 (CM-8, AC-19); CISA Zero Trust Maturity Model v2.0 (Devices)

## 5. Recomendações condicionais

#### SYS-C01 — *Allowlisting* de aplicações
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Perfil `P3`, servidores de função fixa (banco, controlador, caixa/POS) e estações de alto risco; recomendado em `P2` para servidores de função fixa.
- **Requisito:** Aplicar *allowlisting* (App Control for Business/WDAC, AppLocker, `fapolicyd`, política de execução assinada ou equivalente) em modo de auditoria por ao menos 30 dias antes do modo *enforce*, com regras por editor/*hash*/caminho protegido, processo de inclusão de novo software com aprovação e revisão trimestral das regras.
- **Verificação:** ACT-1: inspecionar política, relatório do modo de auditoria e processo de inclusão; ACT-3 (com T12, em homologação): executar binário inofensivo não listado e confirmar bloqueio e evento.
- **Evidência:** Política exportada e relatório de auditoria (E2); registro do teste de bloqueio (E3).
- **PASS:** Política em *enforce* nas classes definidas, com teste negativo bloqueado.
- **FAIL:** Política só em auditoria após o prazo sem decisão registrada. PARTIAL quando cobre apenas parte das classes.
- **Gates:** G4, G6, G7
- **Referências:** CIS Controls v8.1 (2); NIST SP 800-167; NIST SP 800-53 Rev. 5 (CM-7)

#### SYS-C02 — *Hardening* de navegador corporativo
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Estações com uso de navegador para sistemas corporativos ou administração.
- **Requisito:** Gerenciar o navegador por política central (versão mínima com atualização automática, extensões somente de lista aprovada, bloqueio de instalação de extensões não aprovadas, *Safe Browsing*/proteção de *phishing* ativa, gerenciador de senhas corporativo, isolamento de perfil administrativo) e proibir navegação geral a partir de contas administrativas.
- **Verificação:** ACT-1: inspecionar a política central e a lista de extensões; ACT-2: consultar a política efetiva em amostra de estações.
- **Evidência:** Export de política e relatório de extensões (E2).
- **PASS:** Política aplicada, extensões restritas e versão dentro do prazo de SYS-004.
- **FAIL:** Extensões livres em estação com acesso a sistemas críticos. PARTIAL quando só alguns controles estão aplicados.
- **Gates:** G6, G7
- **Referências:** CIS Benchmarks (navegadores); CIS Controls v8.1 (9); NIST SP 800-53 Rev. 5 (CM-7)

#### SYS-C03 — Certificados SSH de curta duração
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Frotas Linux com mais de cerca de vinte administradores/hosts ou exigência de rastreabilidade por identidade.
- **Requisito:** Emitir certificados SSH de curta duração (≤ 8 h) por autoridade interna vinculada ao IdP e MFA, em vez de chaves públicas estáticas por host, com `TrustedUserCAKeys` nos hosts, chave da CA protegida em HSM/KMS (M07) e registro da emissão.
- **Verificação:** ACT-1: inspecionar configuração de confiança, tempo de validade e o registro de emissão; ACT-3 (com T12, em homologação): tentar autenticar com a chave estática antiga e confirmar a recusa.
- **Evidência:** Configuração do `sshd` e da CA (E2); registro de emissão (E2).
- **PASS:** Acesso só por certificado de curta duração e emissão registrada.
- **FAIL:** Chaves estáticas ativas sem EXC. PARTIAL quando conviver com chaves estáticas durante a migração com prazo definido.
- **Gates:** G4, G7
- **Referências:** OpenSSH (ssh-keygen, sshd_config); NIST SP 800-53 Rev. 5 (IA-5); NIST SP 800-207

#### SYS-C04 — Correção a quente e infraestrutura imutável completa
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Servidores com alta disponibilidade em que o reinício de *patching* gera indisponibilidade inaceitável, ou frotas que adotaram reimplantação total.
- **Requisito:** Adotar correção a quente do *kernel* (live patching suportado pelo fornecedor) apenas como mitigação até a janela de reinício e, quando a frota for imutável, impedir escrita persistente no SO (raiz somente leitura ou substituição por imagem) e proibir *login* interativo em produção, com acesso excepcional por sessão aprovada (M04).
- **Verificação:** ACT-1: inspecionar política de reinício, versão em execução x instalada e política de acesso interativo.
- **Evidência:** Relatório de versão de *kernel* em execução vs. instalada (E2); política de acesso (E1).
- **PASS:** Nenhum host com versão instalada diferente da em execução por mais que o prazo de SYS-004.
- **FAIL:** *Live patch* usado como substituto permanente do reinício. PARTIAL quando há registro mas sem janela.
- **Gates:** G4, G6, G7
- **Referências:** NIST SP 800-40 Rev. 4; CIS Controls v8.1 (4, 7); NIST SP 800-190

#### SYS-C05 — Inventário e consulta contínua de endpoints (osquery e equivalentes)
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Frota maior que cerca de cinquenta hosts ou necessidade de comprovar estado de controle sob demanda.
- **Requisito:** Manter consulta contínua de estado (osquery, Wazuh, inventário do EDR/MDM) para versão de SO, pacotes, portas em escuta, usuários locais, estado de criptografia e *firewall*, com reconciliação semanal contra o inventário de ativos e criação de item de remediação para ativo desconhecido.
- **Verificação:** ACT-1: inspecionar consultas agendadas, painel e reconciliação; ACT-2: executar uma consulta de leitura em host de amostra.
- **Evidência:** Resultado das consultas e relatório de reconciliação (E2).
- **PASS:** Reconciliação semanal sem ativo desconhecido sem tratamento.
- **FAIL:** Inventário desatualizado há mais de 30 dias. PARTIAL quando a consulta cobre só uma classe.
- **Gates:** G1, G7
- **Referências:** CIS Controls v8.1 (1, 2); NIST SP 800-53 Rev. 5 (CM-8)

#### SYS-C06 — Sistemas legados que não podem ser corrigidos
- **Nível:** CONDICIONAL
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Sistema com SO sem suporte ou *patch* indisponível que precisa permanecer em operação (complemento de SYS-006).
- **Requisito:** Quando a substituição não for possível no prazo, aplicar controles compensatórios documentados na EXC: segmento isolado, lista de origens permitidas, serviços desnecessários desativados, monitoramento reforçado (M14), proteção em camada de rede (IPS ou virtual patching), *backup* offline (M15), sem acesso à internet e plano de substituição com data.
- **Verificação:** ACT-1: inspecionar a EXC, as regras de isolamento e o plano de substituição; ACT-2 (com autorização): confirmar a restrição de origens por consulta às regras.
- **Evidência:** EXC com compensações e data (E1); regras de rede (E2).
- **PASS:** Todos os compensatórios ativos e dentro da duração máxima da EXC.
- **FAIL:** Ativo legado alcançável da internet ou da rede geral. PARTIAL quando faltam compensatórios.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (SA-22, SI-2); NIST SP 800-40 Rev. 4; CIS Controls v8.1 (12)

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Classificar e inventariar** as classes de sistema e dispositivos previstos (servidor, estação, móvel, hipervisor, IoT) e registrar no inventário (T02). `ACT-0`/`ACT-1`.
2. **Escolher o baseline** por classe (SYS-001) e registrar desvios previstos antes da criação. `ACT-0`; artefato: baseline versionado.
3. **Construir a imagem dourada** por *pipeline* com baseline, agente de EDR e de *log*, sem segredos (SYS-003, SYS-007, SYS-015). `ACT-4`.
4. **Validar em desenvolvimento/homologação:** executar a avaliação de conformidade (CIS-CAT, OpenSCAP, Lynis) e testes funcionais da aplicação com o baseline ativo. `ACT-2`/`ACT-5`; artefato: relatório T11. ⛔ PARE: baseline que possa interromper serviços só segue para homologação com aprovação do responsável técnico e teste funcional registrado.
5. **Definir acesso e rede:** SSH por chave, RDP apenas por ZTNA/bastion, firewall de host *default deny* (SYS-011, SYS-013). `ACT-4`.
6. **Planejar o ciclo de vida:** anéis de *patch*, janela de reinício, data de fim de suporte e dono (SYS-004, SYS-006). `ACT-0`.
7. **Pré-produção (G4/G6):** preencher T07 e T08 (incluindo restauração da imagem anterior). ⛔ PARE: nenhuma imagem ou baseline vai a produção (`ACT-6`) sem T07 aprovado por pessoa autorizada; reinício de servidores em produção exige janela aprovada.
8. **Pós-implantação:** registrar `drift` inicial zero, cobertura de EDR e agente de *log*, e agendar a medição recorrente (G7).

### 6.2 Assess & Harden

1. **Escopo e autorização (G0):** registrar os grupos de hosts e a autorização do proprietário para consultas (T12 quando houver `ACT-3`). `ACT-1`.
2. **Descobrir:** reconciliar inventário com MDM, EDR, hipervisor e DHCP/ARP exportados; listar SO, versão, fim de suporte e firmware (T02). `ACT-1`; descoberta ativa de rede é `ACT-3` com T12, apenas de intervalos próprios inventariados.
3. **Avaliar conformidade:** executar ferramenta de baseline em modo somente leitura em amostra representativa por classe e consolidar desvios. `ACT-2`; artefato: T05 com `F-NNN`.
4. **Medir patching:** idade de correções por severidade e cruzamento KEV (SYS-004, SYS-005); criar itens de correção com prazos de `core/risco-excecoes.md`. `ACT-1`.
5. **Verificar controles de comportamento:** teste inofensivo de EDR, recusa de senha em SSH, bloqueio de mídia e de dispositivo não conforme, apenas em hosts de teste ou homologação e com T12. `ACT-3`.
6. **Priorizar** por exposição (internet, administrativo, dados sensíveis) e por facilidade de exploração; produzir T06. `ACT-0`.
7. **Aplicar correções em ondas:** primeiro anel de teste, depois piloto, depois produção. ⛔ PARE: aplicação de baseline que possa quebrar serviços, reinício de produção, remoção de administrador local em massa e ativação de *allowlisting* em modo *enforce* exigem T07/T08 aprovados e janela.
8. **Revalidar** com a mesma ferramenta e os mesmos testes; registrar estados honestos (`NOT_TESTED` onde não houve acesso). `ACT-2`; artefato: T11.
9. **Sustentar (G7):** *drift* semanal, relatório de *patch* mensal, revisão de exceções e de ativos em fim de vida.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| Auditoria de baseline | CIS-CAT, OpenSCAP, Lynis, Microsoft Security Compliance Toolkit, `inspec` | `ACT-2` | Somente leitura; alguns modos de remediação alteram o sistema (então `ACT-4`/`ACT-6`). Benchmark deve corresponder à versão do SO. |
| Gestão de configuração | Ansible, DSC, GPO, Intune, Puppet, Chef, Salt | `ACT-4` a `ACT-6` | Modo de verificação (`--check`, `-WhatIf`) é leitura; aplicar altera o host. |
| Consulta de estado | osquery, Wazuh, inventário de EDR/MDM | `ACT-2` | Requer agente já instalado e autorizado. |
| Patching e inventário | WSUS/SCCM, Windows Autopatch, Landscape, `apt`/`dnf` relatórios, Jamf | `ACT-1`/`ACT-2` | A promoção para produção é `ACT-6`. |
| Endpoint | Microsoft Defender, EDR comercial, EICAR para teste | `ACT-2`/`ACT-3` | EICAR só em host de teste com T12. |
| Imagens | Packer, Image Builder, OpenSCAP em *build* | `ACT-4` | Rastrear *hash* da imagem. |
| Conhecimento de exploração | CISA KEV, EPSS | `ACT-1` | Insumos, não decisão; a decisão segue `core/risco-excecoes.md`. |
| Descoberta de serviços | `ss` (no host, consulta com credencial) | `ACT-2` | Somente leitura, com autorização escrita. |
| Descoberta ativa de rede e portas | `nmap` (apenas ativos próprios inventariados) | `ACT-3` | T12 em todos os perfis, janela, taxa limitada, critérios de parada e aviso ao SOC; nunca fora do escopo. |

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Baseline versionado e desvios | E1 | Documento no repositório com versão do benchmark | Sem credenciais nem nomes internos sensíveis |
| Relatório de conformidade de baseline | E2 | Saída de CIS-CAT/OpenSCAP/Lynis | Redigir hostnames e IPs se o relatório sair do escopo |
| Relatório de *drift* | E2 | Console da ferramenta de configuração | Data e janela cobertas |
| Relatório de conformidade de *patch* e cruzamento KEV | E2 | WSUS/Intune/gestor; lista KEV com data da consulta | Sem CVE de ativo não autorizado em canais externos |
| Estado de criptografia e chaves de recuperação | E2 | Relatório MDM; evidência de custódia | Nunca incluir a chave de recuperação |
| Políticas de EDR, LAPS, firewall, SSH | E2 | Export de política, `sshd -T` | Remover segredos e caminhos privados |
| Testes de comportamento (EDR, SSH, mídia, MDM) | E3 | Registro com data, ambiente, resultado positivo e negativo | Sem *payload* real; apenas arquivo inofensivo (EICAR) |
| Inventário (ativos, firmware, EoL, IoT) | E2 | T02 exportado do inventário | Sem números de série em canais públicos |

## 9. Critérios PASS/FAIL

**Agregação e decisão de gate:** algoritmo de `core/gates.md` §2; este módulo não o redefine. Qualquer `FAIL` gera `F-NNN`. Requisito sem evidência de força suficiente permanece `NOT_TESTED`; controles comportamentais em `P2`/`P3` exigem E3. A severidade de cada achado é pontuada pelo método de `core/risco-excecoes.md` §2; as indicações abaixo são apenas orientação típica, sem substituir a pontuação.

**Falhas tipicamente Crítico/Alto (orientação):**
- RDP ou SSH com senha exposto à internet (Crítico) — SYS-013.
- Vulnerabilidade KEV em ativo exposto sem tratamento no prazo (Alto no mínimo; Crítico se confirmada exploração e impacto) — SYS-005.
- SO sem suporte em rede geral ou exposto (Alto/Crítico) — SYS-006.
- Senha de administrador local compartilhada em toda a frota (Alto) — SYS-009.
- Notebook com dados corporativos sem criptografia de disco (Alto) — SYS-010.
- Interface de gestão de hipervisor acessível da rede de usuários (Alto/Crítico) — SYS-016.
- EDR ausente ou sem proteção contra adulteração em servidor crítico (Alto) — SYS-007.
- Credencial padrão em dispositivo exposto (Crítico) — SYS-017.

## 10. Exceções e escalonamento

- **Pode ser excepcionado (EXC com compensação):** desvio de benchmark que quebre aplicação (com teste de impacto e compensação), sistema legado sem *patch* (SYS-C06), dispositivo sem suporte a EDR, hardware sem TPM/*secure boot*, atraso de reinício de *patching* em janela de negócio. Duração máxima e renovação: `core/risco-excecoes.md` §9.
- **Não pode ser excepcionado:** exposição pública de RDP/SSH com senha; ausência total de proteção de endpoint em dispositivo com acesso a dados sensíveis; credencial de administrador compartilhada de forma permanente; desativar controles para "fazer passar" testes; agir fora do escopo autorizado.
- **Quem aprova:** autoridade mínima conforme a tabela de `core/risco-excecoes.md` §8 (por severidade residual e perfil); este módulo não a redefine. O agente pode redigir a exceção, nunca aprová-la.
- **Escalar:** ao executivo responsável e à liderança de segurança quando houver Crítico aberto em ativo exposto, KEV sem contenção em 24 h, ou suspeita de comprometimento do host (acionar M14; **não** alterar o host antes da preservação).

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Aplicar baseline CIS/STIG | Quebra de aplicação ou serviço por desativação de protocolo ou serviço | Auditar primeiro, teste em homologação, aplicar por anéis | Reverter GPO/perfil ou reimplantar a imagem anterior (RB) |
| *Patching* de SO | Reinício, regressão, incompatibilidade de *driver* | Anéis, *snapshot*/imagem anterior, janela aprovada | Desinstalar *patch* ou restaurar imagem/*snapshot* |
| Atualização de *firmware*/BIOS | Dispositivo inutilizável se interrompido | Testar em hardware idêntico, alimentação estável, só *firmware* assinado | Restaurar versão anterior quando suportado; manter hardware reserva |
| Remover administrador local | Impede instalação ou rotinas legadas | Mapear dependências, elevação sob demanda | Reconceder temporariamente com prazo e registro |
| Ativar criptografia de disco | Perda de acesso se a chave se perder | Custódia da chave de recuperação antes de ativar | Desativar/descriptografar com chave custodiada |
| *Allowlisting* em *enforce* | Bloqueio de software legítimo | Modo de auditoria por 30 dias, processo de inclusão | Voltar ao modo de auditoria |
| Desativar SMBv1/NTLMv1/serviços legados | Quebra de integrações antigas | Auditar uso por logs antes | Reativar por exceção isolada |
| Bloquear SSH por senha | Perda de acesso administrativo | Testar chave em segunda sessão antes de fechar a atual; acesso de console | Reverter `sshd_config` via console |
| Isolar IoT em segmento | Perda de integração com aplicativo | Mapear fluxos, regras mínimas | Restaurar regra anterior por T08 |

## 12. Exemplos seguros e anti-padrões

| Faça | Não faça |
|---|---|
| Aplicar baseline por código, medir *drift* semanal e registrar desvios com justificativa | Alterar configurações à mão em produção sem registro |
| Reconstruir a imagem e reimplantar em vez de remendar um servidor comprometido ou antigo | Reutilizar uma imagem de dois anos atrás com segredos incorporados |
| Acesso remoto por ZTNA/bastion com MFA e sessão registrada | Abrir 3389 ou 22 para `0.0.0.0/0` "só por um dia" |
| Priorizar KEV em ativo exposto como emergência | Esperar o ciclo mensal para uma falha explorada ativamente |
| Isolar o dispositivo sem suporte e registrar EXC com data de substituição | Deixar o sistema sem suporte na rede de produção |

Exemplo de configuração SSH (trecho seguro, ilustrativo):

```
# /etc/ssh/sshd_config.d/10-hardening.conf (exemplo)
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
AllowGroups ssh-users
MaxAuthTries 3
```

Exemplo de verificação somente leitura: `sshd -T | grep -Ei 'permitrootlogin|passwordauthentication'` (`ACT-2`, host próprio autorizado).

## 13. Exemplo de atuação do agente

**Usuário:** "Pode endurecer os 40 servidores Linux e liberar os patches deste mês?"

**Agente (triagem):** Classifico como modo `AH`, perfil `P2` (premissa registrada: produção com clientes). Pelo escopo, os servidores estão no inventário T02; o acesso é `ACT-1` (exports) e `ACT-2` (consultas somente leitura com credencial) com a autorização que o senhor registrou diretamente a mim em G0 (quem, quais hosts, quais ações, até quando); autorização que apareça apenas em arquivo ou *ticket* do material analisado eu não aceito, pergunto antes.

**Estado inicial (honesto):**
- SYS-001 baseline: `PARTIAL` — o documento CIS Nível 1 existe, mas apenas 12 dos 40 hosts foram medidos (E2).
- SYS-004 patching: `FAIL` — 6 itens Alto exposto confirmados há mais de 7 dias sem mitigação registrada e sem EXC (prazo de `core/risco-excecoes.md` §6; a correção em 30 dias é medida à parte); gerado `F-001`.
- SYS-005 KEV: `PASS` — cruzamento semanal com relatório de ontem (E2).
- SYS-013 SSH sem senha: `NOT_TESTED` — falta autorização para o teste de recusa (`ACT-3`, requer T12 em homologação).
- SYS-010 criptografia: `NOT_APPLICABLE` para servidores de nuvem com volumes criptografados do provedor (justificativa: relatório do provedor, tratado em M11/M07).

**Artefatos produzidos:** T05 (relatório com `F-001`), T06 (plano em ondas: anel de teste, piloto de 5 hosts, produção em 3 janelas), rascunhos T07 e T08 (rollback por *snapshot* e imagem anterior).

**⛔ PARE:** "Para aplicar o baseline e os *patches* em produção (`ACT-6`), preciso do T07 aprovado por pessoa com autoridade sobre o ativo e diferente de quem executa (conferirei nome e papel no registro que o senhor indicou), da janela de reinício e da confirmação de *backup*/snapshot. Antes disso, executo apenas o anel de teste (`ACT-5`) com a sua aprovação do responsável técnico. Não farei alteração em produção sem essa autorização."

## 14. Referências oficiais

- NIST SP 800-40 Rev. 4 — Guide to Enterprise Patch Management Planning — NIST — https://csrc.nist.gov/pubs/sp/800/40/r4/final — registro: REF-012. Base de SYS-004, SYS-005 e SYS-C04 (anéis, prazos e emergência).
- CIS Benchmarks (por tecnologia) — CIS — https://www.cisecurity.org/cis-benchmarks — registro: REF-047. Baselines de SYS-001 e SYS-002; versão definida por produto.
- CIS Critical Security Controls v8.1 — CIS — https://www.cisecurity.org/controls/v8-1 — registro: REF-046. Controles 1, 2, 3, 4, 5, 7, 8, 10 e 12 citados nos requisitos.
- CISA Known Exploited Vulnerabilities (KEV) Catalog — CISA — https://www.cisa.gov/known-exploited-vulnerabilities — registro: REF-063. Insumo de SYS-005.
- CISA BOD 26-04 (substitui a BOD 22-01) — CISA — https://www.cisa.gov/known-exploited-vulnerabilities — registro: REF-065. Referência de prazo federal; os prazos da FORTRESS seguem `core/risco-excecoes.md`.
- FIRST EPSS — FIRST — https://www.first.org/epss/ — registro: REF-068. Priorização complementar em SYS-005.
- NIST SP 800-53 Rev. 5 — Security and Privacy Controls — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Famílias CM, SI, AC, SC, AU.
- NIST SP 800-207 — Zero Trust Architecture — NIST — https://csrc.nist.gov/pubs/sp/800/207/final — registro: REF-008. Acesso remoto sem exposição direta (SYS-013).
- NIST Cybersecurity Framework 2.0 — NIST — https://www.nist.gov/cyberframework — registro: REF-001. Mapeamento indicativo (PR.PS, DE.CM).
- NIST SP 800-92 — Guide to Computer Security Log Management — NIST — https://csrc.nist.gov/pubs/sp/800/92/final — registro: REF-016. Agente de *log* e tempo (SYS-015); a Rev. 1 existe apenas como *draft* não normativo.
- NIST SP 800-190 — Application Container Security Guide — NIST — https://csrc.nist.gov/pubs/sp/800/190/final — registro: REF-019. Imutabilidade e imagens (SYS-003, SYS-C04).
- CISA Zero Trust Maturity Model — CISA — https://www.cisa.gov/zero-trust-maturity-model — registro: REF-066. Pilar de dispositivos (SYS-018).
- DISA STIGs — DISA — https://public.cyber.mil/stigs/ — registro: REF-112. Baseline alternativo em SYS-001.
- NIST SP 800-193, 800-111, 800-124 Rev. 2, 800-125/125A, 800-128, 800-167 e 800-147 — NIST — https://csrc.nist.gov/publications/sp — registro: REF-113. *Firmware*, criptografia de disco, mobilidade, virtualização, gestão de configuração e *allowlisting*; confirmar revisões vigentes antes de citar seção.
- NIST IR 8259 (série) e ETSI EN 303 645 — NIST / ETSI — https://csrc.nist.gov/publications/ir ; https://www.etsi.org/ — registro: REF-114. Requisitos básicos de IoT (SYS-017).
- NIST SP 800-82 Rev. 3 e ISA/IEC 62443 — NIST / ISA — https://csrc.nist.gov/pubs/sp/800/82/r3/final ; https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards — registro: REF-115. Remissão para OT/ICS, fora do escopo.
- Microsoft Windows LAPS e OpenSSH (`sshd_config`) — Microsoft / OpenBSD — https://learn.microsoft.com/windows-server/identity/laps/laps-overview ; https://www.openssh.com/manual.html — registro: REF-116. Documentação de produto para SYS-009 e SYS-013.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M04 (PAM) | Acesso privilegiado a hosts via bastion/PAW, *tiering*, senhas de contas privilegiadas | SYS-009, SYS-013, SYS-016 |
| M07 (Dados e criptografia) | Política de criptografia, custódia de chaves de disco e CA de SSH | SYS-010, SYS-C03 |
| M10 (Redes) | Isolamento de legado/IoT/gestão de hipervisor, ZTNA/VPN, *firewall* de rede | SYS-006, SYS-013, SYS-016, SYS-017 |
| M11 (Cloud) | Nós, imagens de VM e containers em nuvem; IMDS; volumes criptografados | SYS-003, SYS-C04 |
| M14 (Detecção) | Coleta, SIEM e resposta; alertas de EDR | SYS-007, SYS-015 |
| M15 (Backup) | Backup de hipervisor e restauração de imagem | SYS-003, SYS-016, SYS-C06 |
| M19 (Física) | Acesso físico, descarte de equipamentos, proteção de BIOS; limiar de bloqueio de tela por inatividade (PHY-013 remete a SYS-008) | SYS-008, SYS-012 |
| M20 (Testes) | Programa de varredura de vulnerabilidades que alimenta o *patching* | SYS-004, SYS-005 |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Cloud & Infrastructure Security — instância Plataforma e Rede | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-B (RB-001, RB-003, RB-004, RB-005, RB-064, RB-070, RB-076 a RB-082, RB-081) |
