# Ataque x defesa

| O que o atacante faz | Sinal que aparece | O que impede ou avisa |
|---|---|---|
| Entra com a própria conta | `POST /login 302` | Nada a barrar: o login é legítimo |
| Olha o próprio número no endereço | `paciente=1 GET /consultas/12 200` | Nada a barrar: a consulta é dela |
| Troca o número por outro | `paciente=1 GET /consultas/13 200` | Conferir o dono em todo pedido, no servidor |
| Repete com vários números | Mesmo paciente pedindo muitos números seguidos | Alerta por quantidade e limite de pedidos |
| Tenta na versão corrigida | `paciente=1 GET /consultas/13 404` | O dado não sai. A tentativa fica no log |

**Para ler o log:** 200 em consulta alheia é acesso que deu certo. 401, 403 e 404 são pedidos barrados ou sem resultado.

O alerta por quantidade e o limite de pedidos são recomendações. Não foram feitos neste laboratório.
