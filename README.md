# A porta que não confere o crachá

Laboratório de pentest web sobre **IDOR** (OWASP Top 10, quebra de controle de acesso): quando um site entrega um dado sem conferir se ele é de quem pediu.

> **Não coloque este site na internet.** Ele tem uma falha de propósito. Use só no seu computador.
> A clínica, os pacientes e as consultas são inventados.

## A ideia em uma comparação

Imagine um guarda-volumes que entrega qualquer mochila a quem disser o número, sem pedir o comprovante. O site com a falha faz isso com consultas médicas: basta trocar o número no endereço.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `alvo/` | O site da clínica em duas versões: com a falha (porta 5000) e corrigida (porta 5001) |
| `deteccao/` | Um programa curto que lê o log e avisa quando alguém abre a consulta de outra pessoa |
| `docs/` | [Relatório](docs/relatorio.md), [ataque x defesa](docs/ataque-x-defesa.md) e [mapa mental](docs/mapa-mental.md) |
| `evidencias/` | Imagens dos testes |

## Como rodar

Você precisa de Linux com Docker. A montagem usa internet; depois dela, o laboratório funciona sem.

```bash
cd alvo
cp clinica.env.exemplo clinica.env   # troque as três senhas
sudo bash construir.sh
sudo bash ligar.sh
python3 testar.py                    # deve terminar com 14 de 14
```

## Como repetir o teste

1. Abra `http://127.0.0.1:5000` e entre como `ana`, com a senha que você pôs em `clinica.env`.
2. A lista mostra só as consultas 12 e 15.
3. Abra a 12 e troque o número no endereço para 13. Aparece a consulta de outro paciente.
4. Repita em `http://127.0.0.1:5001`. A resposta é "Consulta não encontrada".

## Como detectar

```bash
cd deteccao
python3 detectar.py
```

O `acessos.log` de exemplo traz linhas do meu teste, com os horários ocultos. Para usar o seu log, dentro da pasta `deteccao`:

```bash
sudo docker logs clinica-vulneravel > acessos.log
```

**Limitação conhecida:** o programa ainda não olha a resposta do site. No exemplo saem três alertas, mas o do meio (`ALERTA - 13`) foi um pedido barrado com 401, em que nada foi entregue. O próximo passo é separar tentativa de acesso que deu certo. A lista de donos também está fixa no código e só conhece as consultas 11 a 15.

## Como foi feito

Estudei com uma IA (Claude Code) no papel de mentor. Ela preparou o site, os scripts de montagem e a base da documentação. Eu fiz o ataque, li o log, escrevi o `detectar.py` com orientação, e testei a versão corrigida.

## Limpeza

```bash
sudo docker rm -f clinica-vulneravel clinica-corrigida
```

Licença [MIT](LICENSE).
