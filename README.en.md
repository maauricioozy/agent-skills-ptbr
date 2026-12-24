<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/cover-dark.png">
    <img src="docs/cover-light.png" alt="Skills in Portuguese. Ready-made methods that help your agent do better work.">
  </picture>
</p>

Three skills in Brazilian Portuguese for people who use Claude Code or Codex: one takes the robotic tone out of a text, one researches in depth and checks the sources, and one redoes the work an independent judge rejected.

A skill is a guide the agent reads at the right moment. You ask in your own words, and it already knows the method, so you don't repeat the same instructions in every chat. These guides are written in Portuguese, and so are the captions inside the pictures.

<p>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-0f7b6c?style=flat-square" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/Claude%20Code%20%C2%B7%20Codex-141416?style=flat-square" alt="Claude Code and Codex">
  <a href="https://github.com/maauricioozy/agent-skills-ptbr/releases/latest"><img src="https://img.shields.io/github/v/release/maauricioozy/agent-skills-ptbr?style=flat-square&label=version&color=0f7b6c" alt="Latest version"></a>
  <a href="https://github.com/maauricioozy/agent-skills-ptbr/actions/workflows/testes.yml"><img src="https://img.shields.io/github/actions/workflow/status/maauricioozy/agent-skills-ptbr/testes.yml?branch=main&style=flat-square&label=tests&color=0f7b6c" alt="Test status"></a>
</p>

