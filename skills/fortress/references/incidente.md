# Incidente ou suspeita

Sinais: chave ou senha exposta; conta invadida; dados aparecendo onde não deviam; processo desconhecido; CPU alta sem motivo (minerador); tráfego ou cobrança anormais; arquivos ou usuários novos no servidor; site alterado; alerta do provedor.

## 1. Primeiro, não piore

- **Preserve antes de mudar** servidor ou conta invadidos: não apague arquivos suspeitos, não reinicie o servidor e não restaure *backup* por cima antes de guardar evidências. Exporte logs do período (app, servidor, provedor de cloud, banco), anote horários e, em VM, peça um *snapshot* do disco.
- **Não interaja com o atacante** nem rode ferramentas ofensivas contra os IPs dele.
- **Exceção: credencial exposta se rotaciona na hora**, sem esperar a coleta (os logs do provedor continuam disponíveis).
- Ações em produção seguem [acoes.md](acoes.md). Em incidente ativo, o pedido do dono basta: diga em uma linha o que vai fazer e por quê.

## 2. Contenha (com o dono)

Conforme o caso, nesta ordem de prioridade:

1. **Credencial exposta:** rotacione e revogue a antiga; confira nos logs do provedor se foi usada ([segredos.md](segredos.md)).
2. **Conta invadida:** encerre as sessões, troque a senha, revise MFA e e-mail de recuperação, revise o que mudou recentemente na conta.
3. **Servidor comprometido:** isole da rede (regra de firewall, *security group*) em vez de desligar; guarde o *snapshot*; reconstrua de imagem limpa, não "limpe" o servidor invadido.
4. **Dados expostos** (bucket ou banco aberto): feche o acesso público, depois avalie nos logs o que foi acessado.
5. **Cobrança disparada** (chave de IA ou cloud abusada): revogue a chave, ponha teto de gastos, contate o suporte do provedor.

## 3. Entenda e corrija

Descubra a porta de entrada (chave vazada, falha no código, senha fraca, dependência), corrija a causa e adicione um teste ou um controle que teria impedido. Procure se a mesma falha existe em outros lugares.

## 4. Registre e comunique

Linha do tempo curta: quando começou, quando foi percebido, o que foi afetado, o que foi feito. O dono decide quem precisa ser avisado (usuários, clientes, provedores). Obrigações legais de notificação estão fora do escopo desta skill: recomende que o dono procure orientação adequada.

## 5. Quando chamar ajuda

Dados de muitas pessoas, dinheiro desviado, ransomware ou sistema de empresa: recomende acionar um profissional ou empresa de resposta a incidentes cedo, antes de mexer muito no ambiente.
