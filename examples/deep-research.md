# Exemplo: deep-research

Pedido e relatório de verdade, no Claude Code 2.1.357 com o Sonnet 5.6, em 24/12/2026. Levou 3 minutos e meio. A padaria é inventada, as fontes são reais.

> **É um exemplo do formato, não um guia de segurança de alimentos.** O relatório está como o agente entregou, com os títulos um nível menores. Depois, foram conferidos de novo nas páginas citadas os achados sobre geladeira, freezer e mofo e os artigos da Lei 15.224/2025, incluindo a revogação da lei antiga. As outras linhas não passaram por essa segunda leitura.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../docs/telas/pesquisa-escuro.png">
  <img src="../docs/telas/pesquisa-claro.png" alt="A pergunta, a resposta curta e quatro achados do relatório, cada um com a fonte e a confiança.">
</picture>

## O pedido

> Faça uma pesquisa profunda para mim: guardar pão na geladeira conserva melhor? Quero saber o que fazer com o pão francês que sobra na padaria e o que orientar ao cliente. Limite: 10 fontes lidas e 12 afirmações centrais.

## O que observar

- A resposta vem na primeira linha.
- Cada achado diz quanto a prova vale. "A geladeira atrasa o mofo" saiu com confiança baixa, porque a fonte não mostra medições.
- O relatório separa o que leu do que é recomendação dele: "não achei estudo com pão francês já assado e congelado".
- Achou uma lei revogada que ainda é muito citada.
- Termina com o que não conseguiu verificar.

## A resposta

**Não: a geladeira não conserva melhor o pão.** Ela atrasa o mofo, mas faz o pão endurecer mais depressa. Para guardar por mais de um dia, use o **freezer**.

### O que fazer na padaria

1. **Não guarde pão francês na geladeira.**
2. **Separe a sobra no mesmo dia** e descarte o que tiver mofo.
3. **Para doar**, a lei permite, desde que o alimento continue seguro e nutritivo. Quem doa direto ao beneficiário precisa que um **profissional legalmente habilitado ateste a qualidade**, na forma de regulamento. Fale com seu responsável técnico antes de começar.
4. **Para aproveitar** (torrada, farinha de rosca), é prática comum, mas não li nenhuma fonte sobre isso. Confirme com a vigilância sanitária local e identifique o lote com data.
5. **Para congelar**, faça isso com o pão ainda fresco, bem fechado, e use logo. Isso é recomendação minha: não achei estudo com pão francês já assado e congelado.

### O que dizer ao cliente (pode ir no balcão)

> **Seu pão, do melhor jeito**
> - O ideal é comer no mesmo dia.
> - Para o dia seguinte: saco plástico fechado, fora da geladeira (miolo macio, casca mole) ou saco de papel ou pano (casca firme, miolo mais seco).
> - Para mais dias: congele bem fechado.
> - Pão amanhecido: borrife um pouco de água, leve ao forno por poucos minutos e coma logo.
> - Geladeira não: o pão endurece mais rápido.
> - Viu mofo? Jogue fora.

### Achados e confiança

| Achado | Confiança | Ressalva |
|---|---|---|
| A geladeira (cerca de 4 °C) envelhece o pão mais rápido que o ambiente ou o freezer ([estudo de 2011](https://agris.fao.org/search/en/records/65df4ed90f3e94b9e5d73a52), [Quadram](https://quadram.ac.uk/blogs/what-is-the-best-way-to-store-bread/)) | Média | Só li o resumo do estudo, e nenhuma das duas testou pão francês |
| O freezer retarda o envelhecimento, mas não o interrompe (mesmas fontes) | Média | Sem prazo medido para pão francês |
| A geladeira atrasa o mofo ([Quadram](https://quadram.ac.uk/blogs/what-is-the-best-way-to-store-bread/)) | Baixa | Sem medições |
| Plástico mantém o miolo macio e amolece a casca; pano faz o contrário ([King Arthur](https://kingarthurbaking.com/blog/2020/07/08/the-best-way-to-store-yeast-bread)) | Baixa | Teste de 24 h com outro tipo de pão; o saco de papel é extrapolação minha |
| A casca puxa umidade do miolo e acelera o endurecimento ([estudo de 2011](https://agris.fao.org/search/en/records/65df4ed90f3e94b9e5d73a52)) | Baixa | É um fator secundário |
| Água e forno recuperam o pão por poucas horas ([America's Test Kitchen](https://www.americastestkitchen.com/how-tos/8226-how-to-revive-stale-bread)) | Baixa | Dica culinária, sem dados |
| Em pão francês **pré-assado** congelado, mais tempo de freezer (até 56 dias) deu pão mais firme e menor ([SciELO](https://www.scielo.br/j/cta/a/L4FNSNcwKKZy5xbRBvXqVSh/?lang=en)) | Média | Não vale automaticamente para pão já assado |
| Pão com mofo visível vai fora, e os vizinhos devem ser inspecionados ([UConn](https://extension.uconn.edu/publication/handling-food-with-mold/)) | Alta | |
| A [Lei 15.224/2025](https://www2.camara.leg.br/legin/fed/lei/2025/lei-15224-30-setembro-2025-798048-publicacaooriginal-176570-pl.html) permite doar alimentos preparados que continuem seguros | Alta | |
| O doador só responde civilmente se houver dolo (intenção), e a doação não é relação de consumo (mesma lei) | Alta no texto | Não dispensa as normas sanitárias |
| Quem doa direto precisa do atestado de um profissional habilitado (mesma lei) | Média | Não achei o regulamento |
| A [RDC 216 da Anvisa](https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2004/res0216_15_09_2004.html) vale para padarias e não traz regra específica sobre sobra de pão | Média | Regras estaduais e municipais não foram verificadas |

**Atenção:** a Lei 14.016/2020, ainda muito citada sobre doação, **foi revogada** pela 15.224/2025.

### Limites da pesquisa

- **Fontes:** li 9 das 10 permitidas. Outras páginas falharam por bloqueio, erro ou texto ilegível, entre elas a do USDA sobre mofo.
- **Verificação:** três avaliadores separados checaram as 12 afirmações (fidelidade à fonte, contradições e força da evidência). Nenhuma foi refutada, mas várias são fracas, como mostra a tabela.
- **Não verificado:**
  - prazo de freezer (os "3 meses" só apareceram em resumos de busca);
  - segurança e validade de farinha de rosca e torrada caseiras da padaria;
  - regras para vender pão amanhecido.
- **Em aberto:** em que cidade e estado fica a padaria? Um avaliador lembrou, sem verificar, que São Paulo tem a [Portaria CVS 5/2013](https://www.legisweb.com.br/legislacao/?id=253540), que pode tratar de sobras.

Se quiser, transformo o texto do balcão em um cartaz para imprimir.

[Voltar para a página principal](../README.md#o-que-elas-fazem)
