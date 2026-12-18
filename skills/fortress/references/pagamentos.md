# Pagamentos, checkout e webhooks

## 1. Não toque em dados de cartão

Use checkout hospedado ou componentes do provedor (Stripe Checkout/Elements, Mercado Pago Checkout Pro/Bricks, PayPal, Pagar.me). O número do cartão nunca passa pelo seu servidor nem pelo seu banco. Isso reduz muito o que você precisa proteger (e o escopo do PCI DSS).

## 2. O servidor decide o valor

- O cliente envia só o que quer comprar (ID do produto ou plano, quantidade). Preço, desconto, frete e total são calculados no servidor ou definidos no provedor (`price_id`).
- Cupons e créditos validados no servidor, com uso único garantido por transação ou restrição no banco.
- Assinaturas: o plano do usuário vem do provedor (via webhook), não de um campo que o cliente consegue alterar.

## 3. Libere só pelo webhook

O redirect para `/sucesso` não prova pagamento: qualquer um abre essa URL. Libere o produto quando chegar a confirmação do provedor:

- **Stripe:** em `checkout.session.completed`, só se `payment_status == "paid"`. Com boleto e outros métodos assíncronos, o evento chega `unpaid`: espere `checkout.session.async_payment_succeeded` e trate `async_payment_failed`.
- **Mercado Pago e outros:** consulte o pagamento na API pelo ID recebido e libere só com status aprovado.
- Confira se valor, moeda e pedido (`metadata`, `client_reference_id`) batem com o que o seu servidor criou.

## 4. Webhooks seguros

- **Verifique a assinatura** com a biblioteca oficial e o segredo do webhook (no Stripe, `constructEvent` com o corpo **bruto**; *parsers* de JSON antes da verificação quebram a assinatura).
- Quando o provedor não assina, consulte o status do pagamento na API dele usando o ID recebido, em vez de confiar no corpo.
- **Idempotência:** guarde o ID do evento e ignore repetidos (provedores reenviam).
- Responda rápido (2xx) e processe pesado em fila.
- O endpoint não exige login do usuário, mas aceita só eventos com assinatura válida.

## 5. Chaves

Chave secreta (`sk_live`) só no servidor; chave publicável no frontend. Chaves de teste e de produção separadas por ambiente. Use chaves restritas quando o provedor oferecer. Vazou: rotacione já ([segredos.md](segredos.md)).

## 6. Reembolsos e ações administrativas

Só para papéis autorizados, com log de quem fez. Valores máximos e confirmação para operações grandes.

## 7. Testes mínimos

Alterar o preço no corpo da requisição não muda o valor cobrado; webhook com assinatura inválida é rejeitado; o mesmo evento enviado duas vezes libera o produto uma vez só; abrir `/sucesso` sem pagar não libera nada.
