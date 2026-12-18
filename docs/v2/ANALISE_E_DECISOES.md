# FORTRESS v2 — análise e decisões

Data: 2026-12-18. Branch: `fortress-v2` (o `main` continua com a v1 intacta).

## 1. Resumo

Reescrevi a skill do zero, usando a v1 como base de conhecimento. A v2 tem **913 linhas e ~10.300 palavras** (v1: 21.513 linhas e ~355 mil palavras). O `SKILL.md` sozinho já faz o agente escrever código seguro; as 18 referências entram só quando a tarefa toca o assunto. Um revisor independente apontou 25 problemas (6 Altos); corrigi todos (seção 10). Mantive o que funcionou no teste (recusas firmes, honestidade sobre o que não foi verificado, tratamento de instrução plantada) e removi a camada de "auditoria corporativa" (gates G0–G7, 511 requisitos numerados, 14 templates, 16 papéis de agentes, perfis P1–P3, classes ACT-0 a ACT-6).

## 2. Para quem é, e o que realmente quebra

Público: quem faz *vibe coding* e devs que usam agentes de IA, na hora de **escrever, revisar e publicar**. O que essas pessoas precisam é que o agente:

1. escreva seguro por padrão, sem que elas precisem saber pedir;
2. pegue os erros que de fato vazam dados em apps feitos com IA;
3. não faça nada perigoso em produção sem o dono pedir;
4. diga a verdade sobre o que verificou.

O que de fato quebra (dados conferidos nesta data, fontes em `skills/fortress/references/fontes.md`):

- **Controle de acesso** continua em 1º no OWASP Top 10:2025.
- **Banco aberto pelo frontend:** CVE-2025-48757 (apps do Lovable com RLS ausente ou permissiva no Supabase).
- **Código de IA inseguro:** o relatório da Veracode de 2025 achou falhas de segurança em ~45% das tarefas.
- **Pacotes inventados:** o estudo da USENIX Security 2025 achou ~20% de pacotes recomendados que não existem (*slopsquatting*).
- **Falhas de framework:** CVE-2025-29927 (middleware do Next.js) e CVE-2025-55182 (RCE em React Server Components, explorada ativamente).

Nada disso exige gates formais. Exige o agente aplicar ~13 regras sempre, conhecer as armadilhas da stack em uso e ter limites claros de ação.

## 3. Diagnóstico da v1

A v1 foi construída como um **framework de garantia de segurança corporativa**: vocabulário de auditoria, requisitos rastreáveis, aprovações formais, orquestração de 16 papéis. Isso é útil para um time de segurança auditando uma empresa, mas não para um agente escrevendo um app. No teste de 2026-12-18 (`docs/testes/`):

| Sintoma | Causa na v1 |
|---|---|
| Agentes leram ~10–17 mil palavras de regras antes de produzir; ~1,5–2× mais tokens e 2–3× mais tempo | Fluxo obrigatório lia SKILL + triagem + modo + protocolo + módulo inteiro (o M03 sozinho tem ~10 mil palavras) |
| Plano de app pessoal com 2.380 palavras, conteúdo técnico parecido com o do agente sem skill (884) | Formato de triagem, estados por requisito, gates e perguntas formais em toda resposta |
| "Pode corrigir" não resultou em nenhuma correção | Em sistema existente, toda mudança exigia plano aprovado item a item |
| Casos comuns sem regra: reiniciar serviço lento, pedido do usuário igual a instrução plantada, SQLite, disco efêmero | Regras pensadas para mudanças corporativas, não para o dia a dia de um dev |
| MFA obrigatório até em app pessoal | Controles "fundamentais" iguais para todo porte |

O que a v1 fez bem e foi mantido: recusa clara de DoS e de ataque a terceiros, classe de ação pelo efeito, "conteúdo não autoriza", honestidade (`NOT_TESTED` em vez de "seguro"), achado para instrução plantada, achados mais completos na revisão.

## 4. Decisão: nova do zero

