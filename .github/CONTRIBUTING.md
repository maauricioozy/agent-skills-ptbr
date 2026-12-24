# Como contribuir

Toda ajuda vale: contar o que não funcionou, sugerir uma ideia, corrigir um texto ou melhorar uma skill.

## Contar um problema ou dar uma ideia

Abra uma [issue](https://github.com/maauricioozy/agent-skills-ptbr/issues/new/choose) e escolha o formulário. Escreva com as suas palavras. Um print ajuda, desde que você cubra nomes e dados pessoais. Falha de segurança tem um caminho próprio, em [SECURITY.md](SECURITY.md).

## Mudar uma skill

Uma skill é um texto que o agente segue. A mudança boa altera uma decisão que ele toma, e dá para ver isso no resultado. Trocar palavras sem mudar o que ele faz costuma ser recusado.

1. Faça um fork e crie um ramo.
2. Rode o mesmo pedido antes e depois da mudança. Os dois resultados vão no pull request.
3. Deixe no `SKILL.md` o que vale sempre. O que só serve em alguns casos vai para `references/`, com um link no ponto em que é usado.
4. Preserve o objetivo da skill e o que ela não tem permissão para fazer.
5. Não inclua nome de cliente, senha, caminho do seu computador nem dado pessoal. Também não fixe um modelo de IA ou um programa.
6. Rode as conferências:

   ```bash
   python scripts/validate_skills.py
   python -m unittest discover -s tests
   ```

7. Atualize o exemplo da skill, em `examples/`, e o [CHANGELOG.md](../CHANGELOG.md), se o comportamento mudou.

Uma regra para todo mundo não deve nascer de um caso isolado. Na dúvida, abra uma issue antes e conte o caso.

Ao participar, você concorda com o [código de conduta](CODE_OF_CONDUCT.md).
