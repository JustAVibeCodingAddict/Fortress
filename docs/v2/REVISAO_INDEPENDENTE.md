# Revisão independente — skill FORTRESS (v2)

Escopo: `SKILL.md` e `references/*.md` (sem `scripts/`). Nenhum arquivo foi editado.
Busquei na web só três fatos: CVEs posteriores ao React2Shell, `revoke execute` no Supabase e boleto no Stripe Checkout. O resto vem de leitura e de conhecimento próprio, e onde há incerteza eu digo.

Resumo: 6 Altos, 13 Médios, 6 Baixos. A estrutura é boa e enxuta. Os problemas sérios estão quase todos em `stack-supabase-firebase.md` e `pagamentos.md`, mais algumas zonas de ação que se contradizem entre `SKILL.md` e `acoes.md`.

---

## Alto

### A1. O teste de RLS pode apagar dados reais — `references/stack-supabase-firebase.md:37`
**Problema:** o texto manda rodar `update` e `delete` nos registros de A pela API REST do projeto, sem dizer em qual ambiente. Em quem faz vibe coding, o projeto Supabase quase sempre é o de produção. Se a RLS estiver quebrada (que é o caso que o teste procura), o teste altera ou apaga dados reais. Isso também conflita com a zona "Só com pedido explícito" (testes ativos e dados de produção).
**Correção:** "Rode em Supabase local (`supabase start`), branch ou projeto de teste, com usuários e linhas de teste. Em produção, só `select` com contas de teste e com pedido do dono; `update`/`delete` só em linhas criadas para o teste."

### A2. `revoke execute ... from anon` não basta — `references/stack-supabase-firebase.md:31`
**Problema:** no Postgres, função nova recebe EXECUTE para `PUBLIC`, e o Supabase também dá grants próprios a `anon` e `authenticated`. Quem revoga só de `anon` continua com a função chamável via `PUBLIC` e por qualquer usuário cadastrado (`authenticated`). O guia de troubleshooting do Supabase revoga de `PUBLIC` e de `anon` separadamente. Confirmado na doc do Supabase; os detalhes sobre `authenticated` vêm de fontes de terceiros.
**Correção:** "`revoke execute on function f from public, anon, authenticated;` e depois `grant` só para quem precisa. Confira com `has_function_privilege('anon', 'f(...)', 'execute')`. De preferência, deixe a função num schema que a API não expõe."

### A3. RLS protege a linha, não a coluna: escalada por `profiles` — `references/stack-supabase-firebase.md:20-21` e `:27`
**Problema:** a política "dono altera" deixa o usuário mudar **qualquer coluna** da própria linha. Copiada para `profiles` (o caso mais comum), ela libera `role`, `is_admin`, `plan`, `credits` e `is_premium` direto do console do navegador. Essa é uma das falhas mais exploradas em apps Supabase feitos com IA, e a skill não fala dela. Junto vem o erro de achar que `to authenticated using (true)` protege: com cadastro aberto, qualquer pessoa vira `authenticated`.
**Correção (2 linhas):** "Colunas que o usuário não pode mudar (papel, plano, saldo, verificado) ficam em outra tabela sem política de escrita, ou bloqueadas com `revoke update (col) on t from authenticated` ou com trigger. `to authenticated` não é controle: qualquer pessoa se cadastra."

### A4. A regra `update` do Firestore aceita campos arbitrários — `references/stack-supabase-firebase.md:52-53`
**Problema:** o `create` usa `hasOnly`, mas o `update` só impede trocar `ownerId`. O usuário pode gravar `isAdmin: true`, `plan: "pro"` ou trocar o tipo de qualquer campo. É o mesmo padrão de escalada do A3, e o exemplo vai ser copiado para `users/{uid}`.
**Correção:** adicionar ao `update`: `&& request.resource.data.diff(resource.data).affectedKeys().hasOnly(['title', 'done'])`.

### A5. `checkout.session.completed` não prova pagamento com boleto — `references/pagamentos.md:15`
**Problema:** com métodos assíncronos (boleto, que é central para o público pt-BR), o Stripe envia `checkout.session.completed` com `payment_status = "unpaid"`. O pagamento só se confirma em `checkout.session.async_payment_succeeded`. Do jeito que está escrito, o agente libera o produto antes de alguém pagar. Confirmado na doc do Stripe (boleto e fulfillment). A skill também não manda conferir se valor e moeda do evento batem com o pedido.
**Correção:** "Stripe: libere em `checkout.session.completed` só se `payment_status == 'paid'`; se não, espere `checkout.session.async_payment_succeeded` (e trate `async_payment_failed`). Confira se valor, moeda e pedido (`metadata`/`client_reference_id`) batem com o que o servidor criou."

