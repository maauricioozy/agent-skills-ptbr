<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/capa-escuro.png">
    <img src="docs/capa-claro.png" alt="Skills em português. Métodos prontos para o seu agente trabalhar melhor.">
  </picture>
</p>

Três skills em português para quem usa o Claude Code ou o Codex: uma tira o jeito de robô do texto, uma pesquisa a fundo e confere as fontes, e uma refaz o trabalho que um juiz independente reprovou.

Skill é um guia que o agente lê na hora certa. Você pede com as suas palavras, e ele já sabe o método, sem você repetir as mesmas instruções em toda conversa.

<p>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licen%C3%A7a-MIT-0f7b6c?style=flat-square" alt="Licença MIT"></a>
  <img src="https://img.shields.io/badge/Claude%20Code%20%C2%B7%20Codex-141416?style=flat-square" alt="Claude Code e Codex">
  <a href="https://github.com/maauricioozy/agent-skills-ptbr/releases/latest"><img src="https://img.shields.io/github/v/release/maauricioozy/agent-skills-ptbr?style=flat-square&label=vers%C3%A3o&color=0f7b6c" alt="Versão mais recente"></a>
  <a href="https://github.com/maauricioozy/agent-skills-ptbr/actions/workflows/testes.yml"><img src="https://img.shields.io/github/actions/workflow/status/maauricioozy/agent-skills-ptbr/testes.yml?branch=main&style=flat-square&label=testes&color=0f7b6c" alt="Situação dos testes"></a>
</p>