**[Download](https://github.com/maauricioozy/agent-skills-ptbr/releases/latest)** · **[Install](#install)** · **[How to use](#how-to-use)** · **[Português](README.md)**

<p align="center">
  <img src="docs/demo.gif" alt="A message full of filler becomes a natural text with the same facts. A research shows each finding with its source and confidence. A menu faces a judge, who rejects it and says why.">
</p>

<p align="center"><sub>Real requests and answers, in Claude Code with Sonnet 5.6, and Opus 5.6 as the judge. The waiting was cut, and the strikethroughs and colors were added in editing. The bakery is made up.</sub></p>

## What they do

### humanizar-pt: takes the robotic tone out of a text

It cuts filler, sentences that say nothing and automatic praise. Dates, prices, names and promises stay as they were. You get the finished text first.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/telas/humanizar-escuro.png">
  <img src="docs/telas/humanizar-claro.png" alt="A WhatsApp message before and after. The parts with no purpose are struck through, and the date, the hours and the deadline stay the same.">
</picture>

[See the full request and answer](examples/humanizar-pt.md), in Portuguese.

### deep-research: researches in depth and tries to knock down what it found

It splits the question into parts, reads up to 15 sources and checks each important claim three times before answering. Every finding comes with its source and a confidence level: high (alta), medium (média) or low (baixa). What could not be confirmed is listed too.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/telas/pesquisa-escuro.png">
  <img src="docs/telas/pesquisa-claro.png" alt="The question: does bread keep better in the fridge? Below it, the answer and four findings, each with its source and a high, medium or low confidence level.">
</picture>

[See the full report](examples/deep-research.md), in Portuguese.

### caprichar: calls a judge who did not see the work being done

One agent builds, and another judges without knowing who made it or how. What the judge rejects goes back to be fixed, and what was already good stays. The number of rounds is limited. If they run out without approval, you get the list of what is missing instead of a "looks great".

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/telas/caprichar-escuro.png">
  <img src="docs/telas/caprichar-claro.png" alt="A bakery menu in the first and in the sixth round, with what the judge said about each one. The judge rejected all six.">
</picture>

The judge on round 1: "It is clean and correct, but with another name it would suit any café." On round 6: "It is on the level of a good coffee shop, without beating it." [See all six rounds](examples/caprichar.md), in Portuguese.

## Install

You need Claude Code or Codex up and running, and [Git](https://git-scm.com/downloads) installed. The skills are text files: no new account and no key to pay for.

The commands run in the terminal. On Windows, open the Start menu and type **Terminal**. On a Mac, look for **Terminal** in Spotlight. Paste the line, press Enter and wait for the confirmation.

### In Claude Code

```powershell
claude plugin install skills-ptbr --marketplace maauricioozy/agent-skills-ptbr
```

Then start a new chat. If you are already in one, type this there instead of the command above:

```text
/plugin install skills-ptbr --marketplace maauricioozy/agent-skills-ptbr
```

### In Codex

Two lines, one at a time. Then start a new chat.

```powershell
codex plugin marketplace add maauricioozy/agent-skills-ptbr
```

```powershell
codex plugin add skills-ptbr@agent-skills-ptbr
```

### On the Claude website and in the app

No Git and no terminal here. Each skill is a ZIP, and you upload only the ones you want.

1. Download, without extracting: [humanizar-pt.zip](https://github.com/maauricioozy/agent-skills-ptbr/releases/latest/download/humanizar-pt.zip), [deep-research.zip](https://github.com/maauricioozy/agent-skills-ptbr/releases/latest/download/deep-research.zip) or [caprichar.zip](https://github.com/maauricioozy/agent-skills-ptbr/releases/latest/download/caprichar.zip).
2. In Claude, open **Settings > Capabilities** and turn on **Code execution and file creation**.
3. Open **Plugins** in the sidebar, click **Add** and then **Upload plugin**, and choose the ZIP.

> [!NOTE]
> **The names don't match?** In some accounts the path is different: **Customize > Skills > + > Create skill > Upload a skill**. The [Claude help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) shows both.

### Update and uninstall

- **Update in Claude Code:** `claude plugin marketplace update agent-skills-ptbr` and then `claude plugin update skills-ptbr@agent-skills-ptbr`.
- **Update in Codex:** `codex plugin marketplace upgrade agent-skills-ptbr`.
- **Uninstall from Claude Code:** `claude plugin uninstall skills-ptbr@agent-skills-ptbr`.
- **Uninstall from Codex:** `codex plugin remove skills-ptbr@agent-skills-ptbr`.

## How to use

| You want | Write it like this |
|---|---|
| A natural text | "Deixe esta mensagem natural: ..." (make this message sound natural) |
| An answer with checked sources | "Faça uma pesquisa profunda: ..." (do a deep research) |
| Work above the average | "Use a skill caprichar para fazer ..." (use the caprichar skill to make) |
| To spend less | Put the limit in the request: "até 5 fontes" (up to 5 sources), "no máximo 2 rodadas" (2 rounds at most) |
| To call one by name in Claude Code | `/skills-ptbr:humanizar-pt`, `/skills-ptbr:deep-research` or `/skills-ptbr:caprichar` |
| To call one by name in Codex | Type `$` and pick it from the list |

### How much they use

| Example on this page | Time | Estimated cost |
|---|---|---|
| `humanizar-pt`: one WhatsApp message | 4 s | US$ 0.05 |
| `deep-research`: 9 sources read and 12 claims checked | 3 min 32 s | US$ 0.95 |
| `caprichar`: 6 rounds, with a new Opus 5.6 judge in each one | 11 min 50 s | US$ 2.45 |

The estimate comes from Claude Code itself, at API prices on December 24, 2026. With a subscription you don't pay extra: it counts toward your plan's limit. When idle, the three together take about 160 tokens in each chat.

## Privacy

- The skills are text. There is no program running, no server, no sign-up and no analytics.
- What you write is sent to the agent you already use, as in any chat.
- `deep-research` uses your agent's search, so the search terms leave for the internet. Don't put confidential data in the question.
- `deep-research` tells the agent to ignore any order written inside the pages it reads, and `caprichar` states that asking for quality does not authorize publishing, buying or sending anything.

## Limits

What they don't do:

- The judge in `caprichar` is an AI too. It makes mistakes, and the last word is yours.
- `humanizar-pt` improves the text. It was not made to fool AI detectors.
- `deep-research` only reads what your agent can open. Paid or blocked pages are left out.
- A skill is guidance, not a lock. The same request may turn out slightly different each time.
- If your agent cannot open a separate agent, the judging is not truly blind. `caprichar` asks it to say so in the report.

What was not tested:

- Uploading the ZIP on the Claude website and in the app. The steps come from the help page, read on December 24, 2026.
- `deep-research` and `caprichar` at work in Codex. It recognizes all three, but only `humanizar-pt` did a real task there.
- Requests in languages other than Portuguese.
- Other agents that read `SKILL.md` files.

## Common questions

<details>
<summary><b>Do I need to know how to code?</b></summary>

No. You paste one line in the terminal, once. After that you ask in plain words, as in any chat.
</details>

<details>
<summary><b>I got a git error.</b></summary>

Claude Code and Codex use Git to fetch the skills. On Windows, run `winget install --id Git.Git -e`, close the terminal, open another one and try again. On a Mac, run `xcode-select --install`.

Don't want to install it? Download the skill's ZIP, extract it and copy the folder that holds `SKILL.md` into `%USERPROFILE%\.claude\skills` for Claude Code, or `%USERPROFILE%\.agents\skills` for Codex. On Mac and Linux, the folders are `~/.claude/skills` and `~/.agents/skills`.
</details>

<details>
<summary><b>Claude Code did not recognize the --marketplace option.</b></summary>

It exists since version 2.1.292. Run `claude update` and try again.
</details>

<details>
<summary><b>Claude Code already has a deep-research. Do they clash?</b></summary>

No. Both stay installed, and this one carries the `skills-ptbr:` prefix. In the test, "Faça uma pesquisa profunda" called this one. If you don't want to depend on its choice, use `/skills-ptbr:deep-research`.
</details>

<details>
<summary><b>Can I install only one?</b></summary>

The plugin brings all three, and each one only steps in when the request matches it. On the Claude website, you upload only the ZIP you want.
</details>

<details>
<summary><b>When is caprichar worth calling?</b></summary>

When the result will face the public: a page, a proposal, a design. Each round pays for a new judge, so a simple task doesn't need it. It doesn't reject for sport either: with a one-line shop sign, it approved in the first round.
</details>

<details>
<summary><b>Can I change the text of the skills?</b></summary>

Yes. They are text files: [humanizar-pt](skills/humanizar-pt/SKILL.md), [deep-research](skills/deep-research/SKILL.md) and [caprichar](skills/caprichar/SKILL.md). Copy the skill's folder to `.claude/skills` and change the copy, because the plugin's own files are replaced at each update.
</details>

## For developers

```text
skills/            one folder per skill, with the SKILL.md the agent reads
.claude-plugin/    the plugin and the catalog that Claude Code and Codex read
examples/          the full requests and answers shown on this page
scripts/           the validator and the installer that skips the plugin
tests/             the tests
docs/              the pictures on this page
```

The skills follow the open format of one `SKILL.md` per folder and don't pin a model, an account, a path or a tool. That is why they fit more than one agent.

### Install without the plugin

The script copies the folders, and the skills keep their short names, such as `/caprichar`. It needs Python 3.10 or newer, never replaces a skill that already exists, and `--dry-run` shows the plan without copying anything.

```powershell
python scripts/install_skills.py --target claude --all
python scripts/install_skills.py --target codex --skill humanizar-pt
```

### Tests

```powershell
python scripts/validate_skills.py
python -m unittest discover -s tests
```

At every change, GitHub repeats them on Windows, Ubuntu and Mac. Then it installs the skills from scratch in Claude Code and Codex, as a plugin and with the script, and checks that both programs see all three.

Want to improve something? Start with [CONTRIBUTING.md](.github/CONTRIBUTING.md). Found a security flaw? See [SECURITY.md](.github/SECURITY.md).

## License and credits

Open source under the [MIT license](LICENSE): use it, change it and share it, keeping the copyright notice. This project is not affiliated with Anthropic or OpenAI.

Made by Maurício Ribeiro.

<!-- outros-projetos -->
## Other projects

All free and open source. The apps speak Portuguese.

<table>
<tr>
<td width="50%"><a href="https://github.com/maauricioozy/caneta-de-tela"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/caneta-de-tela/main/docs/cover-dark.png"><img src="https://raw.githubusercontent.com/maauricioozy/caneta-de-tela/main/docs/cover-light.png" alt="Caneta de tela: Draw, explain and copy anything on your screen."></picture></a></td>
<td width="50%"><a href="https://github.com/maauricioozy/voz-local"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/voz-local/main/docs/cover-dark.png"><img src="https://raw.githubusercontent.com/maauricioozy/voz-local/main/docs/cover-light.png" alt="Voz Local: Speak. The text shows up where your cursor is."></picture></a></td>
</tr>
<tr>
<td width="50%"><a href="https://github.com/maauricioozy/limites-das-ias"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/limites-das-ias/main/docs/cover-dark.png"><img src="https://raw.githubusercontent.com/maauricioozy/limites-das-ias/main/docs/cover-light.png" alt="Limites das IAs: How much is left on Claude, Codex and Antigravity."></picture></a></td>
<td width="50%"><a href="https://github.com/maauricioozy/pagina-inteira"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/pagina-inteira/main/docs/cover-dark.png"><img src="https://raw.githubusercontent.com/maauricioozy/pagina-inteira/main/docs/cover-light.png" alt="Página Inteira: The whole page in one single image."></picture></a></td>
</tr>
<tr>
<td width="50%"><a href="https://github.com/maauricioozy/dublador-ao-vivo"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/dublador-ao-vivo/main/docs/cover-dark.png"><img src="https://raw.githubusercontent.com/maauricioozy/dublador-ao-vivo/main/docs/cover-light.png" alt="Dublador ao Vivo: The video speaks English. You hear Portuguese."></picture></a></td>
<td width="50%"><a href="https://github.com/maauricioozy/vigia-de-sites"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/vigia-de-sites/main/docs/cover-dark.png"><img src="https://raw.githubusercontent.com/maauricioozy/vigia-de-sites/main/docs/cover-light.png" alt="Vigia de Sites: Site down? You find out before your customers."></picture></a></td>
</tr>
<tr>
<td width="50%"><a href="https://github.com/maauricioozy/kanban-atividades"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/kanban-atividades/main/docs/cover-dark.png"><img src="https://raw.githubusercontent.com/maauricioozy/kanban-atividades/main/docs/cover-light.png" alt="Kanban de atividades: Everything you need to do, on one single board."></picture></a></td>
<td width="50%"><a href="https://github.com/maauricioozy/invictus-prospect-template"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/invictus-prospect-template/main/docs/cover-dark.png"><img src="https://raw.githubusercontent.com/maauricioozy/invictus-prospect-template/main/docs/cover-light.png" alt="Prospecção B2B (Invictus): A list of local businesses, ready to call."></picture></a></td>
</tr>
<tr>
<td width="50%"><a href="https://github.com/maauricioozy/negativacao-ia"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/maauricioozy/negativacao-ia/main/docs/cover-dark.png"><img src="https://raw.githubusercontent.com/maauricioozy/negativacao-ia/main/docs/cover-light.png" alt="Negativação IA: Wasteful search terms leave your ads with your ok."></picture></a></td>
</tr>
</table>
<!-- fim-outros-projetos -->
