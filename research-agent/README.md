# Research Agent

An AI-powered research agent built with the Claude API. It can search the web, execute Python code, read/write files, and reason through complex problems — all in an interactive CLI.

## Features

- **Web Search** — Find up-to-date information from the internet
- **Code Execution** — Run Python code for calculations, data analysis, and visualizations
- **File Operations** — Read existing files and save research findings
- **Step-by-Step Reasoning** — Think through complex problems methodically

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Set your API key:

```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

Get an API key at [console.anthropic.com](https://console.anthropic.com/).

## Usage

Run the interactive agent:

```bash
python main.py
```

Enable verbose mode to see tool calls and intermediate steps:

```bash
python main.py --verbose
```

## Example Queries

- "What are the latest developments in quantum computing?"
- "Calculate compound interest on $10,000 at 7% over 20 years and plot the growth"
- "Compare the GDP of the top 5 economies and create a summary"
- "Read the file data.csv and analyze its contents"
- "Research the pros and cons of Rust vs Go for backend services"

## Architecture

This agent uses the `agents` module from the claude-quickstarts repository:

```
research-agent/
├── main.py              # CLI entry point and agent configuration
├── requirements.txt     # Python dependencies
└── README.md
```

The core agent loop works as follows:

1. User sends a message
2. Claude processes it and may call tools (search, code, files, think)
3. Tool results are fed back to Claude
4. Steps 2-3 repeat until Claude has a final answer
5. The response is displayed to the user

This is the [agentic loop pattern](https://www.anthropic.com/engineering/building-effective-agents) — an LLM using tools in a loop to accomplish tasks.

## Customization

You can extend this agent by:

- **Adding tools**: Create new tool classes inheriting from `agents.tools.base.Tool`
- **Changing the model**: Update `ModelConfig` in `main.py` (e.g., use `claude-opus-4-20250514`)
- **Modifying the system prompt**: Edit `SYSTEM_PROMPT` to change the agent's behavior
- **Adding MCP servers**: Pass `mcp_servers` config to the `Agent` constructor