**[Baixar](https://github.com/maauricioozy/agent-skills-ptbr/releases/latest)** · **[Instalar](#instalar)** · **[Como usar](#como-usar)** · **[English](README.en.md)**

<p align="center">
  <img src="docs/demo.gif" alt="Uma mensagem cheia de enfeite vira um texto natural com os mesmos dados. Uma pesquisa mostra cada achado com a fonte e a confiança. Um cardápio passa por um juiz, que reprova e diz por quê.">
</p>

<p align="center"><sub>Pedidos e respostas de verdade, no Claude Code com o Sonnet 5.6 e, no papel de juiz, o Opus 5.6. A espera foi cortada, e os riscos e as cores entraram na montagem. A padaria é inventada.</sub></p>

## O que elas fazem

### humanizar-pt: tira o jeito de robô do texto

Corta muleta, frase que não diz nada e elogio automático. Data, preço, nome e promessa ficam como estavam. Você recebe primeiro o texto pronto para usar.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/telas/humanizar-escuro.png">
  <img src="docs/telas/humanizar-claro.png" alt="Antes e depois de uma mensagem de WhatsApp. Os trechos sem função aparecem riscados, e a data, o horário e o prazo continuam iguais.">
</picture>

[Ver o pedido e a resposta completos](examples/humanizar-pt.md)

### deep-research: pesquisa a fundo e tenta derrubar o que achou

Divide a pergunta em partes, lê até 15 fontes e confere três vezes cada afirmação importante antes de responder. Cada achado sai com a fonte e com a confiança: alta, média ou baixa. O que não deu para confirmar também aparece.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/telas/pesquisa-escuro.png">
  <img src="docs/telas/pesquisa-claro.png" alt="A pergunta: guardar pão na geladeira conserva melhor? Abaixo, a resposta e quatro achados, cada um com a fonte e a confiança alta, média ou baixa.">
</picture>

[Ver o relatório completo](examples/deep-research.md)

### caprichar: chama um juiz que não viu o trabalho ser feito

Um agente constrói, e outro julga sem saber quem fez nem como. O que o juiz reprova volta para o conserto, e o que já estava bom fica. O número de rodadas tem limite. Se ele acabar sem aprovação, você recebe a lista do que falta, em vez de um "ficou ótimo".

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/telas/caprichar-escuro.png">
  <img src="docs/telas/caprichar-claro.png" alt="Um cardápio de padaria na primeira e na sexta rodada, com a frase do juiz sobre cada uma. O juiz reprovou as seis.">
</picture>

[Ver as seis rodadas e o que o juiz disse de cada uma](examples/caprichar.md)

## Instalar

Você precisa do Claude Code ou do Codex funcionando e do [Git](https://git-scm.com/downloads) instalado. As skills são arquivos de texto: não há conta nova nem chave para pagar.

Os comandos vão no terminal. No Windows, abra o menu Iniciar e digite **Terminal**. No Mac, procure **Terminal** no Spotlight. Cole a linha, aperte Enter e espere a confirmação.

### No Claude Code

```powershell
claude plugin install skills-ptbr --marketplace maauricioozy/agent-skills-ptbr
```

Depois, abra uma conversa nova. Se você já está em uma, digite isto nela, em vez do comando de cima:

```text
/plugin install skills-ptbr --marketplace maauricioozy/agent-skills-ptbr
```

### No Codex

São duas linhas, uma de cada vez. Depois, abra uma conversa nova.

```powershell
codex plugin marketplace add maauricioozy/agent-skills-ptbr
```

```powershell
codex plugin add skills-ptbr@agent-skills-ptbr
```

### No site e no aplicativo do Claude

Aqui não precisa do Git nem do terminal. Cada skill é um ZIP, e você envia só as que quiser.

1. Baixe, sem extrair: [humanizar-pt.zip](https://github.com/maauricioozy/agent-skills-ptbr/releases/latest/download/humanizar-pt.zip), [deep-research.zip](https://github.com/maauricioozy/agent-skills-ptbr/releases/latest/download/deep-research.zip) ou [caprichar.zip](https://github.com/maauricioozy/agent-skills-ptbr/releases/latest/download/caprichar.zip).
2. No Claude, abra **Configurações > Recursos** e ligue **Execução de código e criação de arquivos**.
3. Abra **Plugins**, na barra lateral, clique em **Adicionar** e em **Fazer upload do plugin**, e escolha o ZIP.

> **Os nomes não batem?** Em algumas contas o caminho é outro: **Personalizar > Habilidades > + > Criar habilidade > Fazer upload de uma habilidade**. A [página de ajuda do Claude](https://support.claude.com/pt/articles/12512180-usar-habilidades-no-claude) mostra os dois.

### Atualizar e desinstalar

- **Atualizar no Claude Code:** `claude plugin marketplace update agent-skills-ptbr` e depois `claude plugin update skills-ptbr@agent-skills-ptbr`.
- **Atualizar no Codex:** `codex plugin marketplace upgrade agent-skills-ptbr`.
- **Desinstalar do Claude Code:** `claude plugin uninstall skills-ptbr@agent-skills-ptbr`.
- **Desinstalar do Codex:** `codex plugin remove skills-ptbr@agent-skills-ptbr`.

## Como usar

| Você quer | Escreva assim |
|---|---|
| Um texto natural | "Deixe esta mensagem natural: ..." |
| Uma resposta com fontes conferidas | "Faça uma pesquisa profunda: ..." |
| Um trabalho acima da média | "Use a skill caprichar para fazer ..." |
| Gastar menos | Ponha o limite no pedido: "até 5 fontes", "no máximo 2 rodadas" |
| Chamar pelo nome no Claude Code | `/skills-ptbr:humanizar-pt`, `/skills-ptbr:deep-research` ou `/skills-ptbr:caprichar` |
| Chamar pelo nome no Codex | Digite `$` e escolha na lista |

### Quanto elas gastam

| Exemplo desta página | Tempo | Custo estimado |
|---|---|---|
| `humanizar-pt`: uma mensagem de WhatsApp | 4 s | US$ 0,05 |
| `deep-research`: 9 fontes lidas e 12 afirmações conferidas | 3 min 32 s | US$ 0,95 |
| `caprichar`: 6 rodadas, com um juiz Opus 5.6 novo em cada uma | 11 min 50 s | US$ 2,45 |

A estimativa é do próprio Claude Code, pelo preço da API em 24/12/2026. Quem tem assinatura não paga à parte: o uso sai do limite do plano. Sem uso, as três juntas ocupam cerca de 160 tokens em cada conversa.

## Privacidade

- As skills são texto. Não há programa rodando, servidor, cadastro nem estatística.
- O que você escreve vai para o agente que você já usa, como em qualquer conversa.
- A `deep-research` usa a busca do seu agente, então os termos da pesquisa saem para a internet. Não ponha dado sigiloso na pergunta.
- A `deep-research` manda ignorar qualquer ordem escrita dentro das páginas lidas, e a `caprichar` avisa que pedir capricho não autoriza publicar, comprar nem enviar nada.

## Limites

O que elas não fazem:

- O juiz da `caprichar` também é uma IA. Ele erra, e a última palavra é sua.
- A `humanizar-pt` melhora o texto. Ela não foi feita para enganar detector de IA.
- A `deep-research` só lê o que o seu agente consegue abrir. Página paga ou bloqueada fica de fora.
- Skill é orientação, não trava. O mesmo pedido pode sair um pouco diferente de uma vez para outra.
- Se o seu agente não consegue abrir outro agente em separado, o julgamento não é cego de verdade. A `caprichar` pede que ele diga isso no relatório.

O que não foi testado:

- O envio do ZIP no site e no aplicativo do Claude. Os passos são os da página de ajuda, lida em 24/12/2026.
- A `deep-research` e a `caprichar` trabalhando no Codex. Ele reconhece as três, mas só a `humanizar-pt` fez uma tarefa real nele.
- Outros agentes que leem arquivos `SKILL.md`.

## Perguntas comuns

<details>
<summary><b>Preciso saber programar?</b></summary>

Não. É colar uma linha no terminal uma vez. Depois você pede em português, como em qualquer conversa.
</details>

<details>
<summary><b>Apareceu erro de git.</b></summary>

O Claude Code e o Codex usam o Git para buscar as skills. No Windows, rode `winget install --id Git.Git -e`, feche o terminal, abra outro e repita. No Mac, rode `xcode-select --install`.

Não quer instalar? Baixe o ZIP da skill, extraia e copie a pasta que tem o `SKILL.md` para `%USERPROFILE%\.claude\skills`, no Claude Code, ou para `%USERPROFILE%\.agents\skills`, no Codex. No Mac e no Linux, as pastas são `~/.claude/skills` e `~/.agents/skills`.
</details>

<details>
<summary><b>O Claude Code não reconheceu a opção --marketplace.</b></summary>

Ela existe a partir da versão 2.1.292. Rode `claude update` e tente de novo.
</details>

<details>
<summary><b>O Claude Code já tem uma deep-research. Dá conflito?</b></summary>

Não. As duas ficam instaladas, e a daqui leva o prefixo `skills-ptbr:`. No teste, o pedido "Faça uma pesquisa profunda" chamou a daqui. Para não depender da escolha dele, use `/skills-ptbr:deep-research`.
</details>

<details>
<summary><b>Posso instalar só uma?</b></summary>

O plugin traz as três, e cada uma só entra quando o pedido combina com ela. No site do Claude, você envia só o ZIP que quiser.
</details>

<details>
<summary><b>Quando vale chamar a caprichar?</b></summary>

Quando o resultado vai para a rua: uma página, uma proposta, uma arte. Cada rodada paga um juiz novo, então tarefa simples não precisa dela. Ela também não reprova por esporte: em uma frase de placa, aprovou na primeira rodada.
</details>

<details>
<summary><b>Posso mudar o texto das skills?</b></summary>

Pode. São arquivos de texto: [humanizar-pt](skills/humanizar-pt/SKILL.md), [deep-research](skills/deep-research/SKILL.md) e [caprichar](skills/caprichar/SKILL.md). Copie a pasta da skill para `.claude/skills` e mude a cópia, porque a do plugin é trocada a cada atualização.
</details>

## Para quem programa

```text
skills/            uma pasta por skill, com o SKILL.md que o agente lê
.claude-plugin/    o plugin e o catálogo que o Claude Code e o Codex leem
examples/          os pedidos e as respostas completas desta página
scripts/           o validador e o instalador sem plugin
tests/             os testes
docs/              as imagens desta página
```

As skills seguem o formato aberto de um `SKILL.md` por pasta e não fixam modelo, conta, caminho nem ferramenta. Por isso servem em mais de um agente.

### Instalar sem o plugin

O script copia as pastas, e as skills ficam com o nome curto, como `/caprichar`. Ele precisa do Python 3.10 ou mais novo, nunca troca uma skill que já existe, e `--dry-run` mostra o plano sem copiar nada.

```powershell
python scripts/install_skills.py --target claude --all
python scripts/install_skills.py --target codex --skill humanizar-pt
```

### Testes

```powershell
python scripts/validate_skills.py
python -m unittest discover -s tests
```

A cada mudança, o GitHub repete isso no Windows, no Ubuntu e no Mac. Depois instala as skills do zero no Claude Code e no Codex, como plugin e pelo script, e confere se os dois programas enxergam as três.

Quer melhorar alguma coisa? Comece pelo [CONTRIBUTING.md](.github/CONTRIBUTING.md). Achou uma falha de segurança? Veja o [SECURITY.md](.github/SECURITY.md).

## Licença e créditos

Código aberto sob a [licença MIT](LICENSE): use, mude e distribua, mantendo o aviso de autoria. Este projeto não tem ligação com a Anthropic nem com a OpenAI.

Feito por Maurício Ribeiro.

<!-- outros-projetos -->
## Outros projetos

Todos de graça, em português e com o código aberto.

<table>
<tr>
<td width="50%"><a href="https://github.com/maauricioozy/caneta-de-tela"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/caneta-de-tela/main/docs/capa-escuro.png"><img src="https://raw.githubusercontent.com/maauricioozy/caneta-de-tela/main/docs/capa-claro.png" alt="Caneta de tela: Risque, explique e copie qualquer coisa da tela."></picture></a></td>
<td width="50%"><a href="https://github.com/maauricioozy/voz-local"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/voz-local/main/docs/capa-escuro.png"><img src="https://raw.githubusercontent.com/maauricioozy/voz-local/main/docs/capa-claro.png" alt="Voz Local: Fale. O texto aparece onde o cursor está."></picture></a></td>
</tr>
<tr>
<td width="50%"><a href="https://github.com/maauricioozy/limites-das-ias"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/limites-das-ias/main/docs/capa-escuro.png"><img src="https://raw.githubusercontent.com/maauricioozy/limites-das-ias/main/docs/capa-claro.png" alt="Limites das IAs: Quanto ainda resta no Claude, no Codex e no Antigravity."></picture></a></td>
<td width="50%"><a href="https://github.com/maauricioozy/pagina-inteira"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/pagina-inteira/main/docs/capa-escuro.png"><img src="https://raw.githubusercontent.com/maauricioozy/pagina-inteira/main/docs/capa-claro.png" alt="Página Inteira: A página toda em uma imagem só."></picture></a></td>
</tr>
<tr>
<td width="50%"><a href="https://github.com/maauricioozy/dublador-ao-vivo"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/dublador-ao-vivo/main/docs/capa-escuro.png"><img src="https://raw.githubusercontent.com/maauricioozy/dublador-ao-vivo/main/docs/capa-claro.png" alt="Dublador ao Vivo: O vídeo fala inglês. Você ouve em português."></picture></a></td>
<td width="50%"><a href="https://github.com/maauricioozy/vigia-de-sites"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/vigia-de-sites/main/docs/capa-escuro.png"><img src="https://raw.githubusercontent.com/maauricioozy/vigia-de-sites/main/docs/capa-claro.png" alt="Vigia de Sites: Seu site caiu? Você fica sabendo antes do cliente."></picture></a></td>
</tr>
<tr>
<td width="50%"><a href="https://github.com/maauricioozy/kanban-atividades"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/kanban-atividades/main/docs/capa-escuro.png"><img src="https://raw.githubusercontent.com/maauricioozy/kanban-atividades/main/docs/capa-claro.png" alt="Kanban de atividades: Tudo o que você precisa fazer, em um quadro só."></picture></a></td>
<td width="50%"><a href="https://github.com/maauricioozy/invictus-prospect-template"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/invictus-prospect-template/main/docs/capa-escuro.png"><img src="https://raw.githubusercontent.com/maauricioozy/invictus-prospect-template/main/docs/capa-claro.png" alt="Prospecção B2B (Invictus): Uma lista de empresas da cidade pronta para ligar."></picture></a></td>
</tr>
<tr>
<td width="50%"><a href="https://github.com/maauricioozy/negativacao-ia"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/negativacao-ia/main/docs/capa-escuro.png"><img src="https://raw.githubusercontent.com/maauricioozy/negativacao-ia/main/docs/capa-claro.png" alt="Negativação IA: O termo que só gasta sai da campanha com o seu ok."></picture></a></td>
</tr>
</table>
<!-- fim-outros-projetos -->
