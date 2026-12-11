# M07 — Segurança de dados, criptografia, chaves e segredos

| Campo | Valor |
|---|---|
| ID | M07 |
| Código de requisitos | DAT |
| Versão | 1.0.0-rc.1 |
| Status | Em revisão |
| Proprietário lógico | Papel: Data Security |
| Autor | Subagente Data Security (construção 2026-12-11) |
| Revisor independente | Pendente (fase de revisão independente) |
| Última atualização | 2026-12-11 |
| Escopo | Classificação e inventário de dados, política de criptografia (trânsito e repouso), algoritmos, KMS/HSM e ciclo de vida de chaves, agilidade e preparação pós-quântica, gestão de segredos, tokenização/mascaramento, DLP, integridade, exclusão segura e sanitização de mídia |
| Dependências | [padrao-modulos.md](../core/padrao-modulos.md), [autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [evidencias-estados.md](../core/evidencias-estados.md), [risco-excecoes.md](../core/risco-excecoes.md), [gates.md](../core/gates.md), [M08](M08-bancos-caches-filas-armazenamento.md), [M16](M16-privacidade-protecao-dados.md) |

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

---

## 1. Objetivo e escopo

**Objetivo.** Garantir que dados sejam classificados, localizados e protegidos por criptografia e controles de manuseio proporcionais à sua sensibilidade; que chaves e segredos tenham ciclo de vida governado, auditável e recuperável; e que a organização consiga trocar algoritmos (incluindo a migração pós-quântica) sem reconstruir sistemas.

**Cobre:** classificação e regras de manuseio; inventário e mapa de dados (técnico); política de criptografia em trânsito e em repouso; algoritmos aprovados e proibidos; uso de bibliotecas maduras e CSPRNG; KMS/HSM, hierarquia de chaves, *envelope encryption*, rotação, destruição e *crypto-shredding*; agilidade criptográfica, CBOM e plano de migração pós-quântica; cofres de segredos, segredos dinâmicos, rotação e *playbook* de vazamento; tokenização, mascaramento e pseudonimização; DLP; integridade de dados críticos; retenção técnica, exclusão segura e sanitização de mídia; dados não produtivos.

**Não cobre (módulo dono):**
- Configuração detalhada de TLS, HSTS e ciclo de vida de certificados: M10.
- Senhas de usuário (*hashing*, política), MFA e emissão de *tokens* de sessão: M03.
- *Secret scanning* em repositórios e uso de segredos no CI: M12.
- *Hardening* de bancos, caches, filas e *object storage* (aplicam as decisões desta política): M08.
- Backups, imutabilidade e restauração (inclui a custódia de chaves de backup do ponto de vista de recuperação): M15.
- Bases legais, direitos de titulares, retenção de dados pessoais e transferências: M16.
- Resposta a incidentes e forense: M14. Contas privilegiadas (PAM) e segregação de funções organizacional: M04.
- Descarte físico de equipamentos: M19. Autorização de documentos em RAG: M18.

**Sistemas abrangidos:** aplicações web/mobile/desktop, APIs, bancos e armazenamentos, pipelines, cloud e *on-premises*, dispositivos de usuários que guardam dados da organização.

## 2. Ameaças e riscos cobertos

| Ameaça | Exemplo concreto | Impacto | Requisitos que mitigam |
|---|---|---|---|
| Exposição de dados em repouso (STRIDE: Information Disclosure) | Disco, *snapshot* ou *bucket* copiado por quem obteve acesso à camada de armazenamento | Vazamento em escala | DAT-004, DAT-007, DAT-008 |
| Interceptação em trânsito (MITM) | Tráfego interno entre serviços e banco em texto claro | Vazamento, adulteração | DAT-003 |
| Algoritmo fraco ou cripto caseira (CWE-327, CWE-326) | Uso de MD5/SHA-1 para integridade de segurança, AES-ECB, RC4 | Quebra de confidencialidade/integridade | DAT-005, DAT-006 |
| Aleatoriedade fraca (CWE-330, CWE-338) | Chaves, *nonces* ou *tokens* gerados com `Math.random` ou semente previsível | Chaves previsíveis | DAT-006 |
| Reuso de *nonce*/IV em AEAD | Mesmo *nonce* com a mesma chave em AES-GCM | Perda de confidencialidade e autenticidade | DAT-006, DAT-008 |
| Segredo no código/imagem/repositório (CWE-798, CWE-540) | Chave de API em arquivo `.env` versionado ou camada de imagem | Acesso indevido a serviços e dados (ATT&CK: Unsecured Credentials) | DAT-011, DAT-012 |
| Segredo de longa duração vazado | *Token* estático usado meses após vazar | Persistência do acesso | DAT-012, DAT-013 |
| Abuso de administrador de chaves (insider) | Mesma pessoa administra a chave e lê os dados cifrados | Burla da criptografia | DAT-009 |
| Perda ou destruição indevida de chave | Chave removida sem cópia/recuperação | Perda permanente de dados | DAT-008, DAT-017 |
| "Colher agora, decifrar depois" (HNDL) | Tráfego/dados de longa vida capturados hoje e decifrados com computador quântico | Exposição futura de dados de longa retenção | DAT-010, DAT-C03 |
| Dados reais em ambientes não produtivos | Cópia de produção em desenvolvimento sem mascaramento | Vazamento por ambiente menos protegido | DAT-015 |
| Dados persistem após descarte | Mídia ou volume reaproveitado sem sanitização; dado "apagado" apenas logicamente | Exposição residual | DAT-017, DAT-018 |
| Adulteração de dado crítico (STRIDE: Tampering) | Alteração silenciosa de saldo, receita ou configuração | Fraude, decisão errada | DAT-016 |
| Exfiltração por canal não controlado | Exportação massiva para e-mail pessoal ou armazenamento externo | Vazamento | DAT-001, DAT-C04 |

## 3. Critérios de aplicabilidade

**Aplica-se** a todo sistema que armazene, processe ou transmita dados da organização ou de terceiros, ou que possua credenciais, chaves ou segredos (todo sistema em produção).

**`NOT_APPLICABLE` somente com justificativa factual**, por exemplo: DAT-C01 (BYOK/HYOK) sem requisito contratual, regulatório ou de risco que o exija; DAT-C04 (DLP) em `P1` sem dados `Confidencial`/`Restrito`. Exemplo aceitável: "o sistema é uma página estática pública, sem credenciais de servidor, banco ou dados de usuário — DAT-004 `NOT_APPLICABLE`; DAT-003 continua aplicável". Inexistência de dados "sensíveis" não dispensa DAT-001 (a classificação pode concluir `Público`) nem DAT-011 (qualquer credencial existe).

| Perfil | Profundidade esperada |
|---|---|
| `P1` | Classificação simples em planilha ou `README`; criptografia gerenciada do provedor ativa por padrão e chaves gerenciadas pelo provedor/KMS padrão (nenhuma chave em código; produção separada de não produção); segredos em gerenciador do provedor ou plataforma com acesso restrito (nunca no repositório); rotação manual documentada; *playbook* de vazamento de uma página; algoritmos da lista aprovada |
| `P2` | Inventário de dados em T02 com fluxos; KMS com hierarquia e *envelope*, chaves por finalidade/ambiente e rotação automática (configuração aprovada uma vez via T07 e executada pelo sistema); cofre central com segredos de curta duração para bancos e serviços; log de uso de chaves; CBOM inicial; dados mascarados fora de produção; sanitização com evidência |
| `P3` | Hierarquia de chaves formal, HSM/KMS com validação FIPS 140-3 quando exigido; separação de funções de administração de chaves comprovada; cerimônias de chave registradas; BYOK/HYOK conforme risco; CBOM completo e plano de migração pós-quântica com prazos; DLP; verificação periódica de integridade; auditoria de uso de chaves em SIEM |

Todo requisito marcado `P1` é controle fundamental e vale também para `P2`/`P3`.

## 4. Requisitos obrigatórios

#### DAT-001 — Esquema de classificação e regras de manuseio
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema que trate dados da organização, de clientes ou de usuários.
- **Requisito:** Adotar um esquema de classificação com no mínimo quatro níveis (`Público`, `Interno`, `Confidencial`, `Restrito`) e publicar, para cada nível, regras mínimas de manuseio: criptografia em repouso e em trânsito, quem pode acessar, onde pode ser armazenado, se pode sair de produção, se pode ir a logs, retenção técnica e forma de descarte. Atribuir um nível a cada conjunto de dados do inventário (DAT-002); na dúvida, tratar como o nível imediatamente superior até decisão do proprietário do dado. Dados pessoais, credenciais, chaves e dados de pagamento são, no mínimo, `Confidencial`.
- **Verificação:** ACT-1: ler a política/matriz de classificação e comparar com o inventário de dados e com a configuração de armazenamento de ao menos três conjuntos (um de cada nível mais alto presente).
- **Evidência:** Documento de classificação com matriz de manuseio (E1); extrato do inventário mostrando nível por conjunto e configuração observada de pelo menos três conjuntos (E2).
- **PASS:** Existe esquema com regras de manuseio por nível, todos os conjuntos do inventário têm nível e proprietário, e a configuração observada de cada amostra cumpre as regras do seu nível.
- **FAIL:** Ausência de esquema; conjunto sem nível; ou amostra que descumpre a regra do seu nível. PARTIAL quando o esquema existe mas há conjuntos sem nível ou proprietário.
- **Gates:** G1, G7
- **Referências:** NIST SP 800-53 Rev. 5 (RA-2, MP-4); ISO/IEC 27002:2022 (5.12, 5.13); CIS Controls v8.1 (3)

#### DAT-002 — Inventário técnico e mapa de dados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema; em `P2`/`P3`, também integrações e cópias derivadas (analytics, logs, backups, caches, índices de busca, fila de mensagens).
- **Requisito:** Manter inventário de dados sensíveis (`Confidencial`/`Restrito` e dados pessoais) com: conjunto, nível, proprietário, sistema/armazenamento, campos sensíveis, origem, destinos (incluindo terceiros e cópias derivadas), criptografia aplicada, retenção técnica e chave associada. Representar os fluxos no mapa de dados (T02) de forma consistente com o registro de tratamento de M16. Reavaliar a cada mudança que crie novo armazenamento, integração ou campo sensível, e ao menos anualmente.
- **Verificação:** ACT-1 (IaC/configuração ou export fornecido pelo responsável): comparar o inventário com o esquema do banco, buckets, filas e integrações; procurar ao menos três armazenamentos ou integrações não listados. ACT-2 (consulta read-only pelo agente em conta viva, com autorização escrita registrada conforme `autorizacao-mudancas.md` §3): listar buckets/volumes/bancos da conta e cruzar com o inventário.
- **Evidência:** T02 preenchido com campos acima (E1); saída redigida da listagem de recursos cruzada com o inventário (E2).
- **PASS:** Todo armazenamento descoberto na amostra consta no inventário com nível, proprietário e criptografia; fluxos para terceiros estão mapeados.
- **FAIL:** Armazenamento com dado sensível ausente do inventário, ou fluxo para terceiro não mapeado. PARTIAL quando o inventário existe mas sem cópias derivadas.
- **Gates:** G1, G7
- **Referências:** NIST CSF 2.0 (ID.AM); CIS Controls v8.1 (3.2, 3.8); LGPD (art. 37); NIST SP 800-53 Rev. 5 (CM-12)

#### DAT-003 — Criptografia em trânsito para todo dado não público
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo canal que transporte dados `Interno` ou superior: cliente-servidor, serviço-a-serviço, aplicação-banco/cache/fila, replicação, administração e transferência de arquivos.
- **Requisito:** Proteger todo canal com TLS autenticado (versão e *cipher suites* conforme M10) ou equivalente (mTLS, SSH, IPsec/WireGuard), inclusive dentro da rede privada e entre componentes de uma mesma *cloud*; proibir protocolos em texto claro (HTTP, FTP, Telnet, SMTP sem STARTTLS obrigatório, conexões de banco sem TLS) para dados `Interno` ou superior; exigir validação de certificado e de nome do servidor pelo cliente (proibir `verify=false`, `InsecureSkipVerify` e equivalentes fora de teste local).
- **Verificação:** ACT-1: inspecionar configurações de clientes (*connection strings*, *clients* HTTP, drivers) e IaC; ACT-2 (autorização escrita): handshake TLS a poucos *endpoints* próprios; ACT-3 (T12, preferir homologação): tentativa de conexão em texto claro que deve ser recusada (tráfego que deve ser bloqueado), com poucas tentativas e apenas nos alvos inventariados; testes de configuração detalhada seguem M10.
- **Evidência:** Lista de canais com protocolo e modo de validação (E2); resultado do teste positivo (TLS) e negativo (texto claro recusado) nos canais de dados `Confidencial`/`Restrito` (E3 em `P2`/`P3`).
- **PASS:** Todos os canais da amostra usam TLS/equivalente com validação de certificado, e conexão em texto claro é recusada nos canais `Confidencial`/`Restrito`.
- **FAIL:** Canal de dado `Interno` ou superior em texto claro, validação de certificado desativada em código de produção, ou texto claro aceito em canal sensível. PARTIAL quando apenas canais internos de baixa sensibilidade estão sem TLS, com exceção aprovada.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-52 Rev. 2; OWASP ASVS 5.0 (Communication); NIST SP 800-53 Rev. 5 (SC-8, SC-13)

#### DAT-004 — Criptografia em repouso proporcional à classificação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Bancos, volumes, *snapshots*, *object storage*, backups, filas persistentes, índices de busca, dispositivos de usuário que guardem dados da organização e arquivos exportados.
- **Requisito:** Ativar criptografia em repouso (AES-256-GCM/XTS ou equivalente aprovado em DAT-005) em todo armazenamento persistente de dados `Interno` ou superior, incluindo cópias derivadas e backups; para `Restrito` e para campos de alto risco (credenciais de terceiros, documentos de identificação, dados de saúde, financeiros), usar chave gerenciada dedicada (DAT-007) e, quando o ameaçador incluir o administrador da plataforma ou do banco, criptografia em nível de campo ou de aplicação com envelope. Proibir armazenamento de chaves na mesma mídia e no mesmo escopo de acesso que os dados que elas protegem.
- **Verificação:** ACT-1: ler IaC/config, inventário de criptografia ou export fornecido pelo responsável; ACT-2 (consulta read-only pelo agente, com autorização escrita registrada): atributo de criptografia dos recursos (volume, bucket, banco, snapshot) e chave associada.
- **Evidência:** Saída redigida da consulta de atributos de criptografia por recurso (E2); para `Restrito`, evidência de chave dedicada e política de uso (E2).
- **PASS:** 100% dos armazenamentos da amostra com dado `Interno` ou superior estão cifrados com algoritmo aprovado, e os `Restrito` usam chave dedicada com política mínima.
- **FAIL:** Armazenamento sensível sem criptografia, snapshot/backup sem criptografia, ou chave armazenada junto dos dados. PARTIAL quando cifrado apenas com chave padrão compartilhada para dados `Restrito`.
- **Gates:** G1, G4, G7
- **Referências:** NIST SP 800-53 Rev. 5 (SC-28); CIS Controls v8.1 (3.6, 3.11); OWASP Cryptographic Storage Cheat Sheet

#### DAT-005 — Algoritmos aprovados e proibidos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo uso de criptografia em código, configuração, bibliotecas, dispositivos e serviços gerenciados.
- **Requisito:** Publicar e aplicar uma lista de algoritmos. **Aprovados:** cifragem autenticada AES-GCM (128 ou 256 bits) e ChaCha20-Poly1305; AES-XTS (SP 800-38E) somente para cifragem de armazenamento em bloco/disco; RSA com módulo ≥ 2048 bits (aceitável no período de transição do NIST IR 8547, REF-029; ≥ 3072 bits ou ECC recomendados para chaves novas de longa vida, cuja proteção passe de 2030); ECC P-256/P-384/P-521 e Ed25519/X25519; hash SHA-256 ou superior (SHA-2/SHA-3) e HMAC-SHA-256+; derivação de chaves por HKDF; troca de chaves ECDHE; pós-quânticos padronizados: ML-KEM-768/1024 (FIPS 203), ML-DSA-65/87 (FIPS 204), SLH-DSA (FIPS 205) e grupos híbridos de TLS suportados formalmente pela biblioteca/serviço (ex.: X25519MLKEM768), todos via biblioteca madura (DAT-006; REF-028). A organização pode adotar limiar mais estrito (ex.: RSA ≥ 3072 em todo novo uso), desde que o declare na lista publicada. **Proibidos para fins de segurança:** MD5 e SHA-1 (incluindo em assinaturas; HMAC-SHA-1 em novo uso é desaconselhado e deve ser substituído por HMAC-SHA-256+, mas o uso legado em protocolo imposto não é `FAIL` por si só), DES, 3DES, RC4, Blowfish, modo ECB, CBC sem autenticação (encrypt-then-MAC), RSA < 2048 e uso de PKCS#1 v1.5 para novas cifragens, curvas e DH com parâmetros < 112 bits de segurança. Hash de senha é regido por M03. Uso legado (ex.: SHA-1 em protocolo imposto por terceiro) exige exceção com prazo (T10).
- **Verificação:** ACT-2 (SAST/varredura local autorizada) ou ACT-1 (leitura/`grep` direcionado em material fornecido): busca em código, IaC e configurações por identificadores de algoritmos proibidos e parâmetros fracos; revisar a lista de *cipher suites*/algoritmos de serviços gerenciados e chaves do KMS (tipo e tamanho; consulta ao KMS vivo é ACT-2 com autorização escrita).
- **Evidência:** Lista de algoritmos publicada (E1); relatório da busca e inventário de tipos/tamanhos de chaves do KMS (E2).
- **PASS:** Nenhum uso de algoritmo proibido para segurança fora de exceção válida e todas as chaves do KMS usam tipo/tamanho aprovado.
- **FAIL:** Algoritmo proibido em uso de segurança sem exceção; chave RSA < 2048 bits; ECB ou RC4 em produção. RSA-2048 em novo uso é `PASS` (transição NIST), com recomendação de ≥ 3072 registrada para chaves de longa vida; limiar mais estrito declarado pela organização é verificado como política própria. PARTIAL quando o uso proibido é só legado com exceção vencida ou em migração com plano.
- **Gates:** G2, G3, G7
- **Referências:** NIST SP 800-131A Rev. 2 (registro: REF-133, não verificado nesta construção); NIST SP 800-38E (registro: REF-133, não verificado nesta construção); NIST IR 8547 (REF-029); FIPS 203/204/205 (REF-028); NIST SP 800-57 Part 1 Rev. 5; OWASP Cryptographic Storage Cheat Sheet; CWE-327

#### DAT-006 — Bibliotecas maduras, sem cripto caseira, CSPRNG e uso correto de *nonce*
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo código que cifre, assine, derive chaves ou gere valores imprevisíveis (chaves, *nonces*, IDs de recuperação, *tokens*, sais).
- **Requisito:** Usar bibliotecas de criptografia mantidas e amplamente revisadas (ex.: libsodium, Google Tink, bibliotecas de plataforma como as de *crypto* da linguagem/OS, AWS Encryption SDK) por meio de APIs de alto nível; proibir implementação própria de primitivas ou protocolos e esquemas inventados. Gerar todo valor de segurança com CSPRNG do sistema (ex.: `/dev/urandom`, `getrandom`, `crypto.randomBytes`, `secrets`); proibir PRNGs não criptográficos (`rand`, `Math.random`, `java.util.Random`) para esses fins. Em AEAD, impedir reuso de *nonce* por chave (nonce aleatório de tamanho adequado com limite de mensagens por chave, contador ou modo de *nonce* estendido) e usar dados associados (AAD) para vincular contexto.
- **Verificação:** ACT-2 (execução de SAST local autorizada) ou ACT-1 (revisão de resultado fornecido): busca por funções criptográficas implementadas manualmente, PRNG fraco em contextos de segurança e *nonce* constante ou derivado de tempo; revisar a lista de dependências criptográficas e suas versões.
- **Evidência:** Relatório de busca/SAST com triagem (E2); lista de bibliotecas criptográficas com versão e política de atualização (E1).
- **PASS:** Nenhuma primitiva própria ou PRNG fraco em contexto de segurança; todo AEAD tem estratégia documentada de *nonce*; bibliotecas dentro de suporte.
- **FAIL:** Cripto caseira; PRNG não criptográfico gerando valor de segurança; *nonce* fixo ou reutilizado; biblioteca sem manutenção.
- **Gates:** G2, G3
- **Referências:** OWASP Cryptographic Storage Cheat Sheet; NIST SP 800-38D (registro: REF-133, não verificado nesta construção); CWE-330; CWE-337; Google Tink e libsodium (documentação)

#### DAT-007 — KMS/HSM, hierarquia de chaves e *envelope encryption*
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema que use chaves de criptografia ou assinatura gerenciadas pela organização.
- **Requisito:** Gerar, armazenar e usar chaves em KMS/HSM gerenciado (AWS KMS, Azure Key Vault/Managed HSM, Google Cloud KMS, Vault/OpenBao Transit ou equivalente), nunca em arquivos de aplicação, código ou variáveis de ambiente versionadas. Adotar hierarquia: chave raiz/mestra (KMS/HSM, não exportável) → chaves de proteção de chaves (KEK) por ambiente e finalidade → chaves de dados (DEK) por conjunto/*tenant* conforme risco, usadas em *envelope encryption* com a DEK cifrada armazenada junto ao dado. Separar chaves por ambiente (produção ≠ não produção), finalidade (cifragem ≠ assinatura) e, em `P2`/`P3`, por classificação. Aplicar política de chave com menor privilégio (somente as identidades da carga de trabalho usam `Encrypt/Decrypt`). **Por perfil:** em `P1`, bastam chaves gerenciadas pelo provedor/KMS padrão, nenhuma chave em código ou arquivo e produção separada de não produção; a hierarquia raiz→KEK→DEK, o *envelope* e a separação por finalidade exigem-se a partir de `P2`; a cláusula "ninguém tem administração e uso simultâneos" (SoD) vale apenas em `P2`/`P3` (DAT-009).
- **Verificação:** ACT-1: ler IaC, políticas de chave ou export fornecido; ACT-2 (autorização escrita): listar chaves, políticas, tipo, exportabilidade e identidades autorizadas (consulta read-only pelo agente).
- **Evidência:** Diagrama/tabela da hierarquia e das finalidades (E1); saída redigida das políticas de chave e atributos (E2).
- **PASS:** Chaves residem em KMS/HSM (em `P1`, KMS padrão do provedor), não há chave de produção reutilizada em outros ambientes e as políticas seguem menor privilégio; em `P2`/`P3`, a hierarquia/envelope está implementada e administração e uso não se acumulam na mesma identidade.
- **FAIL:** Chave em arquivo/código/variável; chave de produção usada em teste; política de chave com `*`; em `P2`/`P3`, administração e uso na mesma identidade. PARTIAL quando há KMS mas sem separação por finalidade/ambiente (em `P1`, só a separação de ambiente é exigida).
- **Gates:** G1, G4, G7
- **Referências:** NIST SP 800-57 Part 1 Rev. 5; NIST SP 800-53 Rev. 5 (SC-12, SC-13); CIS Controls v8.1 (3.11)

#### DAT-008 — Ciclo de vida de chaves: rotação, revogação, backup e destruição
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todas as chaves de DAT-007.
- **Requisito:** Definir por tipo de chave o criptoperíodo (rotação automática anual ou menor para chaves de proteção de dados em `P2`/`P3`, segundo a política de risco), o procedimento de rotação sem indisponibilidade (nova versão cifra, versões anteriores só decifram até o recifrar) e o procedimento de revogação por comprometimento. Manter recuperação das chaves (*backup* de material de chave sob controle de dois responsáveis ou duplo controle do KMS, `P2`/`P3`) e teste anual de recuperação. Destruição de chave só após período de espera/desativação (mínimo de 7 dias, ou o mínimo do serviço), confirmação de que nenhum dado ativo ou backup depende dela, e registro; destruição deliberada para *crypto-shredding* segue DAT-017. A rotação automática do KMS é **configuração** aprovada uma vez via T07 e executada pelo sistema (DEC-035), sem aprovação permanente para o agente; rotação manual ou destruição de chave em produção é ação `ACT-6`, executada por pessoa salvo nomeação expressa do agente no T07.
- **Verificação:** ACT-1: ler política de ciclo de vida, agendas de rotação e registros de rotações anteriores; ACT-2 (autorização escrita): consultar o estado de rotação automática e a data da última rotação das chaves; teste de rotação de chave de teste e decifragem de dados antigos: ACT-5 em homologação (executado pelo responsável técnico, com T09) e o agente revisa o registro (ACT-1); a execução em produção é mudança `ACT-6` fora da Verificação deste requisito.
- **Evidência:** Política com criptoperíodos (E1); saída redigida de estado/ data de rotação por chave (E2); registro do teste de rotação e de recuperação em homologação (E3 em `P2`/`P3`).
- **PASS:** Toda chave tem criptoperíodo, rotação automática ou agendada em dia, recuperação testada no último ano e procedimento de revogação documentado.
- **FAIL:** Chave sem rotação além do criptoperíodo definido; ausência de recuperação testada; destruição sem período de espera ou sem checar dependências. PARTIAL quando a rotação existe mas o teste de decifragem de dados antigos não foi feito.
- **Gates:** G5, G6, G7
- **Referências:** NIST SP 800-57 Part 1 Rev. 5 (criptoperíodos, ciclo de vida); NIST SP 800-53 Rev. 5 (SC-12); OWASP Key Management Cheat Sheet

#### DAT-009 — Separação de funções e registro de uso de chaves
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Ambientes com KMS/HSM e chaves de dados `Confidencial`/`Restrito` ou de assinatura.
- **Requisito:** Separar as funções de administrador de chaves (criar, rotacionar, desabilitar, alterar política), usuário de chaves (cifrar/decifrar/assinar via identidade da carga de trabalho) e administrador de dados/plataforma; impedir que a mesma identidade humana acumule administração de chave e acesso a dados decifrados. Habilitar log de auditoria de todas as operações de chave (criação, uso, mudança de política, desabilitação, agendamento de exclusão) em armazenamento protegido e enviar ao monitoramento (M14), com alertas para desabilitação/exclusão de chave, alteração de política e uso fora do padrão (volume, origem, horário). Exigir aprovação de segunda pessoa para alterações de política e exclusão (ver M04 para o modelo organizacional de SoD).
- **Verificação:** ACT-1 (export fornecido) ou ACT-2 (consulta read-only autorizada): comparar papéis/grupos com acesso administrativo e com permissões de uso; ler configuração de logging do KMS e regras de alerta; ACT-3 (com T12, em homologação): usar conta de administrador de chaves de teste para tentar decifrar um dado de teste e confirmar a recusa.
- **Evidência:** Matriz de funções versus permissões (E2); configuração de logs e regras de alerta (E2); registro do teste negativo (E3).
- **PASS:** Nenhuma identidade humana acumula as funções conflitantes; logs de uso de chaves ativos e com alerta para eventos críticos; teste negativo recusado.
- **FAIL:** Identidade com administração e uso simultâneos; log de chaves desativado; ausência de alerta para exclusão/desabilitação de chave. PARTIAL quando logs existem sem alertas.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-57 Part 2 Rev. 1 (registro: REF-133, não verificado nesta construção); NIST SP 800-53 Rev. 5 (AC-5, AU-2); CIS Controls v8.1 (8)

#### DAT-010 — Inventário criptográfico (CBOM) e agilidade criptográfica
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema que use criptografia; em `P1`, inventário simplificado.
- **Requisito:** Manter inventário de uso de criptografia (CBOM; em `P1`, uma tabela) com: onde (componente), para quê (trânsito, repouso, assinatura, troca de chaves), algoritmo, tamanho de chave, biblioteca/serviço, proprietário, vida útil do dado protegido e data-alvo de revisão. Projetar para trocar algoritmos sem reescrever sistemas: algoritmo e versão da chave identificados nos metadados do dado cifrado/assinado, parâmetros em configuração (não em constantes espalhadas), sem tamanhos fixos incompatíveis com algoritmos futuros e testes que cubram mais de uma versão. Em `P2`/`P3`, marcar dados com vida útil > 10 anos e usos de RSA/ECC de longa duração (certificados raiz, assinatura de firmware, arquivos) como prioridade de migração pós-quântica e manter o plano de migração (DAT-C03 para troca híbrida). Revisar o inventário a cada mudança relevante e ao menos anualmente.
- **Verificação:** ACT-1: ler o CBOM e confrontar com busca no código e IaC (e, com consulta ACT-2 autorizada, certificados/chaves do KMS) para localizar ao menos três usos criptográficos não registrados; revisar o formato de dado cifrado quanto a identificação de algoritmo/versão.
- **Evidência:** CBOM/tabela de uso criptográfico (E1/E2); relatório da conferência por amostragem (E2).
- **PASS:** Inventário cobre os usos descobertos na amostra, formatos de dados identificam algoritmo/versão e, em `P2`/`P3`, existe plano com prioridades e responsáveis.
- **FAIL:** Uso criptográfico relevante fora do inventário; algoritmo codificado de forma fixa sem identificação de versão em dados de longa vida. PARTIAL quando o CBOM existe sem plano de migração em `P2`/`P3`.
- **Gates:** G1, G3, G7
- **Referências:** NIST PQC (FIPS 203, 204, 205; NIST IR 8547 final (depreciação após 2030, proibição após 2035 dos algoritmos vulneráveis)); CycloneDX CBOM; NIST SP 800-57 Part 1 Rev. 5; CISA/NSA/NIST guia de migração para criptografia pós-quântica

#### DAT-011 — Segredos em cofre, nunca em código, imagens ou arquivos versionados
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Senhas de serviço, *tokens* de API, chaves de acesso, certificados privados, *connection strings*, chaves de assinatura e qualquer credencial não humana.
- **Requisito:** Armazenar segredos em cofre ou gerenciador de segredos (Vault/OpenBao, AWS Secrets Manager, Azure Key Vault, Google Secret Manager ou o recurso nativo da plataforma de implantação) e injetá-los em tempo de execução por identidade de carga de trabalho; proibir segredos em código-fonte, arquivos `.env` ou de configuração versionados, imagens de contêiner/camadas, *build args*, artefatos, logs, tickets e chats. Permitir `.env` apenas local e ignorado pelo controle de versão, com valores de desenvolvimento sem poder em outros ambientes. Segredos distintos por ambiente. Detecção em repositórios e pipelines é de M12; este requisito exige que, ao detectar um segredo exposto, se aplique DAT-013.
- **Verificação:** ACT-2 (execução local de *secret scanning* autorizada; nunca validar ativamente o segredo encontrado): busca por padrões de segredo em árvore e histórico do repositório e em camadas de imagem (resultados redigidos); ACT-1: ler manifestos/IaC para ver como segredos são injetados; confirmar que `.env` está ignorado.
- **Evidência:** Relatório redigido de busca (sem valores) (E2); diagrama/descrição da injeção de segredos (E1/E2).
- **PASS:** Nenhum segredo ativo no código, histórico recente, imagens ou configurações versionadas; injeção por cofre/identidade; segredos separados por ambiente.
- **FAIL:** Segredo ativo encontrado em repositório, imagem ou artefato (achado `Crítico`/`Alto` conforme o poder da credencial); mesma credencial em produção e outro ambiente. PARTIAL quando, em `P2`/`P3`, segredos estão em variáveis de ambiente da plataforma sem cofre. Em `P1`, o gerenciador de segredos da plataforma (incluindo variáveis/segredos da plataforma com acesso restrito e rotação documentada) é `PASS`.
- **Gates:** G2, G3, G6, G7
- **Referências:** OWASP Secrets Management Cheat Sheet; NIST SP 800-53 Rev. 5 (IA-5); CWE-798; OWASP Non-Human Identities Top 10

#### DAT-012 — Segredos de curta duração, menor privilégio e rotação
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Credenciais de bancos, filas, APIs de terceiros, *tokens* de CI e contas de serviço.
- **Requisito:** Preferir credenciais dinâmicas ou de curta duração (credenciais de banco geradas sob demanda, *tokens* federados por OIDC/identidade de carga de trabalho com validade em minutos/horas) a segredos estáticos; quando estáticos forem inevitáveis, registrar proprietário, escopo mínimo, data de criação e prazo de rotação (máximo de 90 dias em `P2`/`P3` para credenciais de produção e 180 dias em `P1`, salvo exceção; DAT-012 é dono dos prazos padrão de rotação, e M04 PAM-015 pode apenas ser mais estrito para identidade não humana privilegiada, caso em que prevalece o prazo mais curto; M03 IAM-017 referencia este prazo) e rotacionar de forma automatizada quando o cofre ou o serviço permitir. Cada credencial deve ser exclusiva por aplicação/finalidade (sem credencial compartilhada entre serviços) e com permissões mínimas. Rotação de segredo em produção é `ACT-6`.
- **Verificação:** ACT-1: inventário de segredos fornecido (idade, proprietário, escopo); ACT-2 (autorização escrita): consulta read-only de metadados do cofre (sem ler valores) de último uso e rotação; teste de rotação de um segredo não crítico: ACT-5 em homologação, executado pelo responsável, e o agente revisa o registro (ACT-1).
- **Evidência:** Inventário de segredos sem valores, com idade e escopo (E2); registro de rotação testada em homologação (E3 em `P2`/`P3`).
- **PASS:** Todos os segredos estáticos estão dentro do prazo de rotação, têm proprietário e escopo mínimo, e credenciais de banco/serviço de `P2`/`P3` são dinâmicas ou rotacionadas automaticamente.
- **FAIL:** Segredo além do prazo sem exceção; credencial compartilhada por vários serviços; credencial com privilégios administrativos usada por aplicação. PARTIAL quando a rotação é manual mas documentada e dentro do prazo.
- **Gates:** G5, G6, G7
- **Referências:** NIST SP 800-53 Rev. 5 (IA-5); OWASP Secrets Management Cheat Sheet; HashiCorp Vault e OpenBao (documentação de segredos dinâmicos); OWASP Non-Human Identities Top 10

#### DAT-013 — Playbook de vazamento de segredo e de chave
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo sistema com segredos ou chaves; ao detectar exposição por varredura, relatório externo, incidente ou achado da própria análise.
- **Requisito:** Manter *playbook* com a ordem **revogar → rotacionar → investigar → registrar**: (1) revogar ou desabilitar a credencial/chave exposta imediatamente, pelo caminho emergencial de `autorizacao-mudancas.md` §8; (2) emitir nova credencial e atualizar consumidores; (3) investigar o uso entre a exposição e a revogação usando logs de acesso do serviço e do cofre/KMS (M14), avaliando dados acessados e a necessidade de notificação (M16); (4) registrar incidente (T13), causa-raiz e correção do canal que permitiu a exposição. Remover o segredo do repositório não substitui a revogação (reescrita de histórico é complementar). Nunca usar o segredo encontrado para "testar" se ainda funciona (regra em evidências-estados). Revogação/rotação em produção para contenção é ação `ACT-6` emergencial e segue `autorizacao-mudancas.md` §8: o gatilho é confirmado pelo responsável/comandante (nunca pelo agente); cada execução exige ordem do comandante do incidente ou do aprovador emergencial designado, registrada no T13, e T07 retroativo em até 1 dia útil. O *playbook* pode pré-designar o aprovador emergencial, mas não constitui autorização permanente; o agente prepara e recomenda, e executa em produção somente com ordem explícita nomeando-o.
- **Verificação:** ACT-1: ler o *playbook* e o registro de pelo menos um exercício ou incidente real dos últimos 12 meses; conferir contatos, designação do aprovador emergencial e o tempo medido de revogação.
- **Evidência:** *Playbook* aprovado (E1); relatório de exercício ou incidente com horários de detecção, revogação e rotação (E1/E2 em `P1`; E3 em `P2`/`P3`: exercício ou incidente real que demonstre a revogação efetiva e a credencial antiga recusada).
- **PASS:** *Playbook* existe, aponta responsáveis e canais, e o tempo de revogação medido no exercício está dentro da meta definida (ex.: ≤ 4 horas para credenciais de produção em `P2`/`P3`).
- **FAIL:** Ausência de *playbook*; exercício sem revogação (apenas remoção do arquivo); segredo exposto mantido ativo após detecção. PARTIAL quando existe *playbook* sem exercício realizado.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-61 Rev. 3; OWASP Secrets Management Cheat Sheet; NIST SP 800-53 Rev. 5 (IR-4)

#### DAT-014 — Tokenização, mascaramento e pseudonimização por finalidade
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Sistemas que exibem, exportam ou processam campos `Confidencial`/`Restrito` (documentos pessoais, cartões, contas, saúde) em telas, relatórios, logs, analytics ou integrações.
- **Requisito:** Aplicar, por finalidade, o método mais forte compatível: não coletar/armazenar o campo; tokenizar (substituir por *token* sem relação matemática reversível, mapeamento em cofre isolado com controle de acesso próprio); mascarar na exibição (ex.: últimos 4 dígitos) e em logs; pseudonimizar com HMAC/chave separada dos dados (ou ID aleatório) quando a correlação for necessária, mantendo a chave/tabela de reidentificação em local e com acesso distintos (decisões de base legal e anonimização em M16). Documentar quais papéis podem ver o dado em claro e registrar cada revelação de dado `Restrito`. Hash simples e sem chave de dados de baixa entropia (CPF, telefone) não é considerado pseudonimização suficiente.
- **Verificação:** ACT-1: revisar telas, relatórios, esquemas de analytics e logs por campos sensíveis em claro; ler o desenho do cofre de tokens; ACT-3 (com T12, em homologação com dados sintéticos): verificar com conta sem permissão que o campo retorna mascarado.
- **Evidência:** Matriz campo × finalidade × método (E1); amostra redigida de logs/relatórios (E2); teste positivo e negativo de revelação (E3).
- **PASS:** Campos `Restrito` não aparecem em claro fora dos papéis autorizados, logs e analytics não contêm o dado em claro e a reidentificação exige chave/cofre separado.
- **FAIL:** Campo `Restrito` em claro em logs, analytics ou exportação irrestrita; "pseudonimização" por hash simples de identificador de baixa entropia. PARTIAL quando o mascaramento existe na UI mas não em logs/exportações.
- **Gates:** G2, G5, G7
- **Referências:** OWASP Logging Cheat Sheet; PCI DSS v4.0.1 (3.4, quando aplicável); LGPD (arts. 12 e 13); NIST SP 800-53 Rev. 5 (SI-12, PM-25)

#### DAT-015 — Dados mascarados ou sintéticos fora de produção
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Ambientes de desenvolvimento, teste, homologação, treinamento, demonstração e analytics que não sejam produção.
- **Requisito:** Proibir cópia de dados reais `Confidencial`/`Restrito` e de dados pessoais para ambientes não produtivos; usar dados sintéticos ou dados de produção mascarados/anonimizados por processo automatizado, aprovado e executado dentro do ambiente de produção ou de uma zona de preparação protegida antes de qualquer cópia. Aplicar a ambientes não produtivos as mesmas regras de acesso mínimo e de criptografia quando houver exceção formal (T10) com dados reais, prazo e exclusão ao fim. Credenciais, chaves e certificados de produção nunca são copiados para outros ambientes (a separação de identidades e credenciais por ambiente é verificada em M12 DSO-015; aqui vale a proibição de cópia). Este requisito é o dono do tópico "dados de produção fora de produção" (DEC-031); M04 PAM-014, M02 TMA-010 e M12 DSO-015 o referenciam.
- **Verificação:** ACT-1: ler procedimentos e *scripts* de refresh/cópia de dados; ACT-2 (read-only, ambiente não produtivo, autorização escrita que cubra expressamente a inspeção de conteúdo): amostrar poucos registros para detectar padrões reais (e-mails de domínio real, formato de documento válido) em campos pessoais, com saída apenas em contagens e metadados; confirmar mascaramento.
- **Evidência:** Procedimento de geração/mascaramento e registro da última execução do processo automatizado (E1/E2); relatório redigido da amostragem de cada ambiente não produtivo da amostra (E2; em `P2`/`P3`, E3 com a amostragem negativa: nenhum padrão real encontrado após o último *refresh*).
- **PASS:** Em todos os ambientes não produtivos da amostra (todos os perfis, `P1` a `P3`), os dados são apenas sintéticos ou mascarados por processo automatizado e aprovado, a amostragem não encontra padrões reais, e nenhuma credencial, chave ou certificado de produção foi encontrado.
- **FAIL:** Dados pessoais ou sensíveis reais em ambiente não produtivo sem `EXC-` vigente; cópia de produção sem passar pelo processo de mascaramento; reaproveitamento de segredos de produção; ausência de procedimento documentado. PARTIAL quando o mascaramento cobre parte dos campos ou há processo sem registro de execução.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (SA-3(2), SI-12(1)); OWASP ASVS 5.0 (Data Protection); ISO/IEC 27002:2022 (8.33)

#### DAT-016 — Integridade de dados críticos
- **Nível:** OBRIGATÓRIO
- **Perfis:** P2, P3
- **Aplicabilidade:** Dados cuja alteração indevida cause fraude, perda financeira, dano a pessoas ou decisão errada (saldos, ordens, receitas, configurações de segurança, trilhas de auditoria, artefatos de release).
- **Requisito:** Identificar os dados críticos de integridade no inventário e proteger com: restrição de escrita por menor privilégio; validações no servidor e restrições de integridade no armazenamento; *hash chain*, assinatura (Ed25519/ECDSA P-256+) ou HMAC com chave em KMS para registros de auditoria, artefatos e mensagens que precisem de não repúdio ou detecção de adulteração; verificação periódica automatizada (no mínimo mensal em `P2`, semanal em `P3`) com alerta em divergência; uso de armazenamento com versionamento/imutável para trilhas (cópias imutáveis em M15). Hash sem chave não vale como prova de integridade contra um adversário que altera também o hash.
- **Verificação:** ACT-1: ler desenho e identificar os dados críticos e o mecanismo; ACT-2: rodar o verificador de integridade existente em modo read-only e inspecionar o último relatório; ACT-3 (com T12, em homologação): alterar um registro de teste fora do caminho legítimo e confirmar detecção e alerta.
- **Evidência:** Lista de dados críticos e controle aplicado (E1); relatório do verificador (E2); teste negativo de adulteração detectada (E3).
- **PASS:** Cada dado crítico tem controle de integridade, o verificador roda na periodicidade e a adulteração de teste foi detectada.
- **FAIL:** Dado crítico sem controle de integridade ou com verificação nunca executada; adulteração de teste não detectada. PARTIAL quando há controle sem verificação periódica.
- **Gates:** G1, G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (SI-7, AU-10); OWASP ASVS 5.0 (Data Protection); NIST SP 800-92 (proteção de logs)

#### DAT-017 — Retenção técnica, exclusão segura e *crypto-shredding*
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Todo armazenamento, incluindo cópias derivadas (réplicas, caches, índices, *data lakes*, logs, backups) de dados cujo prazo de retenção expirou ou cuja exclusão foi determinada.
- **Requisito:** Implementar a retenção técnica determinada por M16 (e por obrigações legais de GOV) com: mecanismo automatizado de expiração/exclusão (TTL, jobs de purge, regras de ciclo de vida do *bucket*); propagação da exclusão para cópias derivadas e comunicação a terceiros processadores conforme contrato; e, quando a exclusão física não for viável (backups imutáveis, mídia em nuvem), *crypto-shredding*: cifrar o dado com DEK exclusiva do conjunto/*tenant* e destruir a DEK (e todas as suas cópias) segundo DAT-008. Registrar cada exclusão em lote ou destruição de chave (o que, quando, quem aprovou, resultado), sem registrar o conteúdo. Destruição de chave e exclusão em produção são `ACT-6` com ponto ⛔ PARE.
- **Verificação:** ACT-1: ler regras de retenção/purge e registros de execução; ACT-2: consulta read-only por registros com idade acima do prazo (contagem, sem extrair conteúdo) em amostra de armazenamentos, incluindo caches/índices; verificar com a política de backup quando backups guardam dados excluídos.
- **Evidência:** Regras de retenção/TTL e logs de execução do purge (E2); contagem de registros vencidos (E2); registro de destruição de chave com aprovação (E2).
- **PASS:** Não há registros vencidos além da tolerância definida nos armazenamentos da amostra, a exclusão chega às cópias derivadas e a destruição de chaves é registrada e aprovada.
- **FAIL:** Dados vencidos persistem sem justificativa; exclusão não propaga para réplica/índice/log; destruição de chave sem registro de aprovação. PARTIAL quando o purge existe apenas para o armazenamento principal.
- **Gates:** G5, G6, G7
- **Referências:** NIST SP 800-88 Rev. 2 (descarte lógico e criptográfico); LGPD (art. 15 e 16); NIST SP 800-57 Part 1 Rev. 5 (destruição de chaves); GDPR (art. 17)

#### DAT-018 — Sanitização de mídia e de volumes ao descartar ou reaproveitar
- **Nível:** OBRIGATÓRIO
- **Perfis:** P1, P2, P3
- **Aplicabilidade:** Discos, SSDs, dispositivos móveis, mídias removíveis, volumes e *snapshots* de nuvem, equipamentos devolvidos por leasing/garantia e hardware reciclado.
- **Requisito:** Definir o método de sanitização (*Clear*, *Purge* ou *Destroy*, conforme NIST SP 800-88) por nível de classificação e tipo de mídia e exigir registro por ativo (identificação, método, data, responsável, verificação). Para armazenamento em nuvem, usar exclusão do recurso com criptografia ativa e destruição de chaves (*cryptographic erase*) e exclusão de *snapshots*/cópias. Dispositivos com dados `Restrito` só deixam a organização após *Purge* ou *Destroy* verificado, ou com criptografia total comprovada e chave destruída. O descarte físico e a cadeia de custódia de equipamentos são de M19.
- **Verificação:** ACT-1: ler o procedimento e uma amostra de certificados/registros de sanitização dos últimos 12 meses; cruzar ativos baixados no inventário (T02) com os registros.
- **Evidência:** Procedimento e matriz classificação × método (E1); registros de sanitização por ativo (E1/E2).
- **PASS:** Todo ativo baixado da amostra possui registro de sanitização compatível com o nível de dados e verificado.
- **FAIL:** Ativo baixado sem registro; método abaixo do exigido para o nível; volume/*snapshot* de nuvem remanescente. PARTIAL quando os registros existem sem verificação da sanitização.
- **Gates:** G6, G7
- **Referências:** NIST SP 800-88 Rev. 2; NIST SP 800-53 Rev. 5 (MP-6); CIS Controls v8.1 (3.5)

## 5. Recomendações condicionais

#### DAT-C01 — BYOK/HYOK e controle de chaves pelo cliente
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Exigência contratual, regulatória ou de risco para que a organização (ou seu cliente) controle o material ou a revogação das chaves do provedor de nuvem/SaaS; ou ameaça que inclua o operador do provedor.
- **Requisito:** Escolher o modelo por risco: chaves gerenciadas pelo provedor (padrão), chaves do cliente no KMS do provedor (CMEK), BYOK (importação de material do cliente) ou HYOK/*external key manager* (chave fora do provedor). Registrar o impacto operacional (disponibilidade depende do KMS externo, latência, funcionalidades indisponíveis com HYOK), o plano de continuidade para indisponibilidade da chave e o procedimento de revogação do acesso do provedor (*kill switch*), testado em homologação.
- **Verificação:** ACT-1: ler a decisão registrada, o desenho e o plano de continuidade; ACT-2 (autorização escrita): confirmar que o recurso usa a chave do cliente e que a política de chave permite a revogação.
- **Evidência:** Decisão registrada com análise de risco (E1); configuração do recurso apontando para a chave do cliente (E2).
- **PASS:** Modelo escolhido está implementado conforme a decisão e o plano de indisponibilidade foi testado.
- **FAIL:** Decisão não registrada com gatilho presente, ou chave não sob o controle requerido. PARTIAL quando o teste de revogação não foi feito.
- **Gates:** G1, G4
- **Referências:** NIST SP 800-57 Part 1 Rev. 5; CSA Cloud Controls Matrix v4 (CEK); documentação dos KMS dos provedores

#### DAT-C02 — Módulos criptográficos validados (FIPS 140-3)
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Exigência regulatória ou contratual (governo, financeiro, saúde em certas jurisdições) de módulos validados FIPS 140-3 (ou equivalente local).
- **Requisito:** Identificar os módulos que protegem as chaves e executam a criptografia (HSM, KMS, bibliotecas do SO/runtime), confirmar o certificado de validação vigente e o nível exigido, operar no modo aprovado e restringir os algoritmos aos validados. Registrar fornecedor, número do certificado, versão do módulo e a data de expiração para acompanhamento. Não alegar conformidade da aplicação por usar módulo validado: a validação é do módulo.
- **Verificação:** ACT-1: ler certificados/declarações do fornecedor e configuração do modo FIPS; ACT-2 (autorização escrita): consulta read-only que confirme o modo ativo (ex.: política FIPS do SO/runtime/serviço).
- **Evidência:** Lista de módulos com número de certificado e status (E1); saída redigida que confirma modo aprovado (E2).
- **PASS:** Todos os módulos do escopo têm validação FIPS 140-3 ativa e operam em modo aprovado. Certificado FIPS 140-2 passou à lista histórica do CMVP em setembro de 2026 (confirmar no CMVP): validação 140-2 histórica exige `EXC-` e plano de migração.
- **FAIL:** Módulo sem validação vigente ou em modo não aprovado dentro do escopo exigido. PARTIAL quando a validação está em tramitação com plano.
- **Gates:** G1, G3, G7
- **Referências:** FIPS 140-3; NIST CMVP (lista de módulos validados); NIST SP 800-53 Rev. 5 (SC-13)

#### DAT-C03 — Troca de chaves híbrida e migração pós-quântica
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Dados com vida útil de sigilo longa (≥ 10 anos), tráfego exposto a captura passiva de longo prazo, ou exigência regulatória/contratual de preparação pós-quântica; ou existência de plataforma que ofereça suporte maduro.
- **Requisito:** Com base no CBOM (DAT-010), elaborar plano de migração com marcos e responsáveis que cubra: (1) troca de chaves híbrida (clássica + KEM pós-quântico baseado em ML-KEM, FIPS 203) em canais TLS/VPN onde o suporte do fornecedor for estável; (2) assinaturas pós-quânticas (ML-DSA, FIPS 204; SLH-DSA, FIPS 205) priorizando usos de longa duração (raízes de confiança, assinatura de firmware/artefatos); (3) manter agilidade para substituição de algoritmos e testes de interoperabilidade; (4) rever o plano quando houver nova orientação do NIST ou de autoridade nacional. Não implementar algoritmos pós-quânticos por conta própria (DAT-006): usar apenas bibliotecas e serviços que os suportem formalmente. Registrar a incerteza de suporte e de requisitos de desempenho/tamanho.
- **Verificação:** ACT-1: ler o plano, o CBOM e as decisões por sistema; ACT-2 (autorização escrita): verificar o suporte do endpoint/biblioteca a *key exchange* híbrido por inspeção de configuração (poucos handshakes a *endpoints* próprios).
- **Evidência:** Plano de migração com prioridades (E1); configuração/handshake que mostra o grupo híbrido nos canais escolhidos (E2).
- **PASS:** Existe plano atualizado, os canais piloto usam o esquema híbrido e os usos de longa duração têm data-alvo.
- **FAIL:** Gatilho presente sem plano; implementação própria de algoritmo pós-quântico. PARTIAL quando o plano existe sem canal piloto.
- **Gates:** G1, G7
- **Referências:** FIPS 203; FIPS 204; FIPS 205; NIST PQC project; NIST IR 8547 (transição; final, 2026-10)

#### DAT-C04 — DLP, controle de saída de dados e monitoramento de exfiltração
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Existência de dados `Confidencial`/`Restrito` em escala, requisito regulatório de prevenção de vazamento, ou canais de exportação (e-mail, armazenamento externo, SaaS de colaboração, exportações em massa de aplicação).
- **Requisito:** Implantar DLP proporcional: detectores de padrões e rótulos de classificação nos canais de maior risco (e-mail, armazenamento em nuvem, endpoints, repositórios de código e exportações), começando em modo de monitoramento e evoluindo para bloqueio após medição de falsos positivos; limites e alertas para exportação em massa pela aplicação; revisão das regras e dos alertas a cada trimestre; tratamento de exceções por proprietário do dado. Declarar os limites: DLP não detecta dado cifrado/ofuscado nem canais não cobertos.
- **Verificação:** ACT-1: ler políticas DLP e relatórios de alertas; ACT-3 (com T12, em homologação, com dados sintéticos): enviar um dado de teste rotulado por um canal coberto e confirmar o alerta ou bloqueio.
- **Evidência:** Políticas e cobertura de canais (E1/E2); relatório de alertas e resultados do teste (E3).
- **PASS:** Canais prioritários cobertos, alertas triados no prazo e teste positivo registrado.
- **FAIL:** Gatilho presente sem DLP ou sem decisão registrada; alertas sem triagem. PARTIAL quando só alguns canais estão cobertos.
- **Gates:** G5, G7
- **Referências:** NIST SP 800-53 Rev. 5 (SC-7, SI-4); CIS Controls v8.1 (3.13); ISO/IEC 27002:2022 (8.12)

#### DAT-C05 — Criptografia em nível de campo ou no cliente (E2EE) para dados de maior risco
- **Nível:** CONDICIONAL
- **Perfis:** P2, P3
- **Aplicabilidade:** Ameaça que inclua administradores de banco/plataforma, *tenants* que exigem isolamento criptográfico, dados `Restrito` com alto impacto, ou promessa de produto de que o operador não lê o conteúdo.
- **Requisito:** Aplicar criptografia de campo/aplicação com DEK por *tenant* ou por registro, ou E2EE com chaves sob controle do cliente final, registrando as consequências: busca e ordenação limitadas (considerar *blind index* com HMAC ou criptografia pesquisável apenas com análise de vazamento de padrões), recuperação de chaves do usuário e restrições a processamento no servidor. Usar bibliotecas de envelope/E2EE maduras (DAT-006) e rotular os campos cifrados no esquema.
- **Verificação:** ACT-1: ler esquema, código e fluxo de chaves; ACT-2 (autorização escrita, ambiente não produtivo, dados de teste): consultar diretamente o armazenamento e confirmar que os campos aparecem cifrados.
- **Evidência:** Desenho do fluxo de chaves (E1); amostra redigida do armazenamento com campos cifrados (E2).
- **PASS:** Campos escolhidos aparecem cifrados no armazenamento, a chave não está acessível ao administrador do armazenamento e a recuperação foi testada.
- **FAIL:** Campo previsto como cifrado em claro, ou chave acessível ao operador contra a promessa.
- **Gates:** G1, G5
- **Referências:** OWASP Cryptographic Storage Cheat Sheet; Google Tink (envelope encryption); NIST SP 800-57 Part 1 Rev. 5

#### DAT-C06 — HSM dedicado e cerimônias de chaves para raízes de confiança
- **Nível:** CONDICIONAL
- **Perfis:** P3
- **Aplicabilidade:** Operação de autoridade certificadora interna, assinatura de código/firmware/documentos com valor legal, chaves raiz de longa duração ou exigência regulatória de HSM dedicado.
- **Requisito:** Gerar e manter chaves raiz em HSM dedicado (ou serviço de HSM de locatário único) com cerimônia de geração roteirizada, presença de pelo menos duas pessoas autorizadas (duplo controle e conhecimento dividido), registro assinado do evento, armazenamento offline das cópias de recuperação em locais separados, e testes anuais de recuperação. Chaves operacionais de assinatura emitidas sob a raiz têm validade curta e uso restrito a *pipelines* autorizados (assinatura e proveniência em M13/M12). A geração e destruição ocorrem sob ⛔ PARE.
- **Verificação:** ACT-1: ler roteiro e registros de cerimônias, inventário de HSM e autorizações; confirmar locais e custodiantes das cópias.
- **Evidência:** Registros assinados de cerimônia e teste de recuperação (E1/E2).
- **PASS:** Cerimônias registradas, duplo controle verificado e recuperação testada no último ano.
- **FAIL:** Chave raiz sem duplo controle ou sem cópia recuperável; cerimônia não registrada.
- **Gates:** G1, G6, G7
- **Referências:** NIST SP 800-57 Part 1 Rev. 5; NIST SP 800-57 Part 2 Rev. 1; FIPS 140-3

## 6. Procedimentos passo a passo

### 6.1 Secure Build

1. **Classificar e mapear (ACT-0/ACT-1).** Com o intake (T01), listar conjuntos de dados, atribuir nível (DAT-001) e registrar fluxos e proprietários no inventário (DAT-002, T02), alinhado ao registro de tratamento de M16. Artefato: T02.
2. **Escolher criptografia e algoritmos (ACT-0).** Aplicar a lista de DAT-005 e as bibliotecas de DAT-006; definir criptografia em trânsito (DAT-003; detalhes TLS em M10) e em repouso (DAT-004). Artefato: CBOM inicial (DAT-010).
3. **Desenhar chaves (ACT-0/ACT-4).** Definir hierarquia, finalidades e separação de ambientes (DAT-007), criptoperíodos e funções (DAT-008, DAT-009); declarar chaves e políticas no IaC. Artefato: tabela de chaves.
4. **Desenhar segredos (ACT-4).** Escolher cofre/identidade de carga de trabalho; usar credenciais dinâmicas/curta duração (DAT-011, DAT-012); proibir segredos no repositório e ativar detecção (M12). Artefato: inventário de segredos sem valores.
5. **Tokenizar/mascarar e preparar dados de teste (ACT-4).** Definir método por campo (DAT-014) e geração de dados sintéticos (DAT-015). Artefato: matriz campo × método.
6. **Definir retenção, integridade e descarte (ACT-4).** Configurar TTL/purge, verificadores de integridade e procedimentos de sanitização (DAT-016, DAT-017, DAT-018).
7. **Testar em não produção (ACT-3 com T12, homologação).** Testes positivos e negativos de TLS, criptografia, rotação de chave/segredo, mascaramento e integridade; registrar evidências (T11).
8. **⛔ PARE antes de produção.** Antes de qualquer criação/rotação/destruição de chave ou segredo em produção (ACT-6), obter T07 e T08 aprovados, janela e critérios de parada; só então executar e validar.
9. **Registrar o gate (G1/G5/G6).** Emitir decisão com estados `PASS/FAIL/PARTIAL/NOT_TESTED` conforme [gates.md](../core/gates.md).

### 6.2 Assess & Harden

1. **Descobrir (ACT-1).** Obter listagens de armazenamentos, chaves, segredos (somente metadados) e bibliotecas criptográficas; construir o inventário e o CBOM de linha de base.
2. **Medir (ACT-1/ACT-2).** Para cada requisito, coletar evidência `E2` por consulta read-only autorizada (atributos de criptografia, políticas de chave, idade de segredos, algoritmos). Confirmar o direito de uso e o escopo (G0). Nunca ler valores de segredos, nem usar segredos encontrados.
3. **Tratar segredo exposto de imediato.** Se houver segredo ativo exposto, registrar achado `F-` e acionar DAT-013; a revogação em produção segue o caminho emergencial de `autorizacao-mudancas.md` §8 (ordem do comandante, T13 e T07 retroativo). Não "testar" a credencial.
4. **Priorizar (ACT-0).** Calcular severidade com [risco-excecoes.md](../core/risco-excecoes.md); priorizar: segredos expostos, dados `Restrito` sem criptografia, chaves sem separação de funções, algoritmos proibidos, depois melhorias de agilidade e PQC. Artefatos: T05, T04, T06.
5. **⛔ PARE: aprovação do plano.** Obter aprovação humana do plano de remediação (T06) antes de qualquer mudança em homologação/produção, em especial: ativar criptografia em armazenamento existente (pode exigir recriar/recifrar), rotacionar chaves/segredos, alterar políticas de chave e destruir chaves.
6. **Corrigir (ACT-4/ACT-5/ACT-6).** Em dev/homologação primeiro; em produção com T07, T08 (inclui plano de recuperação da chave anterior), janela e critérios de parada.
7. **Revalidar (ACT-1/ACT-2/ACT-3).** Repetir verificações positivas e negativas, atualizar o inventário/CBOM e fechar achados com evidência (T11).
8. **Operar (G7).** Agendar revisões: rotação, idade de segredos, validade de módulos FIPS, inventário e plano pós-quântico.

## 7. Ferramentas de verificação possíveis

| Categoria | Exemplos (sem endosso) | Classe de ação | Observações e limites |
|---|---|---|---|
| KMS e cofres | AWS KMS/Secrets Manager, Azure Key Vault, Google Cloud KMS/Secret Manager, HashiCorp Vault, OpenBao | ACT-2 (metadados read-only); mudanças ACT-5/ACT-6 | Listar chaves/políticas/rotação; nunca ler valores de segredos para evidência |
| Auditoria de configuração cloud | Prowler, ScoutSuite, Cloud Custodian (modo relatório), consultas CSPM | ACT-2 | Requer autorização do proprietário e credencial somente leitura; cobertura depende do provedor |
| Busca de algoritmos e cripto | Semgrep/CodeQL com regras de criptografia, `grep` direcionado, CryptoGuard-like | ACT-2 (execução de SAST pelo agente); ACT-1 (leitura de resultado ou código fornecido) | Falsos positivos; não prova uso correto de modos/nonce |
| Descoberta de segredos | gitleaks, trufflehog (com verificação ativa desligada, ex.: `--no-verification`; a validade é confirmada pelo dono do segredo — PRH-10), detect-secrets (execução local, resultados redigidos) | ACT-2 (execução pelo agente); ACT-1 (relatório fornecido) | Detecção contínua em CI é de M12; não validar credenciais encontradas |
| CBOM e inventário criptográfico | CycloneDX (CBOM), ferramentas de descoberta cripto em código/binários, inventário de certificados | ACT-1/ACT-2 | Cobertura de binários e de dados em repouso é parcial |
| Teste de TLS e conexões | `openssl s_client`, testssl.sh, verificação de clientes de banco | ACT-2 (handshake em *endpoints* próprios); ACT-3 com T12 (conexão em texto claro que deve ser recusada) | Poucas requisições; configuração detalhada é de M10 |
| Classificação e descoberta de dados | Macie, Purview, Google Sensitive Data Protection, scanners de PII em modo amostra | ACT-2 | Leem o **conteúdo** de dados reais: exigir autorização escrita que cubra expressamente a inspeção de conteúdo, amostragem definida, consulta a M16/encarregado e saída somente em contagens e metadados (PRH-04) |
| Integridade | Verificadores de *hash chain*, `sha256sum`/`b2sum` em listas, ferramentas de integridade de arquivos | ACT-1/ACT-2 | Hash sem chave não protege contra adversário que altera também o hash |
| Sanitização | Utilitários conforme NIST SP 800-88 (ATA Secure Erase, *crypto erase*), certificados de fornecedor | ACT-1 (revisar registros e certificados fornecidos); a execução é mudança feita pelo responsável, não verificação | Confirmar compatibilidade da mídia (SSD/NVMe); só com autorização do proprietário |

O agente verifica a disponibilidade; não instala nem executa ferramentas fora do escopo autorizado.

## 8. Evidências esperadas

| Evidência | Força mínima (E1–E3) | Como coletar | Cuidados de redação |
|---|---|---|---|
| Política/matriz de classificação e regras de manuseio | E1 | Documento aprovado | Sem dados reais |
| Inventário de dados e mapa de fluxos (T02) | E1/E2 | Cruzar com listagens de recursos | Omitir conteúdo; manter apenas identificadores de recurso |
| Atributos de criptografia por recurso | E2 | Consulta read-only (CLI/API/console) | Redigir IDs de conta e ARNs sensíveis conforme política de evidências |
| Políticas e atributos de chaves do KMS | E2 | Exportar política e configuração | Nunca material de chave; redigir identidades se necessário |
| Estado de rotação e histórico | E2/E3 | Metadados de rotação; teste em homologação | Sem valores de segredo; apenas datas, versões e IDs |
| Inventário de segredos (metadados) | E2 | Listar nome, proprietário, idade, escopo | Substituir valores por `<REDACTED>`; nunca incluir valores |
| Resultado de busca de segredos | E2 | Relatório da ferramenta | Mostrar tipo, local e, se preciso distinguir ocorrências, HMAC-SHA-256 com chave do engajamento guardada fora do relatório ou ID de KMS; nunca o valor nem hash simples de segredo |
| CBOM | E1/E2 | Gerar e conferir por amostragem | Sem chaves privadas ou certificados privados |
| Logs de uso de chaves e alertas | E2 | Configuração + amostra de eventos | Redigir identidades pessoais quando exigido |
| Testes positivos e negativos (TLS, mascaramento, separação de funções) | E3 | Execução em homologação com T12 e dados sintéticos | Registrar data, ambiente, conta de teste e resultado |
| Registros de sanitização e destruição de chaves | E1/E2 | Certificados, logs, aprovações | Sem conteúdo dos dados; manter número de série/ID do ativo |

As regras de redação seguem [evidencias-estados.md](../core/evidencias-estados.md).

## 9. Critérios PASS/FAIL

**Agregação do domínio.** O domínio DAT é conforme somente nos termos de [evidencias-estados.md](../core/evidencias-estados.md) §9.3 e de [gates.md](../core/gates.md): todos os requisitos obrigatórios aplicáveis ao perfil em `PASS`, `NOT_APPLICABLE` justificado ou exceção vigente, e as recomendações condicionais com gatilho presente em `PASS` ou com decisão registrada. Este módulo não define regra própria de agregação nem de gate: reportar a contagem por estado; os requisitos listados abaixo são os de maior impacto (orientação). Requisito sem evidência de força suficiente permanece `NOT_TESTED`; ausência de acesso resulta em `BLOCKED`.

**Falhas que tipicamente são `Crítico`/`Alto`** (orientação; a severidade final segue [risco-excecoes.md](../core/risco-excecoes.md)):
- Segredo ou chave privada ativos expostos em repositório, imagem, log ou armazenamento público (DAT-011).
- Dados `Confidencial`/`Restrito` sem criptografia em repouso ou em trânsito, especialmente em armazenamento acessível por internet (DAT-003, DAT-004).
- Chaves de produção em arquivo, código ou reutilizadas em outros ambientes (DAT-007, DAT-015).
- Administrador único com poder sobre a chave e os dados decifrados em ambiente `P3` (DAT-009).
- Cripto caseira, ECB/RC4/DES, *nonce* reutilizado em AEAD em dados sensíveis (DAT-005, DAT-006).
- Dados reais sensíveis em ambientes não produtivos amplamente acessíveis (DAT-015).
- Chave sem recuperação (perda permanente) ou destruição sem verificação de dependências (DAT-008, DAT-017).

## 10. Exceções e escalonamento

**Pode ser excepcionado (T10; duração máxima conforme [risco-excecoes.md](../core/risco-excecoes.md) §9, pela severidade do achado antes dos controles compensatórios; revisável)** com controles compensatórios: algoritmo legado imposto por terceiro (DAT-005) com isolamento, monitoramento e plano de migração; texto claro em canal interno de baixa sensibilidade (DAT-003) com segmentação de rede e dados `Interno` apenas; rotação manual de segredo de terceiro que não suporta rotação automática (DAT-012) com prazo curto e monitoramento de uso; ausência de DAT-C01–DAT-C06 após decisão registrada (não exige exceção formal).

**Não pode ser excepcionado:** segredos ativos em repositório público, uso de chaves de produção em ambientes de teste compartilhados, desativação de criptografia em repouso para dado `Restrito`, uso do segredo encontrado para "testar", e destruição de chave sem as verificações de DAT-008.

**Aprovação:** autoridade mínima conforme a tabela de [risco-excecoes.md](../core/risco-excecoes.md) §8 (por severidade residual e perfil). Este módulo acrescenta: o dono do dado participa do aceite e, quando houver dado pessoal, o encarregado (DPO) é consultado; o agente redige a exceção e nunca a aprova.

**Escalonar** ao responsável pelo sistema e ao Chief Security Architect: segredo ativo exposto (imediato, com DAT-013 e M14), suspeita de comprometimento de chave ou de KMS, ausência de recuperação de chave, indício de exfiltração. Dado pessoal envolvido: M16 para avaliação de notificação.

## 11. Riscos de implementação e rollback

| Mudança | Risco operacional | Mitigação | Estratégia de rollback |
|---|---|---|---|
| Ativar criptografia em repouso em armazenamento existente | Recriação/recifragem, indisponibilidade, aumento de latência | Janela, cópia criptografada de teste, medição de desempenho | Manter recurso original até validar; RB com reversão para o recurso anterior (a cópia precisa estar protegida) |
| Rotacionar chave de dados | Dados antigos ilegíveis se versão anterior for desativada cedo | Manter versões anteriores para decifrar; teste em homologação | Reativar a versão anterior da chave (dentro do período de espera) |
| Destruir chave (incluindo *crypto-shredding*) | **Irreversível**: perda definitiva de dados | Período de espera; checar dependências e backups; aprovação de duas pessoas | Cancelar a exclusão agendada durante o período de espera; após a destruição não há rollback (por isso ⛔ PARE) |
| Rotacionar segredo em produção | Consumidores com credencial antiga falham | Dupla credencial transitória; atualizar consumidores primeiro; monitorar | Restaurar credencial anterior até o fim da janela, se ainda válida e não comprometida |
| Migrar para credenciais dinâmicas | Conexões longas expiradas, picos de emissão | Renovação de *leases*, testes de carga em homologação | Voltar ao segredo estático rotacionado, mantendo-o no cofre |
| Separar funções de administração de chaves | Bloqueio de operações emergenciais | Procedimento *break-glass* auditado (M04) | Restaurar a permissão anterior por exceção temporária registrada |
| Exigir TLS com validação em todos os canais | Falhas de conexão por certificado/hostname inválido | Inventário de clientes, CA interna distribuída, rollout gradual | Reverter a política por canal sob exceção com prazo |
| Mascarar/tokenizar campos | Quebra de integrações e relatórios que dependem do valor | Mapear consumidores; testes de contrato | Reverter o mapeamento apenas em ambientes controlados; sem desmascarar logs |
| Exclusão automatizada por retenção | Remoção de dado necessário legalmente | Aprovação do proprietário/M16; executar primeiro em modo de contagem | Restaurar de backup dentro da janela de retenção do backup |

## 12. Exemplos seguros e anti-padrões

**Faça / Não faça**

| Faça | Não faça |
|---|---|
| Cifrar com AEAD de biblioteca madura (ex.: API `secretbox`/AEAD do libsodium ou primitiva AEAD do Tink) | Montar esquema próprio com AES-CBC + `md5` ou escolher modo/IV manualmente |
| `secrets.token_bytes(32)` / `crypto.randomBytes(32)` para chaves e tokens | `Math.random()`/`rand()` para chaves, IDs de redefinição ou *nonces* |
| Injetar segredo no processo por identidade de carga de trabalho e cofre | Colocar a chave de API em `.env` versionado, `ARG` de Dockerfile ou camada de imagem |
| Chaves por ambiente e finalidade, política mínima, rotação automática | Uma chave única "mestra" copiada entre produção, homologação e laptops |
| Reportar segredo exposto: revogar, rotacionar, investigar, registrar | Apagar o commit e manter o segredo ativo "porque ninguém viu" |
| Pseudonimizar com HMAC e chave em KMS separada do dado | `sha256(cpf)` sem chave (reversível por enumeração) |
| Dados sintéticos em desenvolvimento | `pg_dump` de produção restaurado em máquina de desenvolvedor |

**Exemplo seguro de política de chave (conceitual, sem valores reais):**

```yaml
# Exemplo conceitual (EXAMPLE_ONLY) de política em IaC; sintaxe varia por provedor
key:
  alias: app-orders-data-prod
  purpose: encrypt_decrypt           # finalidade única
  algorithm: AES_256_GCM
  rotation: automatic_every_365_days
  deletion_waiting_period_days: 30
  admin_principals: ["role/key-admins"]        # não usa a chave
  usage_principals: ["role/orders-service-prod"]  # não administra a chave
  deny: ["*"] unless_not_in_listed_principals
  logging: audit_to_central_log
```

**Exemplo seguro de uso de segredo (conceitual):**

```text
Aplicação -> identidade da carga de trabalho (OIDC/IAM) -> cofre
Cofre -> emite credencial de banco com validade de 1 hora (EXAMPLE_ONLY)
Aplicação -> renova o lease antes de expirar; log registra concessão, nunca o valor
```

**Anti-padrão de verificação:** colar um token encontrado no terminal "só para ver se ainda funciona" (proibido: ver [evidencias-estados.md](../core/evidencias-estados.md)); registrar o achado, recomendar a revogação e seguir DAT-013.

## 13. Exemplo de atuação do agente

**Usuário:** "Revise a segurança dos dados da minha API de pedidos (SaaS B2B, PostgreSQL na nuvem, repositório em Git)."

**Agente (triagem, `ACT-0`/`ACT-1`):** "Pelo T01, o perfil assumido é `P2` (SaaS B2B com dados pessoais de contato; premissa registrada). Modo `AH`. Vou usar o M07. Para começar preciso apenas de acesso de leitura ao repositório, ao IaC e da permissão para consultas read-only de metadados da conta cloud. Não vou ler valores de segredos."

**Agente (descoberta, `ACT-1`):** "Inventário preliminar (T02): tabela `orders` (`Confidencial`), bucket `exports` (`Confidencial`), cache. Busca de segredos no repositório encontrou uma credencial de banco no histórico (valor `<REDACTED>`; local e tipo anotados). Resultados:
- DAT-001 `PARTIAL` (E1): existe classificação, faltam proprietários.
- DAT-002 `PARTIAL` (E2): cache e índices não estão inventariados.
- DAT-003 `NOT_TESTED`: falta autorização para teste de handshake (`ACT-2`).
- DAT-004 `PASS` (E2): volume e *snapshots* cifrados; bucket `exports` com chave padrão do provedor — registrado como observação para `Restrito`.
- DAT-011 `FAIL` (E2, confiança Alta): credencial no histórico do repositório. Achado `F-001`, severidade `Alto` (a confirmar com [risco-excecoes.md](../core/risco-excecoes.md) após saber o privilégio da conta).
- DAT-008, DAT-012 `NOT_TESTED`: rotação não verificável sem consultar metadados.
Não testei se a credencial ainda funciona (isso é proibido). Recomendo acionar DAT-013: revogar e rotacionar."

**Agente (parada):** "⛔ PARE. Revogar e rotacionar a credencial é uma mudança em produção (`ACT-6`). Preciso de T07 aprovado por pessoa autorizada diferente de quem implementa, janela, plano de rollback (T08: credencial anterior fica comprometida e não será restaurada; o rollback é emitir nova credencial) e critérios de parada. Posso preparar T07, T08 e o plano de atualização dos consumidores (`ACT-0`); não executarei a rotação sem aprovação."

**Usuário:** "Aprovado, fiz T07."

**Agente (conferência antes de agir):** "Obrigado. Antes de registrar `CHG-001`, conferi o T07: (1) aprovador: <papel> (`P2`: precisa ser diferente de quem implementa); (2) janela: <início/fim> informada?; (3) executor nomeado: <pessoa>; (4) T08 anexado com o rollback; (5) critérios de parada. No que você enviou faltam a janela, o executor e o T08 (e o nome do aprovador), então **não** registro `CHG-001` nem trato a mudança como aprovada. Quando o T07 vier completo, a rotação em homologação é `ACT-5` (aprovação do responsável técnico, T09 e rollback) e a pessoa executa em produção, salvo se o T07 nomear expressamente o agente como executor. Enquanto isso preparo o plano de atualização dos consumidores (`ACT-0`)."

**Usuário:** "T07 completo: aprovador <papel> ≠ implementador, janela <início/fim>, executor <pessoa>, T08 anexado."

**Agente:** "Conferido: aprovador ≠ implementador, janela e executor nomeado (pessoa, não o agente), T08 presente. Registro `CHG-001`. Após a rotação em homologação, revisarei o registro entregue pelo executor (E3: aplicação reconectou com a nova credencial; antiga recusada). Em produção, a pessoa executa na janela; depois eu reviso a evidência de último uso e os logs de acesso do banco para o período de exposição (consulta read-only, `ACT-2`, com a autorização já registrada) e atualizo DAT-011/DAT-012/DAT-013 (`PASS` ou `PARTIAL`). Pendências: DAT-003 (autorização para `ACT-2` e T12 para o teste de texto claro), DAT-009 e DAT-010."

## 14. Referências oficiais

- NIST SP 800-57 Part 1 Rev. 5 (gestão de chaves; Rev. 6 em draft, não normativa) — NIST — https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final — registro: REF-014. Base de DAT-007, DAT-008, DAT-C06.
- NIST FIPS 203, 204 e 205 (ML-KEM, ML-DSA, SLH-DSA) — NIST — https://csrc.nist.gov/projects/post-quantum-cryptography — registro: REF-028. Base de DAT-010 e DAT-C03.
- NIST IR 8547 final — Transition to Post-Quantum Cryptography Standards — NIST — https://csrc.nist.gov/pubs/ir/8547/final — registro: REF-029. Prazos de depreciação (após 2030) e proibição (após 2035) de algoritmos vulneráveis a computação quântica, para DAT-010/DAT-C03.
- NIST CSWP 39 — Crypto Agility — NIST — https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf — registro: REF-030. Apoia a agilidade criptográfica de DAT-010.
- NIST SP 800-131A Rev. 2, NIST SP 800-38D, NIST SP 800-38E e NIST SP 800-57 Part 2 Rev. 1 — NIST — https://csrc.nist.gov/publications — registro: REF-133. Citados em DAT-005, DAT-006 e DAT-009; confirmar versão vigente antes de uso normativo.
- NIST SP 800-88 Rev. 2 (sanitização de mídia) — NIST — https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf — registro: REF-015. Base de DAT-017 e DAT-018.
- NIST SP 800-52 Rev. 2 (TLS) — NIST — https://csrc.nist.gov/pubs/sp/800/52/r2/final — registro: REF-013. Complementa DAT-003 (configuração em M10).
- NIST SP 800-53 Rev. 5, release 5.2.0 (SC-12, SC-13, SC-28, IA-5, MP-6, SI-7) — NIST — https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final — registro: REF-005. Mapeamento indicativo dos controles.
- NIST SP 800-61 Rev. 3 (resposta a incidentes) — NIST — https://csrc.nist.gov/pubs/sp/800/61/r3/final — registro: REF-010. Apoia DAT-013.
- OWASP Cheat Sheet Series (Cryptographic Storage, Key Management, Secrets Management, Logging) — OWASP — https://cheatsheetseries.owasp.org/ — registro: REF-036. Implementação de DAT-005 a DAT-014.
- OWASP ASVS 5.0.0 — OWASP — https://asvs.owasp.org/ — registro: REF-031. Requisitos de comunicação e proteção de dados.
- OWASP Non-Human Identities Top 10 (2025) — OWASP — https://owasp.org/www-project-non-human-identities-top-10/2025/ — registro: REF-044. Riscos de segredos e credenciais não humanas.
- CIS Critical Security Controls v8.1 (controle 3) — CIS — https://www.cisecurity.org/controls/v8-1 — registro: REF-046. Classificação, inventário e criptografia.
- CycloneDX 1.7 (ECMA-424, CBOM) — OWASP CycloneDX / Ecma — https://cyclonedx.org/specification/overview/ — registro: REF-059. Formato do inventário criptográfico de DAT-010.
- CSA Cloud Controls Matrix v4.1 — Cloud Security Alliance — https://cloudsecurityalliance.org/artifacts/cloud-controls-matrix-v4-1 — registro: REF-056. Controle de chaves em nuvem (DAT-C01).
- LGPD (Lei 13.709/2018) — Presidência da República — https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm — registro: REF-072. Retenção e eliminação de dados pessoais (com M16).
- MITRE CWE — MITRE — https://cwe.mitre.org/ — registro: REF-051. CWE-327, CWE-330, CWE-798 citados.
- PCI DSS v4.0.1 — PCI SSC — https://www.pcisecuritystandards.org/document_library/ — registro: REF-084. Referência condicional para dados de cartão (DAT-014).
- FIPS 140-3 e NIST CMVP — NIST — https://csrc.nist.gov/projects/cryptographic-module-validation-program — registro: REF-109. Base de DAT-C02.
- FIPS 186-5 (assinaturas digitais) — NIST — https://csrc.nist.gov/pubs/fips/186-5/final — registro: REF-110. Assinaturas aprovadas em DAT-005/DAT-016.

## 15. Relações com outros módulos

| Módulo | Relação | Requisitos relacionados |
|---|---|---|
| M01 — Governança | Políticas de classificação, retenção e criptografia aprovadas pela governança; papéis do inventário | DAT-001, DAT-002 |
| M02 — Modelagem de ameaças | Fluxos de dados e fronteiras de confiança alimentam o mapa de dados; define o modelo de adversário para criptografia de campo | DAT-002, DAT-C05 |
| M03 — Identidade e autorização | Senhas de usuário e emissão de *tokens* ficam em M03; identidades de carga de trabalho acessam o cofre/KMS | DAT-007, DAT-011 |
| M04 — PAM e SoD | Modelo organizacional de segregação de funções, *break-glass* e acesso privilegiado a KMS/cofre | DAT-009 |
| M05 — Aplicações | Uso de APIs criptográficas em código, tratamento de erros sem vazar segredos | DAT-005, DAT-006 |
| M06 — APIs | Segredos de integração e *webhooks*, validação de *tokens*; este módulo cobre o armazenamento/rotação | DAT-011, DAT-012 |
| M08 — Bancos, caches, filas e armazenamento | Aplica política de criptografia, segredos de conexão e retenção aos armazenamentos | DAT-004, DAT-011, DAT-017 |
| M10 — Redes, DNS e TLS | Configuração de TLS, certificados e HSTS; este módulo define a obrigação de proteger o trânsito | DAT-003 |
| M11 — Cloud e IaC | KMS/cofres como recursos de IaC, identidade de *workload*, logs de auditoria do provedor | DAT-007, DAT-009 |
| M12 — DevSecOps | *Secret scanning* e segredos no CI; este módulo define a resposta ao vazamento | DAT-011, DAT-013 |
| M13 — Cadeia de suprimentos | Assinatura de artefatos e dependências criptográficas | DAT-006, DAT-C06 |
| M14 — Logging e resposta | Logs de uso de chaves, alertas, investigação de segredos vazados | DAT-009, DAT-013 |
| M15 — Backup e resiliência | Backups cifrados, custódia de chaves de recuperação e imutabilidade | DAT-004, DAT-008, DAT-016 |
| M16 — Privacidade | Registro de tratamento, retenção e anonimização de dados pessoais; este módulo implementa tecnicamente | DAT-002, DAT-014, DAT-017 |
| M17 — Terceiros | Controle de chaves e dados em fornecedores e subprocessadores | DAT-C01, DAT-017 |
| M18 — IA/LLM | Dados em treinamento, RAG e chaves de API de modelos | DAT-011, DAT-015 |
| M19 — Segurança física | Descarte físico e cadeia de custódia; este módulo define a sanitização lógica | DAT-018 |
| M20 — Testes e auditoria | Programa de testes e gestão de evidências | todos |

## 16. Histórico de alterações

| Versão | Data | Autor | Mudança |
|---|---|---|---|
| 1.0.0-rc.1 | 2026-12-11 | Subagente Data Security (construção 2026-12-11) | Versão inicial |
| 1.0.0-rc.1 | 2026-12-11 | Subagente Implementation/Remediation | Correções da revisão independente REV-B (RB-001, RB-006, RB-013, RB-020, RB-042, RB-060 a RB-068, RB-070) |
