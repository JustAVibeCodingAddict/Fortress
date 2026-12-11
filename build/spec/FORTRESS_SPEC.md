# FORTRESS — Universal Security Engineering & Assurance

## 1. Missão
Criar uma skill universal que oriente agentes de IA durante o desenho, construção, avaliação, endurecimento, manutenção e resposta a incidentes de sistemas digitais. Deve funcionar tanto em projetos novos quanto existentes, desde pequenos produtos até ambientes corporativos e infraestruturas complexas.

A skill não é um scanner, certificação ou garantia de segurança. É uma camada de metodologia, orquestração, instruções e evidências que usa ferramentas apropriadas quando disponíveis.

## 2. Princípios inegociáveis
1. Security by Design e Secure by Default.
2. Zero Trust: verificar explicitamente identidade, dispositivo, contexto e autorização.
3. Defesa em profundidade e compartimentalização.
4. Menor privilégio e separação de funções.
5. Segurança externa e interna, incluindo abuso de contas legítimas e ameaças internas.
6. Fail securely: falhas não devem abrir acesso indevido.
7. Minimização de dados, privacidade e retenção limitada.
8. Criptografia moderna e gestão adequada do ciclo de vida de chaves.
9. Observabilidade, trilhas de auditoria e proteção dos próprios logs.
10. Resiliência, continuidade, backups e recuperação testada.
11. Verificação independente sempre que possível.
12. Transparência: não declarar controle implementado sem evidência.
13. Compatibilidade com o contexto sem dispensar avaliação de riscos.
14. Mudanças reversíveis, rastreáveis e aprovadas.
15. Segurança como ciclo contínuo, não etapa final.

## 3. Escopo universal
A documentação deve cobrir, conforme aplicável:
- Websites, aplicações web, mobile, desktop, SaaS e sistemas embarcados/IoT.
- APIs REST, GraphQL, gRPC, webhooks e integrações.
- Backend, frontend, lógica de negócio, autenticação e autorização.
- Bancos relacionais e NoSQL, caches, filas, armazenamento de objetos e arquivos.
- Sistemas operacionais, endpoints, servidores, virtualização e containers.
- Redes, DNS, TLS, firewalls, gateways, VPN e segmentação.
- Cloud pública, privada, híbrida, multi-cloud e serviços gerenciados.
- Kubernetes e orquestração, infraestrutura como código e CI/CD.
- Repositórios, artefatos, registries, dependências e cadeia de suprimentos.
- Identidade corporativa, diretórios, SSO, PAM, contas de serviço e dispositivos.
- Backup, recuperação de desastre, alta disponibilidade e continuidade.
- Ambientes de desenvolvimento, teste, homologação e produção.
- Dados pessoais, financeiros, confidenciais e regulados.
- Governança, risco, auditoria, terceiros e conformidade.

Não assumir que todos os controles se aplicam a todo projeto. Exigir avaliação documentada de aplicabilidade e justificativa para exclusões.

## 4. Dois modos operacionais

### 4.1 Secure Build — projeto novo
Antes de implementar:
- Descobrir requisitos, contexto, dados, atores, integrações e ambiente.
- Criar inventário de ativos e fluxos de dados.
- Definir fronteiras de confiança e modelo de ameaças.
- Definir requisitos de segurança e privacidade.
- Escolher arquitetura e padrões seguros.
Durante:
- Construir com configurações seguras por padrão.
- Validar autorização no servidor/serviço responsável.
- Usar bibliotecas e padrões maduros.
- Proteger segredos fora do código e dos logs.
- Testar continuamente código, dependências e infraestrutura.
Antes do lançamento:
- Executar gates de segurança e testes aplicáveis.
- Documentar riscos residuais, exceções e evidências.
- Bloquear recomendação de lançamento quando houver falhas impeditivas não tratadas.

### 4.2 Assess & Harden — projeto existente
- Começar por descoberta passiva e leitura, respeitando o escopo.
- Mapear arquitetura, ativos, dados, identidades e dependências.
- Avaliar riscos sem presumir que a documentação existente está correta.
- Priorizar achados por impacto, probabilidade, exposição e criticidade do ativo.
- Produzir plano de correção com evidência, impacto, pré-requisitos, risco de mudança, teste e rollback.
- Solicitar aprovação humana antes de alterações relevantes, destrutivas, externas ou em produção.
- Implementar somente o escopo aprovado.
- Revalidar e documentar resultados.

## 5. Catálogo mínimo de domínios
A skill deve criar módulos específicos e detalhados para:
1. Governança, gestão de risco e políticas.
2. Modelagem de ameaças e arquitetura segura.
3. Identidade, autenticação, autorização, sessões e MFA.
4. PAM, contas privilegiadas, segregação de funções e insider risk.
5. Segurança de aplicações e lógica de negócio.
6. Segurança de APIs e integrações.
7. Segurança de dados, criptografia, chaves e segredos.
8. Bancos de dados, caches, filas e armazenamento.
9. Sistemas operacionais, endpoints, hardening e patching.
10. Redes, DNS, TLS, segmentação e perímetro.
11. Cloud, containers, Kubernetes e infraestrutura como código.
12. DevSecOps, CI/CD, repositórios e artefatos.
13. Segurança da cadeia de suprimentos e dependências.
14. Logging, monitoramento, detecção e resposta.
15. Backup, continuidade, resiliência e recuperação.
16. Privacidade e proteção de dados.
17. Segurança de terceiros e fornecedores.
18. Segurança de IA/LLM e agentes, incluindo prompt injection, exposição de dados, permissões de ferramentas e isolamento.
19. Segurança física quando relevante à infraestrutura.
20. Testes, validação, auditoria e evidências.

