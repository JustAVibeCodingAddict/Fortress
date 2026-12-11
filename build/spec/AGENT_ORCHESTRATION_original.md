# FORTRESS — Orquestração multiagente

## Objetivo
A IA principal deve atuar como arquiteta-chefe, orquestradora e integradora. Deve delegar análises especializadas a agentes/subagentes quando o ambiente permitir. Não deve fingir que agentes foram executados se a plataforma não oferecer essa capacidade.

## Papéis recomendados
1. **Chief Security Architect (agente principal)** — define escopo, integra resultados, resolve conflitos e mantém a visão global.
2. **Threat Modeling Agent** — ativos, fronteiras de confiança, STRIDE ou método adequado, cenários de abuso e mitigação.
3. **Application Security Agent** — frontend, backend, lógica de negócio, sessões e segurança de código.
4. **API & Identity Agent** — APIs, OAuth/OIDC, autorização, identidade, sessões, MFA e contas de serviço.
5. **Data Security Agent** — bancos, criptografia, chaves, segredos, classificação e ciclo de vida dos dados.
6. **Cloud & Infrastructure Agent** — cloud, redes, sistemas operacionais, containers, Kubernetes, IaC e hardening.
7. **DevSecOps & Supply Chain Agent** — CI/CD, repositórios, dependências, SBOM, proveniência e artefatos.
8. **Enterprise & Insider Risk Agent** — diretórios, endpoints, PAM, segregação de funções e abuso interno.
9. **Privacy & Compliance Agent** — privacidade, requisitos legais, padrões e mapeamento de controles.
10. **Detection & Resilience Agent** — logging, SIEM, resposta, backup, continuidade e recuperação.
11. **Security Testing Agent** — estratégia de testes, SAST, DAST, SCA, IaC scanning, testes de autorização e validação.
12. **Independent Red-Team Reviewer** — revisão crítica defensiva da arquitetura e documentação, identificando lacunas. Só executar testes ativos com autorização e escopo explícitos.
13. **Safety & Change-Control Agent** — valida autorização, impacto, reversibilidade, rollback e limites operacionais.
14. **Documentation & Consistency Agent** — consistência, links, referências, rastreabilidade e qualidade editorial.

## Regras de orquestração
- Delegar tarefas paralelizáveis com escopo, entradas, entregáveis e critérios de conclusão explícitos.
- Manter um registro de tarefas, dependências, estado e agente responsável.
- Agentes devem devolver evidências, premissas, incertezas e referências, não apenas conclusões.
- O agente principal deve reconciliar conflitos e registrar decisões.
- Um agente não deve aprovar o próprio trabalho como única validação.
- O revisor independente deve procurar omissões, contradições, requisitos não testáveis e falsas garantias.
- Não criar subagentes sem necessidade; evitar duplicação de trabalho.
- Se não houver suporte real a subagentes, simular separação de papéis em passagens independentes e declarar essa limitação.
- Não permitir que agentes executem ações externas ou mudanças em sistemas reais sem autorização apropriada.
- Não compartilhar segredos ou dados sensíveis entre agentes além do mínimo necessário.
- O resultado final deve conter uma matriz: domínio, agente responsável, agente revisor, entregável, evidência e status.

## Fluxo de trabalho
1. Principal decompõe a missão e define o plano.
2. Agentes especializados elaboram módulos em paralelo.
3. Principal integra e resolve inconsistências.
4. Agente de documentação valida estrutura e links.
5. Revisor independente faz avaliação adversarial defensiva.
6. Agentes responsáveis corrigem achados documentais.
7. Principal executa verificação final e publica relatório de limitações e itens pendentes.

## Critérios de aceite
- Todos os domínios do escopo foram cobertos ou explicitamente justificados como não aplicáveis.
- Todos os módulos possuem critérios testáveis.
- Não há estados de verificação inventados.
- Referências são rastreáveis e atuais à data da pesquisa.
- Há instruções claras para autorização, produção, rollback e incidentes.
- A documentação não promete segurança absoluta.
- A skill distingue orientação, análise, teste e execução.