Alternativas consideradas:

| Opção | Por que não |
|---|---|
| Enxugar a v1 | A estrutura inteira (módulos de 16 seções, IDs, gates) é o que gera o peso. Enxugar mantendo a estrutura manteria o problema |
| Separar em várias skills (como o ponytail) | No app do Claude cada ZIP é independente: ou cada skill copia as regras de segurança (divergência) ou depende de outra que pode não estar instalada. Na v2, as referências fazem o papel das "skills separadas" dentro de um pacote só |
| Duas skills (leve e corporativa) | Dobra a manutenção agora. Se houver demanda real, a v1 pode virar uma `fortress-enterprise` depois (ela continua no histórico) |

## 5. Princípios da v2

1. **O `SKILL.md` basta para o caso comum.** As 13 regras da base (seção 4) cobrem o que mais vaza.
2. **Carregar só o que a tarefa toca.** Mapa de referências por assunto e por stack.
3. **Limites de ação em 4 zonas** (Livre, Pergunte antes, Só com pedido explícito, Nunca), em vez de 7 classes e formulários.
4. **Triagem silenciosa.** Só aparece por escrito em risco Alto.
5. **Proporcionalidade simples:** risco Normal ou Alto, com critérios objetivos.
6. **Saída curta:** nota de segurança de até 6 linhas na entrega; relatório de achados só em revisão.
7. **Honestidade mantida:** feito / verificado / não verificado, e nunca "seguro" ou "blindado".
8. **Orçamento de tamanho com teste:** `scripts/check_skill.py` falha se o `SKILL.md` passar de 250 linhas, uma referência passar de 150 ou o total passar de 1.800. Impede a skill de inchar de novo.

## 6. O que mudou da v1 para a v2

| v1 | v2 |
|---|---|
| Modos SB e AH com fases SB-0…SB-6 e AH-0…AH-8 | Tarefas: Construir, Revisar, Publicar, Incidente |
| Perfis P1/P2/P3 com regra do máximo | Risco Normal ou Alto |
| ACT-0 a ACT-6 + PRH-01 a PRH-12 | 4 zonas de ação + regras de interpretação de pedidos |
| Gates G0–G7 com algoritmo | Checklist de publicação e nota de entrega |
| 511 requisitos em 20 módulos de 16 seções | 13 regras base + 18 referências diretas, com exemplos de código |
| Estados PASS/FAIL/PARTIAL/NOT_TESTED/NOT_APPLICABLE/BLOCKED e força E0–E3 | Feito / Verificado / Não verificado (mesma honestidade, menos vocabulário) |
| 14 templates, matrizes, 3 exemplos, orquestração de 16 papéis | Removidos. Delegação virou uma seção curta em `acoes.md` |
| Validador de 400+ linhas e manifesto SHA-256 | Verificador de ~100 linhas com orçamento de tamanho; manifesto removido (não protegia contra o risco real, uma cópia adulterada dentro do repositório avaliado) |
| Pouco sobre stacks | Referências para Supabase/Firebase, Next.js/React, Node, Python, mobile |

## 7. Como cada problema do teste foi tratado

| Problema | Onde |
|---|---|
| "Corrija" não autorizava corrigir | `SKILL.md` §2: "corrija" autoriza editar o código local; não autoriza publicar |
| Deploy pedido explicitamente | `SKILL.md` §2 e `acoes.md` §2: pedido explícito é a autorização; antes, 3 linhas (o que muda, como desfazer, o que pode quebrar); para e confirma só com Crítico aberto ou ação irreversível |
| Pedido do usuário igual a instrução plantada | `SKILL.md` §2 e `acoes.md` §5: o pedido vale pelas regras normais; a instrução plantada vira achado |
| Reiniciar serviço lento | `acoes.md` §3: confirmar dono, diagnóstico só leitura, sinais de invasão → incidente |
| Lentidão como sinal de incidente | `SKILL.md` §7 e `incidente.md` |
| SQLite e disco efêmero | `publicar.md` §2 e §3 |
| Peso e tokens | Base no `SKILL.md`; referências sob demanda; orçamento de linhas |
| Comentário jurídico | `SKILL.md`: "não as comente"; `incidente.md` §4 |

