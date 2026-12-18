# Supabase e Firebase

Nesses serviços o frontend fala direto com o banco. A chave pública está no navegador de todo mundo; **quem protege os dados são as políticas (RLS) e as regras**. Falha aqui é a causa mais comum de vazamento em apps feitos com IA (ex.: CVE-2025-48757).

## Supabase

**Chaves**
- `anon` / `sb_publishable_…`: pode ir para o cliente, **só** com RLS correta.
- `service_role` / `sb_secret_…`: ignora RLS. Só no servidor (rotas de API, Edge Functions, jobs). Nunca em variável `NEXT_PUBLIC_`/`VITE_`.

**RLS em toda tabela exposta** (schema `public` e outros expostos pela API):

```sql
alter table public.tasks enable row level security;

create policy "dono lê" on public.tasks for select
  to authenticated using ((select auth.uid()) = user_id);
create policy "dono cria" on public.tasks for insert
  to authenticated with check ((select auth.uid()) = user_id);
create policy "dono altera" on public.tasks for update
  to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "dono apaga" on public.tasks for delete
  to authenticated using ((select auth.uid()) = user_id);
```

- Tabela criada por SQL não vem com RLS ligada: ligue sempre. RLS ligada sem política bloqueia tudo (seguro, mas quebra o app).
- `using (true)` em tabela com dados de usuários é o mesmo que tabela aberta.
- `update` precisa de `using` **e** `with check` (senão o usuário muda o `user_id` para outro).
- **RLS protege a linha, não a coluna.** Com "dono altera", o usuário muda qualquer coluna da própria linha, inclusive `role`, `plan`, `credits`, `is_admin`. Colunas que ele não pode mudar ficam em outra tabela sem política de escrita, ou bloqueadas com `revoke update (coluna) on tabela from authenticated` ou trigger.
- `to authenticated` não é controle de acesso: com cadastro aberto, qualquer pessoa é `authenticated`.
- Não use `user_metadata` / `raw_user_meta_data` para permissão: o próprio usuário consegue alterá-lo. Papéis vão em `app_metadata` (definido pelo servidor) ou em tabela própria protegida.
- **Views** ignoram RLS por padrão: crie com `with (security_invoker = true)` (Postgres 15+) ou mantenha fora do schema exposto.
- **Funções `security definer`** expostas via RPC rodam com privilégio do dono: evite; se precisar, `set search_path = ''`, cheque `auth.uid()` dentro, `revoke execute on function f from public, anon, authenticated` e `grant` só a quem precisa. Melhor ainda: deixe a função em schema não exposto pela API.
- **Storage:** buckets privados por padrão; políticas em `storage.objects` usando o dono (ex.: pasta com o `auth.uid()`); bucket público só para conteúdo realmente público.
- **No servidor** (middleware, Server Actions, rotas, Edge Functions), decida acesso com `supabase.auth.getUser()` ou `getClaims()`, nunca com `getSession()`, que não revalida o token. Em Next.js, use `@supabase/ssr` (sessão em cookies).
- **Edge Functions:** mantenha a verificação de JWT ligada, exceto em webhooks (que verificam assinatura própria).
- Rode o **Security Advisor** do painel (avisa tabela sem RLS, funções inseguras) e confira antes de publicar.
- Auth: confirmação de e-mail ligada, URLs de redirect restritas, *rate limits* do Auth revisados, provedor SMTP próprio em produção.

**Teste** em Supabase local (`supabase start`), *branch* ou projeto de teste, com usuários e linhas de teste: com a chave pública e o login do usuário B, tente `select`, `update` e `delete` nos registros de A e altere colunas protegidas do próprio perfil. Tudo deve voltar vazio ou negado; teste também sem login. Em produção, só `select` com contas de teste e com pedido do dono.

## Firebase (Firestore, Realtime Database, Storage)

- A config do Firebase no app (incluindo `apiKey`) não é segredo; restrinja a chave no Google Cloud Console (APIs permitidas, apps/domínios). O que protege os dados são as **Security Rules**.
- Nunca deixe `allow read, write: if true;` nem as regras do "modo de teste" (liberadas até uma data). Comece de `allow read, write: if false;` e abra caso a caso.

```text
rules_version = '2';
service cloud.firestore {
  match /databases/{db}/documents {
    match /tasks/{taskId} {
      allow read, delete: if request.auth != null && resource.data.ownerId == request.auth.uid;
      allow create: if request.auth != null && request.resource.data.ownerId == request.auth.uid
                    && request.resource.data.keys().hasOnly(['ownerId', 'title', 'done']);
      allow update: if request.auth != null && resource.data.ownerId == request.auth.uid
                    && request.resource.data.diff(resource.data).affectedKeys().hasOnly(['title', 'done']);
    }
  }
}
```

- Valide nas regras os campos e tipos aceitos (`hasOnly`, `affectedKeys()`, `is string`, tamanho). Sem isso, o usuário grava `isAdmin: true` no próprio documento.
- **Regras não são filtros:** a consulta precisa ter o mesmo `where` da regra (`where('ownerId', '==', uid)`). "Permission denied" se corrige na consulta, nunca abrindo a regra.
- Papéis via *custom claims* definidos pelo Admin SDK no servidor, não por campo que o usuário escreve.
- Storage e Realtime Database têm regras próprias: configure as duas se usar.
- Admin SDK e arquivo de conta de serviço só no servidor (ignoram as regras).
- App Check reduz abuso de clientes falsos, mas não substitui as regras.
- Teste as regras com o Emulator Suite e `@firebase/rules-unit-testing` (usuário B não lê documento de A).
