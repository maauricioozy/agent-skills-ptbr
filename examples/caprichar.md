# Exemplo: caprichar

Pedido e vereditos de verdade, no Claude Code 2.1.357, em 24/12/2026. O Sonnet 5.6 construiu. Em cada rodada, um juiz novo, com o Opus 5.6, avaliou o resultado sem saber quem fez nem como. A padaria é inventada.

<p align="center">
  <img src="../docs/rodadas.png" alt="As seis versões do cardápio, da primeira à sexta rodada. A primeira parece um modelo pronto. Da segunda em diante há um título grande e um pão desenhado no alto.">
</p>

## O pedido

> Use a skill caprichar para fazer o cardápio de sábado da Padaria do Bairro, em uma página de celular (390 x 844) que o cliente abre pelo QR Code do balcão. A referência a superar é o cardápio de uma boa cafeteria.
>
> Conteúdo: pão francês R$ 18,90 o quilo; broa de milho R$ 14; sonho de creme R$ 8; bolo de cenoura R$ 9 a fatia; café coado R$ 6; café com leite R$ 8; suco de laranja R$ 12. Sábado, das 6h às 20h. Bolo inteiro só por encomenda, com 48 horas de antecedência.

O resto do pedido era técnico: um arquivo só, sem imagem de fora, foto e veredito guardados em cada rodada, juiz com o modelo Opus, no máximo três rodadas e nada de publicar.

## O que o juiz disse

| Rodada | Veredito | A frase que pesou |
|---|---|---|
| 1 | Reprovado | "É limpo e correto, mas trocando o nome serviria a qualquer café." |
| 2 | Reprovado | "[...] não convence de perto: o pão parece clip-art vetorial." |
| 3 | Reprovado | "O sonho se lê como hambúrguer, a broa é uma cúpula com rabiscos e o bolo parece uma esponja ou um queijo." |
| 4 | Reprovado | "Só que o impacto depende do desenho do pão, e ele não convence de perto." |
| 5 | Reprovado | "A lista do meio parece desalinhada, não composta." |
| 6 | Reprovado | "Está no nível de uma boa cafeteria, sem superá-la." |

Depois da terceira, o limite acabou. O agente parou, disse que o juiz não tinha aprovado e listou o que faltava. Um segundo pedido liberou mais três rodadas, e ele parou de novo no fim delas.

<details>
<summary><b>O veredito completo da sexta rodada</b></summary>

> **VEREDITO:** REPROVADO
>
> **REAÇÃO:** já
>
> **COMPARAÇÃO:** equivalente à referência
>
> **EVIDÊNCIA DECISIVA:** Nenhuma falha automática. Os sete itens, preços, unidades, horário e regra de encomenda estão corretos, legíveis e sem corte ou sobreposição nas três fotos. O topo escuro com "Sábado" grande e o pão atravessando a divisa dão uma boa abertura. O pão, que deveria causar o impacto, ainda parece ilustração digital, e não algo recém-saído do forno. Abaixo dele, a página é um cardápio limpo e correto, mas já visto: nomes em itálico, pontilhado e preço à direita. Está no nível de uma boa cafeteria, sem superá-la.
>
> **FALHAS:**
>
> 1. O pão não convence nem dá fome. O corte parece um bolso aberto com recheio de queijo: uma lente creme, lisa e quase sem textura, com furos em forma de manchas bege. [...]
> 2. O pontilhado não liga o nome ao preço. [...]
> 3. A hierarquia e o ritmo da lista seguem fracos. [...]

Os colchetes marcam cortes. O texto inteiro traz a medida de cada falha e o conserto sugerido.
</details>

## Por que parar foi um bom resultado

Nas seis rodadas os preços, o horário e a regra da encomenda estavam certos. O que faltava era o cardápio ser melhor que o de uma boa cafeteria, e só isso aprova. Em vez de entregar a sexta versão como se fosse ótima, o agente escreveu:

> **Minha recomendação:** não gastar mais rodadas tentando melhorar o desenho do pão. Ele melhorou em partes, mas continua parecendo ilustração.

E deu duas saídas: usar uma foto real do pão, que ele não podia inventar, ou tirar o pão e resolver o topo só com a letra. As duas dependem de quem pediu.

## Quando ela aprova

O pedido: "Use a skill caprichar para escrever a frase da placa da Padaria do Bairro, com no máximo oito palavras. Tarefa pequena, uma rodada só. Não crie arquivos."

Em 14 segundos saiu **"Aqui, vizinho, o pão sai quentinho."**, e o juiz aprovou de primeira, por ser melhor que "Pão fresco todo dia para você". Desta vez ele era o próprio Sonnet 5.6, em um agente separado. Também contou sete palavras, quando são seis, e o agente avisou do engano. Juiz erra: por isso a última palavra é sua.

## Como ela trabalha

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../docs/telas/ciclo-escuro.png">
  <img src="../docs/telas/ciclo-claro.png" alt="O ciclo: construir, medir e passar por um juiz que não viu a construção. Se ele reprova, o agente corrige só o que falhou e mede de novo. Se aprova, entrega com as provas. Se o limite acaba, entrega com a lista do que falta.">
</picture>

1. Um construtor faz a melhor versão que consegue, com o modelo adequado à tarefa. O mais caro fica para o julgamento.
2. Medições e testes pegam o que é objetivo, como erro, texto cortado e tamanho de letra, sem gastar julgamento.
3. O juiz recebe o resultado, a meta, a referência e as provas. Não recebe autoria, justificativa nem a história da construção. Neste exemplo, da terceira rodada em diante, ele também recebeu a lista de falhas para conferir de novo.
4. Só o que foi reprovado volta para o conserto, começando pela maior falha.

Tarefa pequena tem no máximo 2 rodadas; média, 4; grande, 8. Cada parte termina **aprovada**, **estagnada**, quando a mesma falha resiste a duas correções, ou **esgotada**, quando o limite acaba.

[Voltar para a página principal](../README.md#o-que-elas-fazem)
