# Checklist — Mudança em produção (ACT-6)

Referências: [../core/autorizacao-mudancas.md](../core/autorizacao-mudancas.md), [../core/gates.md](../core/gates.md) (G6), [T07](../templates/T07-aprovacao-mudanca.md), [T08](../templates/T08-plano-rollback.md).

## Antes da janela
- [ ] `CHG-` aprovado (T07) por pessoa autorizada; em `P2`/`P3`, aprovador ≠ implementador.
- [ ] A mudança corresponde exatamente aos itens aprovados (sem acréscimos).
- [ ] Janela, comunicação e contatos de emergência definidos.
- [ ] Avaliação de impacto (serviços, usuários, dados) registrada; irreversibilidade destacada e confirmada.
- [ ] *Backup* verificado quando dados ou configuração forem afetados.
- [ ] Plano de *rollback* (T08) com gatilhos objetivos; ensaiado em homologação quando viável.
- [ ] Testes em homologação concluídos (evidência `EV-`), ou ausência de homologação justificada no plano aprovado com risco aceito por escrito (`EXC-`/T04).
- [ ] Lançamento: decisão do G5 referenciada; se não for `APROVADO`/`APROVADO COM EXCEÇÕES`, a decisão de risco (`EXC-`) e seu aprovador estão registrados.
- [ ] Artefato a implantar é o artefato verificado (*digest*/assinatura).
- [ ] Monitoramento e critérios de parada prontos.
- [ ] O executor tem credencial dedicada, atribuível e de menor privilégio; se for um agente, ele está nomeado na aprovação.

## Durante a janela
- [ ] Cada passo é registrado (o quê, onde, quando, resultado).
- [ ] Métricas e alertas acompanhados; gatilho de *rollback* disparado → executar T08 sem improviso.
- [ ] Nenhuma ação fora do escopo aprovado; desvio necessário → parar e pedir aditivo.

## Depois da janela
- [ ] Verificação pós-mudança funcional e de segurança (evidência `EV-`).
- [ ] Achados relacionados atualizados (`CORRIGIDO_AGUARDANDO_RETESTE` → reteste).
- [ ] Comunicação de encerramento; T07 fechado com resultado.
- [ ] Artefatos temporários (contas, regras, arquivos) removidos e registrados.
- [ ] **Decisão do G6** registrada.
