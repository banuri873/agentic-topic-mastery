# Enhancing Productivity with AI

In the previous unit, we evaluated our Personal Finance AI Advisor using RAGAS.

In this unit, we'll explore coding agents, build a finance dashboard with Cursor, analyze financial data with Claude Code, and look at AI tools that finance teams use every day.

---

## Coding Agents

What if instead of writing all that code manually, we could just describe what we want — and let the agent figure out the code, run it, fix errors, and deliver results on its own? That's exactly what coding agents do.

### What are Coding Agents?

Traditional AI coding tools suggest code — you still write and run it yourself.

Coding agents work differently: plan the task, write code across files, execute it, fix errors, and repeat until done.

|             | Traditional AI         | Coding Agents                       |
| ----------- | ---------------------- | ----------------------------------- |
| **You do**  | Write and run the code | Describe what you want              |
| **AI does** | Suggests completions   | Plans, writes, runs, fixes, repeats |

---

## The Coding Agent Landscape

| Type              | How it works                          |
| ----------------- | ------------------------------------- |
| IDE-Native Agents | Work directly inside your code editor |
| CLI-First Agents  | Operate through the terminal          |
| Autonomous Agents | Work independently on complete tasks  |

### IDE-Native Agents

IDE-native agents work directly inside your code editor. They edit files, navigate code, understand your project, run commands, and refine solutions — all within the IDE.

**Examples:** Cursor, Google AI Studio, GitHub Copilot, Windsurf

### CLI-First Agents

CLI-first agents operate through the terminal. They read code, run commands, modify files, and execute tests.

**Examples:** Claude Code, Gemini CLI, Codex CLI, Copilot CLI

### Autonomous Agents

These agents work independently on complete tasks. They take assignments and execute them autonomously — reading requirements, implementing features, running tests, and submitting code.

---

## Building a Finance Dashboard with Cursor

Finance teams have quarterly reports, expense sheets, and revenue data locked in Excel files. We'll take company financial data and build a complete visual dashboard in minutes — without writing any code.

<details>
<summary><strong>Step 1: Install Cursor</strong></summary>

Download from <a href="https://cursor.com" target="_blank">cursor.com</a>. Sign in using your Google account.

</details>

<details>
<summary><strong>Step 2: Create the Data</strong></summary>

Create `company_financials.xlsx` in Excel or Google Sheets:

| Quarter | Revenue (₹ Cr) | Operating Expenses (₹ Cr) | Net Profit (₹ Cr) | Gross Margin (%) |
| ------- | -------------- | ------------------------- | ----------------- | ---------------- |
| 2023 Q1 | 45.2           | 32.1                      | 13.1              | 29.0             |
| 2023 Q2 | 52.8           | 36.4                      | 16.4              | 31.1             |
| 2023 Q3 | 48.6           | 35.2                      | 13.4              | 27.6             |
| 2023 Q4 | 61.3           | 41.5                      | 19.8              | 32.3             |
| 2024 Q1 | 58.7           | 39.8                      | 18.9              | 32.2             |
| 2024 Q2 | 67.4           | 44.2                      | 23.2              | 34.4             |
| 2024 Q3 | 71.9           | 46.8                      | 25.1              | 34.9             |
| 2024 Q4 | 83.5           | 52.3                      | 31.2              | 37.4             |

Save inside a folder called `finance-dashboard`.

</details>

<details>
<summary><strong>Step 3: Run the Agent</strong></summary>

1. Open Cursor → **File → Open Folder** → select `finance-dashboard`
2. In the Prompt panel, switch to **Agent** mode
3. Paste this prompt:

```
I have company financial data in company_financials.xlsx with columns:
Quarter, Revenue (₹ Cr), Operating Expenses (₹ Cr),
Net Profit (₹ Cr), Gross Margin (%)

Create an HTML dashboard (index.html) with:
1. Bar chart — Revenue vs Operating Expenses by quarter
2. Line chart — Net Profit trend
3. Summary — total revenue, average margin, best quarter

Use Chart.js. Embed all data in HTML.
```

4. Open `index.html` in browser — done.

</details>

---

## Claude Code — Finance Workflows

We just built a finance dashboard inside Cursor. Now let's see how to bring the same agentic capabilities into your terminal — without switching IDEs.

Claude Code is Anthropic's CLI coding agent. It reads your entire codebase, writes code, runs it, and iterates until the task is done. Claude Code has quickly become one of the most flexible coding agent platforms available.

|                 |                                                      |
| --------------- | ---------------------------------------------------- |
| Reads code      | Understands your project before writing anything     |
| Writes code     | Creates and edits files across your codebase         |
| Runs & iterates | Executes commands, reads errors, fixes them, repeats |

### It Runs Across Multiple Environments

- CLI
- IDE Integrations
- Desktop Applications
- Browser Environments

### Features

- **Multi-agent coordination** — Spawns parallel sub-agents working on different parts of a task at the same time
- **1M token context window** — Understands your entire codebase without losing context
- **Agent SDK** — Build custom agents powered by Claude Code's tools
- **Available everywhere** — Terminal, VS Code, JetBrains, Desktop, Web, and mobile
- **Scheduled tasks** — Run automatically: morning PR reviews, weekly reports
- **MCP integrations** — Connects to Google Drive, Jira, Slack, or custom tooling
- **Security scanning** — Automatically reviews code to find security issues

<MultiLineNote>Claude Code requires a **Claude Pro or Max** subscription.</MultiLineNote>

### Setting Up Claude Code

Use the official documentation for the steps: <a href="https://code.claude.com/docs/en/quickstart#native-install-recommended" target="_blank">code.claude.com/docs/en/quickstart</a>