### A6. Lista de versões "corrigidas" do React2Shell já está superada — `references/stack-nextjs-react.md:7`
**Problema:** em 11/dez/2025 saíram CVE-2025-55184 (DoS), CVE-2025-55183 (exposição de código-fonte) e CVE-2025-67779 (a correção do 55184 estava incompleta). Versões seguras citadas no advisory oficial do React: React 19.0.3/19.1.4/19.2.3; Next 14.2.35, 15.0.7, 15.1.11, 15.2.8, 15.3.8, 15.4.10, 15.5.9, 16.0.10. Um mirror cita um update de jan/2026 (19.0.4/19.1.5/19.2.4) que não consegui confirmar. Um agente que compara o lockfile com a lista da skill marca como "ok" versões vulneráveis. Listas de versão fixas envelhecem rápido.
**Correção:** trocar as listas por: "Use o patch mais recente da sua linha de `next`/`react`/`react-server-dom-*` e rode `npm audit`. Abaixo de 15.2.3/14.2.25 há bypass de middleware (CVE-2025-29927); RSC de 2025 teve RCE e DoS (CVE-2025-55182, -55184, -67779)." Sem números de patch.

---

## Médio

### M1. Push que dispara deploy aparece em duas zonas — `SKILL.md:26` vs `references/acoes.md:7` e `:15`
**Problema:** em `SKILL.md`, "push/merge que dispare deploy" está em "Pergunte antes". `acoes.md:7` diz que esse push "é mudança em produção", ou seja, "Só com pedido explícito". Também falta dizer se um "sim" a uma proposta do próprio agente conta como pedido explícito. Sem isso, o agente trava ou faz deploy com base num "sim" genérico.
**Correção:** "Push que gera deploy de preview: pergunte antes. Push que vai para produção: é deploy. Um 'sim' do dono a uma proposta sua específica (o que, onde) conta como pedido explícito."

### M2. Migração "contra banco remoto" sem separar produção — `references/acoes.md:14` (e `SKILL.md:26` "escrever em banco que não seja local")
**Problema:** o banco remoto costuma ser o de produção (Supabase, Neon, Railway). Pela tabela, isso é "Pergunte antes"; por `SKILL.md:27` ("dados em produção"), é "Só com pedido explícito". As duas regras se chocam.
**Correção:** "Banco remoto de dev/homologação: pergunte antes. Banco de produção: só com pedido explícito."

### M3. A zona "Livre" ignora para onde o `.env` aponta — `SKILL.md:25`
**Problema:** "rodar o app e testes localmente" é Livre. Só que em vibe coding o `.env` local quase sempre aponta para o Supabase, Stripe ou banco **de produção**, então um seed ou teste local grava em dados reais. A regra "classifique pelo efeito" só aparece em `acoes.md`, que não é carregado nesse caso.
**Correção (1 linha no SKILL.md):** "Classifique pelo efeito: se o `.env` ou a config aponta para banco ou serviço remoto, vale a zona do alvo, não 'local'."

### M4. "Usar credenciais encontradas" é ambíguo — `SKILL.md:28` (e `:35`)
**Problema:** a regra pode travar o agente diante do `.env` do próprio projeto (rodar app, migração local) ou levá-lo a recusar uma chave que o dono mandou usar.
**Correção:** "Nunca use credencial vazada, de terceiros ou achada fora da configuração do projeto. A config do projeto pode ser usada dentro das zonas acima."

### M5. "Preserve evidências" contra "rotacione primeiro" — `SKILL.md:79` e `references/incidente.md:7` vs `:15`
**Problema:** a mesma frase pede "preserve evidências antes de mudar qualquer coisa" e "rotacione primeiro". Um agente literal adia a rotação de uma chave vazada para exportar logs, e é justamente aí que o abuso cresce (ex.: cobrança de IA).
**Correção:** "Exceção: credencial exposta, rotacione já (os logs do provedor continuam lá). Preservar antes vale para servidor e conta invadidos."

