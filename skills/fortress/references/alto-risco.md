# Risco Alto

Critérios de risco Alto: `SKILL.md` §3. Tudo do `SKILL.md` continua valendo; isto se soma.

## 1. Mostre a triagem

No início, em até 4 linhas: o que é o sistema, por que o risco é Alto, que referências vai usar, e o que precisa do usuário (acessos, decisões).

## 2. Modelo de ameaças de uma página

Antes de construir ou ao começar uma revisão:

- **O que proteger:** dados e funções que causariam dano se vazassem ou fossem abusados.
- **Quem ataca:** usuário malicioso, atacante anônimo da internet, funcionário ou conta interna, fornecedor comprometido.
- **Por onde entra:** rotas públicas, login, uploads, webhooks, integrações, painel admin, CI/CD, contas de cloud.
- **As 5–10 ameaças principais** e o controle de cada uma, com onde será verificado.

Mantenha curto. Atualize quando surgir funcionalidade nova que mude a superfície.

## 3. Controles a mais

- MFA obrigatório para admins e oferecido a todos; *passkeys* quando possível.
- Log de auditoria de ações sensíveis (quem, o quê, quando, de onde), protegido contra alteração e guardado por um prazo definido.
- Dados sensíveis cifrados em repouso além da criptografia do disco quando fizer sentido (campos de documento, tokens de terceiros), com chaves em serviço de gestão de chaves.
- Ambientes separados (desenvolvimento, homologação, produção), com dados reais só em produção.
- CI com scanner de segredos, auditoria de dependências e SAST bloqueando merge em achado Crítico ou Alto.
- Acesso a produção só para quem precisa, revisado periodicamente; contas pessoais, nunca compartilhadas.
- *Backup* com restauração testada e objetivo de recuperação definido (quanto tempo fora do ar e quanto dado se pode perder).
- Monitoramento com alerta para picos de erro, logins falhos, mudanças de permissão e gastos.
- Política de retenção e exclusão de dados (técnica): o que é apagado, quando e como.

## 4. Verificação

- Testes negativos de autorização cobrindo todas as rotas com dados.
- Antes do lançamento, recomende revisão de segurança ou pentest feito por profissional independente. A skill não substitui isso.
- Para aprofundar, use como guia os níveis 2 ou 3 do OWASP ASVS (web), o OWASP MASVS (mobile) e os CIS Benchmarks (infra). Ver [fontes.md](fontes.md).

## 5. Relatório

Em risco Alto, a nota de entrega pode ser maior: liste os controles por área, o que foi verificado com evidência (teste, comando, configuração vista) e os riscos aceitos, com quem decidiu aceitá-los. A decisão de aceitar risco é do dono, não sua.
