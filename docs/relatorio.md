# Relatório: acesso a consultas de outros pacientes (IDOR)

| | |
|---|---|
| Alvo | Clínica Vida Plena, site fictício de laboratório |
| Data | 28/12/2026 |
| Autor | Felipe Vaz |
| Classificação | CWE-639; A01:2025 Broken Access Control (OWASP Top 10) |
| Gravidade | CVSS 3.1: **6.5 (média)**, `AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N` |
| Situação | Corrigida e retestada |

## Resumo

Um paciente logado conseguia ler a consulta de outro trocando o número no endereço da página. O site conferia quem tinha entrado, mas não de quem era a consulta.

## Escopo e regras

Os horários foram ocultados nos registros e nas imagens.

- **Dentro:** `127.0.0.1:5000` (com a falha) e `127.0.0.1:5001` (corrigida), em uma máquina virtual própria.
- **Fora:** qualquer outro endereço.
- Durante o ataque, a máquina ficou sem internet ([evidência](../evidencias/01-sem-internet.png)).
- Só uma consulta alheia foi aberta, a 13. Uma já prova a falha, e o teste deve ler o mínimo de dados alheios.

## Método

Teste manual no navegador, com o OWASP ZAP em modo protegido registrando os pedidos. No Burp Suite, a tela equivalente é a HTTP history.

## Passo a passo

1. Login como `ana` na porta 5000. A lista mostra só as consultas 12 e 15 ([evidência](../evidencias/02-lista-da-ana.png)).
2. Abertura da consulta 12, em `/consultas/12`.
3. Troca do número no endereço para `/consultas/13`.
4. O site respondeu 200 e mostrou uma consulta de 04/12/2026, que não está na lista da Ana ([evidência](../evidencias/03-consulta-de-outro-paciente.png), [pedidos no ZAP](../evidencias/04-pedidos-no-zap.png)).

## Causa

A busca usava só o número recebido:

```sql
SELECT * FROM consultas WHERE id = ?
```

## Impacto

Qualquer paciente com login poderia ler consultas de outros, uma por uma. São dados de saúde, sensíveis pela LGPD. O CVSS mede a parte técnica; em uma clínica de verdade, o tipo de dado pesaria para tratar a correção como urgente.

## Rastro e detecção

O log registra quem estava logado:

```text
2026-12-28T--:--:-- ip=172.17.0.1 paciente=1 GET /consultas/13 200
```

O paciente 1 é a Ana, e a consulta 13 é do paciente 2 ([evidência](../evidencias/05-rastro-no-log.png)). A linha sozinha parece normal. O alerta só é possível comparando com o dono da consulta, e é isso que o [`detectar.py`](../deteccao/detectar.py) faz ([evidência](../evidencias/07-alertas.png)).

**Limitação:** o programa alerta também em pedidos barrados. Ele ainda precisa olhar a resposta do site.

## Correção

A busca passou a exigir também o paciente logado:

```sql
SELECT * FROM consultas WHERE id = ? AND paciente_id = ?
```

Trocar os números por códigos difíceis de adivinhar dificulta, mas não corrige: quem tiver o código continua entrando.

## Reteste

Na porta 5001, como Ana, a consulta 12 abriu (200) e a 13 devolveu "Consulta não encontrada" (404) ([evidência](../evidencias/06-reteste-corrigida.png)).

## Observação adicional

O cabeçalho `Server` mostra as versões do Werkzeug e do Python. É informativo: não abre uma falha sozinho, mas ajuda quem procura versões antigas.

## Conclusão, nas minhas palavras

> A Ana conseguiu, por acidente ou não, porque não tinha proteção. Com a vulnerabilidade corrigida, na 5001, ela já não tinha mais acesso a consultas que não eram dela.

## Referências

- [OWASP Top 10:2025](https://owasp.org/Top10/2025/)
- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [CWE-639](https://cwe.mitre.org/data/definitions/639.html)