**Step 1: Install Claude Code**

Follow the native install steps from the official documentation.

**Step 2: Log in to your account**

**Step 3: Start your first session**

**Step 4: Ask your first question**

```
What does the project do?
```

---

### Analyzing the XLSX with Claude Code

In the previous units, we built AI applications by writing code ourselves — defining tools, implementing logic, and orchestrating workflows step by step.

<details>
<summary><strong>Step 1: Start Claude Code</strong></summary>

Navigate to `finance-dashboard` in terminal:

```bash
claude
```

</details>

<details>
<summary><strong>Step 2: Prompt the Agent</strong></summary>

```
Read company_financials.xlsx and create analyze_financials.py that:
1. Prints total revenue and net profit for 2023 and 2024
2. Shows quarter-over-quarter revenue growth
3. Identifies best and worst quarters by profit margin
```

</details>

<details>
<summary><strong>Step 3: Run the Script</strong></summary>

```bash
python analyze_financials.py
```

</details>

---

### Extend Claude Code — Skills

Every time you ask Claude Code to analyze financial data, you'd repeat the same instructions — what metrics to extract, what format to use, what calculations to run. Skills solve this.

- Create, manage, and share skills to extend Claude's capabilities in Claude Code
- Skills extend what Claude can do — create a `SKILL.md` file with instructions, and Claude adds it to its toolkit
- Claude uses skills when relevant, or you can invoke one directly with `/skill-name`
- A skill is a saved workflow in `.claude/skills/` that Claude Code applies automatically when relevant

#### Skill for Finance Report Analyzer

**Step 1: Create the skill directory**

Personal skills are available across all your projects.

```bash
mkdir -p ~/.claude/skills/finance-report-analyzer
```

**Step 2: Write SKILL.md**

Every skill needs a `SKILL.md` file with two parts:

- **YAML frontmatter** (between `---` markers) — tells Claude when to use the skill; the `name` field becomes the `/slash-command`, and the `description` helps Claude decide when to load it automatically
- **Markdown content** — instructions Claude follows when the skill is invoked

Create `~/.claude/skills/finance-report-analyzer/SKILL.md`:

```
---
name: finance-report-analyzer
description: Analyzes XLSX financial data and generates standardized reports.
---

When asked to analyze a financial XLSX file:
1. Extract total revenue, expenses, and net profit
2. Calculate quarter-over-quarter growth rates
3. Identify best and worst quarters by profit margin
4. Output using report-template.md format
```

Now just say _"Analyze company_financials.xlsx"_ — Claude Code applies the skill automatically.

<MultiLineNote>
Instead of writing `SKILL.md` manually, you can ask Claude Code directly:

```
Create a skill for analyzing financial XLSX files — extract revenue,
expenses, net profit, quarter-over-quarter growth, and best/worst quarters.
Save it to .claude/skills/finance-report-analyzer/
```

</MultiLineNote>

#### Pre-built Skills

Claude offers pre-built skills in a GitHub repository. You can reference and integrate them directly into your projects.

---

### Integration with Excel and PowerPoint

Claude Code connects directly to other tools — not just reading files, but working inside them:

**Excel Integration** — MCP servers like `excel-mcp-server` let Claude Code read, write, format cells, create charts, and manage worksheets directly. Claude also has a native Excel add-in that explains calculations, updates formulas, and preserves dependencies.

**PowerPoint Integration** — Claude's PowerPoint add-in creates and edits slides in real-time, reads your templates and fonts, and maintains branding automatically. You can pass context from Excel to PowerPoint without copy-paste.

**Google Sheets** — MCP servers connect Claude Code to Google Sheets for creating sheets, bulk data updates, and automated chart generation.

---

## Finance Productivity Tools

### Quadratic

**Problem:** Finance analysts spend hours copying data between Excel and Python scripts every time they need advanced analysis.

**Solution:** Quadratic makes your spreadsheet work easy, with brilliant results. Add data, ask questions, transform, analyze, visualize, and share.

### Julius AI

**Problem:** A finance manager receives 10 CSVs from different departments every quarter and needs charts and summaries — but has no time to write SQL or Python.

**Solution:** Julius AI (<a href="https://julius.ai" target="_blank">julius.ai</a>) — an AI data scientist where users upload any CSV or XLSX, ask questions in plain English, and receive charts, summaries, and scheduled reports — without writing a single line of code.

### Genspark

**Problem:** An analyst needs a comparison table of the top 20 Indian mutual funds — pulling AUM, returns, expense ratios, and fund manager names takes hours of manual research.

**Solution:** Genspark (<a href="https://genspark.ai" target="_blank">genspark.ai</a>) — an AI super agent and research platform where analysts describe the dataset they need and it builds a structured live table from multiple sources, then visualizes it with one click.

---

## Try It Yourself

<details>
<summary><strong>Try It Yourself: Gemini CLI</strong></summary>

Gemini CLI is free to use with a Google account. Install it:

```bash
npm install -g @google/gemini-cli
```

</details>

---

# References

- Cursor — <a href="https://cursor.com" target="_blank">cursor.com</a>
- Claude Code Quickstart — <a href="https://code.claude.com/docs/en/quickstart#native-install-recommended" target="_blank">code.claude.com/docs/en/quickstart</a>
- Julius AI — <a href="https://julius.ai" target="_blank">julius.ai</a>
- GenSpark — <a href="https://genspark.ai" target="_blank">genspark.ai</a>
- Model Context Protocol — <a href="https://modelcontextprotocol.io/" target="_blank">modelcontextprotocol.io</a>
- GitHub Copilot — <a href="https://github.com/features/copilot" target="_blank">github.com/features/copilot</a>
