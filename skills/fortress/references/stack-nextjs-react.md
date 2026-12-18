# Next.js, React, Vite e SPAs

## Atualize primeiro

Use o patch mais recente da sua linha de `next`, `react` e `react-server-dom-*` e rode `npm audit`. Não confie em listas fixas de versões: elas envelhecem. Referência do que já aconteceu: abaixo de 15.2.3/14.2.25 há bypass de middleware (CVE-2025-29927); React Server Components tiveram em 2025 execução remota de código sem login, explorada ativamente (CVE-2025-55182), seguida de falhas de DoS e exposição de código (CVE-2025-55184, -55183, -67779).

## Next.js (App Router)

- **Middleware não é a sua autorização.** Use-o para redirecionar, mas cheque login e permissão perto do dado: em cada Server Action, Route Handler e na camada de acesso a dados. Com Supabase, autorize com `getUser()`/`getClaims()`, não `getSession()`.
- **Server Actions são endpoints HTTP públicos.** Qualquer um pode chamá-las com qualquer argumento. Dentro de cada uma: autentique, autorize sobre o objeto, valide a entrada (Zod).

```ts
"use server";
export async function deleteTask(taskId: string) {
  const session = await auth();
  if (!session) throw new Error("unauthorized");
  const id = z.string().uuid().parse(taskId);
  await db.task.deleteMany({ where: { id, userId: session.user.id } }); // dono vem da sessão
}
```

- Concentre leitura de dados numa camada (DAL) com `import "server-only"`, para que segredos e consultas não vazem para componentes de cliente.
- Props de Server Component para Client Component vão para o navegador: passe só os campos necessários, nunca o objeto do banco inteiro.
- `NEXT_PUBLIC_*` vai para o bundle. Segredos sem esse prefixo e lidos só no servidor.
- **Cache:** não guarde resposta personalizada em cache compartilhado (`unstable_cache`, `fetch` com cache, ISR) sem a identidade do usuário na chave; páginas com dados do usuário devem ser dinâmicas.
- `next/image`: restrinja `images.remotePatterns` a domínios conhecidos (evita uso do otimizador como proxy).
- Cabeçalhos de segurança em `next.config` (`headers()`); CSP com *nonce* conforme a documentação do Next.js.
- `redirect()` com destino vindo do usuário: só caminhos internos.
- Rotas de API e Server Actions de admin: checagem de papel no servidor, não só esconder a página.

## React (qualquer framework)

- Não use `dangerouslySetInnerHTML` com dado do usuário sem sanitizar (DOMPurify).
- Links com URL do usuário: aceite só `http:`/`https:` (bloqueie `javascript:`).
- Estado do cliente (Redux, Zustand, localStorage) é editável pelo usuário: nunca decida permissão por ele.

## Vite, Create React App e SPAs em geral

- **Tudo que está no bundle é público**, incluindo variáveis `VITE_`/`REACT_APP_`. Segredo nenhum no frontend.
- A SPA não protege dados: toda checagem fica na API ou nas regras do banco ([stack-supabase-firebase.md](stack-supabase-firebase.md)).
- Token de sessão: prefira cookie `HttpOnly` emitido pela API a `localStorage`.
- *Source maps* públicos expõem o código-fonte; não é segredo, mas desative em produção se não precisar.
