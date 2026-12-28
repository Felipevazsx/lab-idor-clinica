# Mapa mental

```mermaid
mindmap
  root((IDOR))
    O que é
      O site entrega um dado sem conferir de quem é
      Guarda-volumes sem comprovante
    Como acontece
      A pessoa entra com a própria conta
      Troca o número no pedido
      O site entrega
    Por que acontece
      Confere o login
      Esquece de conferir o dono
    Onde procurar
      Dado particular com número no pedido
      Boletos, exames, pedidos, holerites
      Páginas, aplicativos e APIs
    Como defender
      Filtrar pelo dono em todo pedido
      Registrar quem pediu o quê
      Alertar quando o dono é outro
```

**Para saber se é IDOR, duas perguntas:** o dado é de outra pessoa? O site entregou? Só é se as duas respostas forem sim.
