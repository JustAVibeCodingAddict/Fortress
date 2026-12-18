# Controle de acesso: quem pode ver e alterar o quê

A falha mais comum: a tela esconde o botão, mas a API entrega o dado para quem pedir.

## 1. Regras

1. **Negar por padrão.** Toda rota, server action, função RPC, resolver GraphQL e job que lê ou altera dados checa permissão no servidor. Rota pública é exceção marcada de propósito.
2. **Dono vem da sessão.** Filtre pela identidade autenticada, nunca por um `userId` enviado pelo cliente.
3. **Cheque o objeto, não só a rota.** Estar logado não basta: aquele registro pertence a este usuário (ou ao tenant dele)?
4. **Um lugar só.** Centralize a checagem (camada de acesso a dados, *policy*, *decorator*, RLS) para não esquecer em uma rota.
5. **UUID não é controle de acesso.** ID difícil de adivinhar ajuda, mas não substitui a checagem.

```python
# errado: qualquer usuário logado lê qualquer tarefa
task = db.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
# certo: o dono vem da sessão; tarefa de outro vira 404
task = db.execute("SELECT * FROM tasks WHERE id = ? AND user_id = ?", (task_id, session["uid"])).fetchone()
if task is None:
    abort(404)
```

## 2. Atribuição em massa

Não grave o corpo da requisição direto no banco (`User.update(req.body)`, `Model(**data)`). Aceite uma lista explícita de campos. Campos como `role`, `is_admin`, `user_id`, `tenant_id`, `price`, `balance`, `verified` nunca vêm do cliente. Em Pydantic/Zod, rejeite campos extras.

## 3. Resposta

Devolva só os campos que a tela precisa. Não serialize o objeto inteiro (vaza hash de senha, e-mail de outros, campos internos). Para objeto de outro usuário, responda 404 em vez de 403 quando a existência do objeto for informação sensível.

## 4. Papéis e admin

- Papéis checados no servidor; o frontend só reflete.
- Rotas de admin separadas, com checagem própria e MFA para quem é admin.
- Ninguém promove a si mesmo; mudança de papel fica registrada em log.

## 5. Multi-tenant (empresas, times, workspaces)

Todo registro tem `tenant_id`, e toda consulta filtra por ele, de preferência de forma automática (RLS no Postgres, escopo padrão no ORM). Convites e troca de tenant checam se o usuário pertence ao destino. Cache, arquivos e filas também separados por tenant.

## 6. Lógica de negócio

- Quantidades, preços, descontos e saldos calculados no servidor.
- Ações que não podem repetir (cupom, saque, voto) usam transação, restrição `UNIQUE` ou trava, contra condições de corrida.
- Fluxos em etapas (checkout, onboarding) checam no servidor se a etapa anterior foi concluída.

## 7. Testes negativos (obrigatórios para cada rota com dado de usuário)

```text
sem login → 401 ou redirect
usuário B lendo recurso do usuário A → 404 (ou 403)
usuário B alterando ou apagando recurso de A → 404 (ou 403), e o dado de A não muda
usuário comum em rota de admin → 403
campo proibido no corpo (role=admin) → ignorado ou 400
```
