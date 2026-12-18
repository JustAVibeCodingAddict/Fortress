# Login, senhas e sessões

## 1. Não construa do zero

Use o login do framework (Django auth, Devise, Laravel Breeze, ASP.NET Identity) ou um provedor (Supabase Auth, Firebase Auth, Auth.js/NextAuth, Clerk, Auth0, Cognito, Keycloak). Código próprio de login só se o usuário pedir, e então siga este arquivo à risca.

## 2. Senhas

- **Hash:** Argon2id (ponto de partida OWASP: 19 MiB de memória, 2 iterações, paralelismo 1), scrypt ou bcrypt (custo ≥ 10; bcrypt ignora bytes após o 72º). Nunca MD5, SHA-1, SHA-256 puro ou criptografia reversível. A biblioteca gera o sal.
- **Política** (NIST SP 800-63B-4): mínimo de 15 caracteres quando a senha é o único fator, 8 quando há MFA; aceite pelo menos 64; permita colar e qualquer caractere; sem regras de composição ("1 maiúscula, 1 símbolo") nem troca periódica forçada. Bloqueie senhas comuns ou vazadas (lista local ou serviço com *k-anonymity*).
- **Migração de hash antigo:** ao fazer login com sucesso, recalcule com o algoritmo novo. Hash fraco que não pode esperar: force redefinição.

## 3. Mensagens e enumeração

Login errado: sempre "e-mail ou senha incorretos". Cadastro e "esqueci a senha": a mesma resposta exista ou não a conta ("se o e-mail existir, enviamos um link").

## 4. Força bruta

*Rate limit* por IP **e** por conta em login, cadastro, recuperação de senha e verificação de código (MFA, e-mail). Atraso crescente ou bloqueio temporário; evite bloqueio permanente (vira DoS contra a vítima). Para cadastro aberto na internet, considere CAPTCHA ou verificação de e-mail.

## 5. Sessões

Com provedor (Supabase, Firebase, Auth.js, Clerk), use o padrão seguro do SDK em vez de reescrever a sessão (ex.: Next.js + Supabase com `@supabase/ssr` e cookies). As regras abaixo valem para sessão própria.

- Cookie com `HttpOnly`, `Secure` (em produção), `SameSite=Lax` (ou `Strict`), escopo mínimo; prefixo `__Host-` quando possível.
- Gere um novo ID de sessão no login e na troca de privilégio (evita fixação).
- Logout invalida no servidor, não só apaga o cookie. Com sessão sem estado (JWT, cookie assinado), use expiração curta e *refresh token* revogável: o logout revoga o *refresh*.
- Expiração por inatividade e absoluta, proporcional ao risco (ex.: dias para um app pessoal, minutos para painel financeiro).
- Troca de senha ou de e-mail: exija a senha atual (ou reautenticação) e encerre as outras sessões.

## 6. JWT (quando usado)

- Verifique a assinatura sempre, com lista fixa de algoritmos (`algorithms=["RS256"]` ou `["HS256"]`); rejeite `none`.
- Confira `exp`, e `iss`/`aud` quando houver. Token de acesso curto (minutos); *refresh token* rotacionado e revogável.
- Segredo HS256 longo e aleatório (≥ 256 bits), só no servidor.
- Em navegador, prefira cookie `HttpOnly` a `localStorage` (qualquer XSS lê o `localStorage`).
- Não coloque dados sensíveis no payload: ele é só codificado, não cifrado.

## 7. Recuperação de conta e verificação de e-mail

Token aleatório de pelo menos 128 bits (gerador criptográfico: `secrets`, `crypto.randomBytes`), uso único, expira em 15–60 min, guardado como hash. Após redefinir: invalide o token e as sessões abertas. Não use perguntas secretas. O link de reset usa o domínio configurado no servidor, nunca o cabeçalho `Host` da requisição.

## 8. OAuth / login social

Use biblioteca pronta. Fluxo *authorization code* com PKCE e parâmetro `state`. `redirect_uri` registrado de forma exata. Valide o `id_token` (assinatura, `aud`, `iss`, `exp`). Só vincule contas por e-mail se o provedor garantir que o e-mail foi verificado.

## 9. MFA

- Ofereça (TOTP ou *passkeys*) quando o app guarda algo de valor para o usuário.
- Obrigatório para contas administrativas e em risco Alto.
- Códigos de recuperação de uso único, guardados como hash. SMS é o fator mais fraco: aceitável como opção, não como única.

## 10. Testes mínimos

Login com senha errada falha com mensagem genérica; a tentativa acima do limite configurado é bloqueada; depois do logout, a sessão (ou o *refresh token*) antiga não funciona; token de reset não funciona duas vezes nem depois de expirar.