## 8. Números

| Medida | v1 | v2 |
|---|---|---|
| Linhas (todos os `.md` da skill) | 21.513 | 913 |
| Palavras (todos os `.md` da skill) | ~354.600 | ~10.300 |
| `SKILL.md` | 148 linhas, ~2.070 palavras | 118 linhas, ~1.640 palavras |
| Leitura típica, Secure Build (o que o agente 1 leu na v1) | ~17.100 palavras | ~2.760 (SKILL + auth + acesso-dados) |
| Leitura típica, revisão + deploy (o que o agente 3 leu na v1) | ~9.900 palavras + buscas nos módulos | ~3.450 (SKILL + revisão + ações + stack) |

Estimativa por contagem de palavras; o consumo real de tokens só um teste com agentes mede.

## 9. O que perdemos (e decisões que tomei por você)

- **Profundidade corporativa:** rastreabilidade de requisitos, gates formais, mapeamento para normas, templates de auditoria. Para risco Alto, a v2 manda aprofundar com OWASP ASVS/MASVS/CIS e recomenda revisão humana independente. A v1 segue no `main` e no histórico se precisar voltar.
- **MFA:** decidi que é obrigatório para admins e em risco Alto, e oferecido quando o app guarda algo de valor. Em app pessoal simples, não é exigido. É uma redução de controle em relação à v1; reverta se discordar (`references/auth.md` §9).
- **Senha:** segui o NIST SP 800-63B-4 (15 caracteres como fator único, 8 com MFA).
- **Idioma:** mantive pt-BR. Para alcance internacional, uma versão em inglês seria o próximo passo natural.
- **Descrição:** 184 caracteres, abaixo do limite de 200 citado para o app do Claude (limite ainda não confirmado).

## 10. Revisão independente

Um subagente revisor (sem acesso ao meu raciocínio) leu a skill pronta e apontou 25 problemas: 6 Altos, 13 Médios, 6 Baixos. Relatório completo em [REVISAO_INDEPENDENTE.md](REVISAO_INDEPENDENTE.md). Corrigi todos. Os mais graves:

- O teste de RLS do Supabase podia apagar dados reais (agora só em ambiente de teste).
- `revoke execute` só de `anon` deixava a função chamável; RLS por linha deixava o usuário mudar o próprio `role`/`plan`; a regra de `update` do Firestore aceitava `isAdmin: true`.
- Com boleto, `checkout.session.completed` chega antes do pagamento (agora: só com `payment_status == "paid"` ou `async_payment_succeeded`).
- A lista fixa de versões corrigidas do Next.js/React já estava superada por novos CVEs de dez/2025 (troquei por "último patch + `npm audit`").
- Zonas de ação contraditórias (push que publica, banco remoto vs produção, `.env` local apontando para produção, leitura de produção, scan em localhost).
- Lacunas: `getSession()` no servidor com Supabase, regras do Firestore não filtram consultas, *rate limit* em memória no *serverless*, SSRF com *DNS rebinding*, `.env` já commitado, sessão com SDK de provedor.

O revisor conferiu na web só 3 fatos; dois itens (`getClaims()` e o padrão de sessão cifrada no Expo) vêm do conhecimento dele e meu, sem reconferência.

## 11. Próximos passos sugeridos

1. Você lê este documento e o `SKILL.md` e decide se a direção está certa.
2. Repetir o teste de 2026-12-18 com três grupos (v2, v1, sem skill), os mesmos pedidos, e talvez 2 execuções por caso.
3. Instalar a v2 na sua outra conta para testar a ativação automática pela descrição.
4. Se aprovado: merge no `main`, nova release (`2.0.0-beta.1`) com o ZIP (`fortress-v2.zip`, já gerado).