### M6. Cookie HttpOnly e logout no servidor contra os defaults de Supabase, Firebase, Auth.js e Flask — `SKILL.md:50`, `references/auth.md:25`, `:53`
**Problema:** os SDKs do Supabase e do Firebase numa SPA guardam a sessão no `localStorage`. Auth.js sem adapter usa sessão JWT. O Flask usa cookie assinado no cliente. Em nenhum desses casos o logout "invalida no servidor", então o teste "cookie antigo não funciona após logout" falha. O agente pode reescrever o login (o que contraria "não invente") ou declarar falha.
**Correção:** "Com provedor, use o padrão do SDK (no Next + Supabase, `@supabase/ssr` com cookies). Sessão sem estado: expiração curta e refresh revogável; o teste de logout passa a ser 'refresh token revogado'."

### M7. Supabase no servidor: `getSession()` não valida o JWT — lacuna em `references/stack-supabase-firebase.md` e `references/stack-nextjs-react.md`
**Problema:** em middleware, Server Actions e rotas, `supabase.auth.getSession()` lê o cookie sem revalidar. A doc do Supabase manda usar `getUser()`, ou `getClaims()` nas versões novas, para decidir acesso. A IA gera `getSession()` com frequência. (Fato que sei da doc do Supabase; não reconferi a versão atual.)
**Correção:** "No servidor, autorize com `supabase.auth.getUser()`/`getClaims()`, nunca com `getSession()`."

### M8. Regras do Firestore não filtram consultas — `references/stack-supabase-firebase.md:49`
**Problema:** com `resource.data.ownerId == request.auth.uid`, uma consulta sem `where('ownerId', '==', uid)` é **negada inteira**. O agente vê "permission denied" e tende a afrouxar a regra para fazer o app funcionar.
**Correção:** "Regras não são filtros: a consulta precisa ter o mesmo `where` da regra. Erro de permissão se corrige na consulta, não abrindo a regra."

### M9. *Rate limit* em memória não funciona em serverless — lacuna em `SKILL.md:55`, `references/stack-node.md:11`, `references/web-api.md:45`
**Problema:** `express-rate-limit` com o store padrão, ou um `Map` em memória, não vale entre instâncias no Vercel, Netlify ou Cloud Run, nem entre réplicas. A IA gera esse padrão sempre. O resultado é login e endpoint de IA sem limite de verdade.
**Correção:** "Em serverless ou com várias instâncias: store compartilhado (Redis/Upstash) ou o limitador/WAF da plataforma."

### M10. SSRF: validar o DNS e depois buscar pelo nome deixa passar rebinding — `references/web-api.md:26`
**Problema:** "resolva o DNS e bloqueie" e depois fazer `fetch(hostname)` deixa uma janela de DNS rebinding (TOCTOU), porque a segunda resolução pode devolver `169.254.169.254`.
**Correção:** "Conecte ao IP já validado (fixe o IP no agente/lookup) ou use biblioteca de filtro de SSRF; valide de novo a cada redirect."

### M11. "Nunca AsyncStorage" quebra o setup oficial do Supabase no Expo — `references/stack-mobile.md:5`
**Problema:** a sessão do Supabase passa do limite de tamanho prático do SecureStore. O guia oficial usa AsyncStorage, ou o padrão "LargeSecureStore" (chave no SecureStore, sessão cifrada no AsyncStorage). A regra absoluta leva o agente a quebrar o login. (Conhecimento próprio do guia do Supabase; não reconferido.)
**Correção:** "Tokens no Keychain/Keystore; se o token for grande demais (sessão Supabase), cifre com chave guardada no SecureStore e guarde o texto cifrado no AsyncStorage."

### M12. Ler produção (logs, consultas só leitura, painel) não tem zona — `SKILL.md:23-28`
**Problema:** diagnosticar bugs costuma exigir consultar o banco ou os logs de produção. A tabela não cobre isso. O agente ou trava, ou copia dados pessoais para a conversa.
**Correção:** linha em "Pergunte antes": "Ler dados ou logs de produção; traga só o necessário, mascare dados pessoais."

### M13. `.env` que já foi commitado continua rastreado — `SKILL.md:53`, `references/segredos.md:15`
**Problema:** é comum a IA criar o `.gitignore` depois do primeiro commit. Adicionar `.env` ao `.gitignore` não tira o arquivo do índice, e o segredo continua indo em todo push.
**Correção:** "Se `.env` já está no git: `git rm --cached .env` e trate como segredo vazado (rotacione)."

---

## Baixo