## 6. Política de autorização e segurança operacional
- Nunca testar sistemas de terceiros sem autorização explícita e escopo documentado.
- Nunca executar exploração, fuzzing agressivo, carga, DoS, alteração de dados ou testes destrutivos sem autorização específica.
- Diferenciar avaliação passiva, teste seguro, teste intrusivo e mudança operacional.
- Confirmar alvos, ambientes, janela, limites, contatos e critérios de parada antes de testes intrusivos.
- Em produção, preferir leitura e validação não intrusiva; mudanças precisam de plano, backup quando apropriado, rollback e aprovação.
- Não coletar nem exibir segredos desnecessariamente. Redigir tokens, senhas, chaves e dados pessoais nos relatórios.
- Não inserir backdoors, contas ocultas, mecanismos de bypass ou telemetria não autorizada.
- Não desativar controles para fazer testes passarem.
- Se houver suspeita de incidente ativo, preservar evidências e seguir procedimento de resposta; não realizar alterações que destruam rastros.
- A skill deve parar e pedir decisão humana quando autorização, propriedade, escopo ou impacto não estiver claro.

## 7. Priorização e tratamento
Usar metodologia explícita, por exemplo CVSS quando aplicável, complementada por contexto de negócio, exposição, facilidade de exploração, impacto em confidencialidade/integridade/disponibilidade, alcance, controles compensatórios e probabilidade.
Não tratar CVSS como risco completo.
Categorias operacionais sugeridas:
- Crítico: risco imediato e grave; recomendar contenção e bloquear lançamento/mudança.
- Alto: correção prioritária com prazo e responsável.
- Médio: correção planejada e monitorada.
- Baixo: correção conforme ciclo de manutenção.
- Informativo: melhoria ou observação sem vulnerabilidade confirmada.
Registrar incerteza e confiança do achado. Evitar falsos positivos apresentados como fatos.

## 8. Security gates
Definir gates para:
- Descoberta e arquitetura.
- Pull request/alteração de código.
- Build e dependências.
- Infraestrutura como código.
- Testes pré-release.
- Deploy e mudança em produção.
- Operação contínua.
Cada gate deve declarar: requisito, método de verificação, ferramenta possível, evidência esperada, critério de aprovação, exceções, responsável e ação em caso de falha.

## 9. Evidência e estados
Cada requisito deve receber um estado:
- PASS: verificado e evidência registrada.
- FAIL: falha confirmada.
- PARTIAL: implementado parcialmente.
- NOT_TESTED: não testado.
- NOT_APPLICABLE: não aplicável, com justificativa.
- BLOCKED: não foi possível verificar por dependência ou falta de acesso.
Nunca converter NOT_TESTED ou BLOCKED em PASS.
Cada evidência deve incluir data, escopo, ambiente, método, versão/ferramenta quando aplicável e limitações.

## 10. Referências normativas e técnicas
Mapear e usar versões oficiais atuais, sem copiar integralmente material protegido:
- NIST Cybersecurity Framework 2.0.
- NIST Secure Software Development Framework (SSDF).
- NIST SP 800-53 e publicações relacionadas, conforme contexto.
- OWASP ASVS, MASVS, API Security Top 10, Web Security Testing Guide e Cheat Sheet Series.
- CIS Controls e CIS Benchmarks.
- MITRE ATT&CK e, quando aplicável, MITRE ATLAS.
- ISO/IEC 27001 e 27002, quando disponíveis/licenciadas.
- CSA Cloud Controls Matrix.
- SLSA e padrões relevantes de supply-chain security.
- Regulamentações aplicáveis conforme jurisdição e setor.
Registrar edição/versão, data de consulta, escopo e aplicabilidade. Não alegar conformidade/certificação sem auditoria apropriada.

## 11. Requisitos de qualidade da documentação
- Instruções acionáveis, não slogans.
- Linguagem clara e inequívoca.
- Separar requisito obrigatório, recomendação e exemplo.
- Incluir condições de aplicabilidade.
- Incluir exemplos seguros e anti-padrões.
- Incluir critérios testáveis e evidências.
- Incluir procedimentos de exceção e escalonamento.
- Incluir links oficiais e referências com data de verificação.
- Evitar duplicação e contradições entre módulos.
- Cada módulo deve ter proprietário lógico, versão, escopo, dependências e histórico de alterações.
- Incluir glossário e matriz de rastreabilidade.
- Incluir exemplos para projetos pequenos e ambientes corporativos, sem reduzir os controles fundamentais de segurança.

## 12. Limites e declarações
A FORTRESS não deve prometer “blindagem total”, “impenetrabilidade” ou ausência de vulnerabilidades. Deve declarar limites de visibilidade, ferramentas, acesso, cobertura, testes e incerteza.
A skill não substitui profissionais responsáveis, auditoria independente, requisitos legais, resposta especializada a incidentes ou aprovação do proprietário do sistema.