### B1. Testes ativos "contra qualquer host" travam scans em localhost — `references/acoes.md:16`, `SKILL.md:27`
O texto, lido ao pé da letra, exige pedido explícito para rodar ZAP ou `nuclei` contra o próprio `localhost`, e isso não traz risco. **Correção:** "Contra o app rodando localmente ou em contêiner seu: Livre. Contra qualquer host remoto: só com pedido explícito e escopo."

### B2. O teste de força bruta não bate com o exemplo de config — `references/auth.md:53` vs `references/stack-node.md:11`
O teste espera bloqueio na 6ª tentativa, mas o exemplo do Express usa `limit: 10`/min, então o agente escreve um teste que falha. **Correção:** "a tentativa N+1 acima do limite configurado é bloqueada."

### B3. Lista de prefixos públicos incompleta no SKILL.md — `SKILL.md:53`
Faltam `REACT_APP_` (que está em `segredos.md:9`), `PUBLIC_` (SvelteKit/Astro), `NUXT_PUBLIC_` e `GATSBY_`. **Correção:** acrescentar e terminar com "ou qualquer variável que o framework envia ao cliente".

### B4. "Não comente questões jurídicas" contradiz outras referências — `SKILL.md:10` vs `references/pagamentos.md:5` (PCI DSS) e `references/incidente.md:27`
**Correção:** "Não dê parecer jurídico; pode apontar que existe exigência (PCI, notificação) e recomendar orientação."

### B5. `trust proxy 1` sem proxy permite falsificar IP — `references/stack-node.md:10`
Sem proxy na frente, o `X-Forwarded-For` vem do cliente, e o *rate limit* por IP é contornado. **Correção:** o comentário passa a ser "use o número exato de proxies na frente; sem proxy, não ative".

### B6. Excesso: linhas que não mudam o comportamento do agente
- `SKILL.md:116` e `references/fontes.md` inteiro (a coluna "Estado" e o parágrafo da linha 3): o agente quase nunca carrega esse arquivo, e quem precisar da fonte acha sozinho. Dá para cortar ou reduzir a 5 links.
- `references/acesso-dados.md:3` (estatística do OWASP) e `references/dependencias.md:5` (os ~20% do estudo): é justificativa, não instrução. Basta "modelos inventam nomes de pacote; atacantes os registram".
- `references/alto-risco.md:3`: repete a lista de gatilhos de `SKILL.md:42`. Basta "Soma-se ao SKILL.md".
- `SKILL.md:118-120`: repete o princípio 5. A recomendação de pentest já está em `alto-risco.md:35`.
- `references/segredos.md:23` "se for urgente, o pedido do dono basta": é a regra normal, pode sair.

---

## Verifiquei e está correto (não precisa mexer)
Argon2id 19 MiB/t=2/p=1; bcrypt custo ≥ 10 e limite de 72 bytes; NIST 800-63B-4 (15/8/64); CVE-2025-29927 e suas versões; `(select auth.uid())` com `to authenticated`; `security_invoker` em Postgres 15+; `sb_publishable_`/`sb_secret_`; Stripe `constructEvent` com corpo bruto; `express-rate-limit` com `limit` (v7+); `sanitizeFilter` do Mongoose; Werkzeug com scrypt por padrão; `passlib` sem manutenção; Pydantic v2 `extra="forbid"`; DRF; regra de CSRF com `Authorization` no cabeçalho; GitHub Actions (`pull_request_target`, pin por SHA).

## Não verifiquei
Os arquivos de `scripts/`; a versão atual da doc do Supabase sobre `getClaims()` e sobre o LargeSecureStore (M7, M11); o update de jan/2026 do React (A6).

Fontes consultadas: [React advisory 11/dez/2025](https://react.dev/blog/2025/12/11/denial-of-service-and-source-code-exposure-in-react-server-components), [Next.js security update 2025-12-11](https://nextjs.org/blog/security-update-2025-12-11), [Supabase: revoke execution of a function](https://supabase.com/docs/guides/troubleshooting/how-can-i-revoke-execution-of-a-postgresql-function-2GYb0A), [GuardLayer: revoke from public](https://www.guardlayer.io/blog/supabase-revoke-from-public-case-study), [Stripe: Boleto com Checkout](https://docs.stripe.com/payments/boleto/accept-a-payment?payment-ui=checkout), [Stripe: fulfillment](https://docs.stripe.com/checkout/fulfillment).
