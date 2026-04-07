#!/usr/bin/env python3
"""Research Agent - An AI agent that can search the web, execute code, and reason through complex tasks."""

import sys
import os

# Add parent directory to path so we can import the agents module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.agent import Agent, ModelConfig
from agents.tools.think import ThinkTool
from agents.tools.web_search import WebSearchServerTool
from agents.tools.code_execution import CodeExecutionServerTool
from agents.tools.file_tools import FileReadTool, FileWriteTool

SYSTEM_PROMPT = """\
You are a research agent that helps users investigate topics, analyze data, and solve problems.

You have access to the following capabilities:
- **Web Search**: Search the internet for up-to-date information
- **Code Execution**: Write and run Python code for calculations, data analysis, and visualizations
- **File Operations**: Read and write files to save research findings
- **Thinking**: Reason through complex problems step by step

When responding to a query:
1. Think about what information you need and plan your approach
2. Search the web for relevant, up-to-date information when needed
3. Use code execution to analyze data, perform calculations, or create visualizations
4. Synthesize your findings into a clear, well-structured response
5. Save important findings to files when the user requests it

Always cite your sources when using web search results. Be thorough but concise.\
"""


def create_agent(verbose: bool = False) -> Agent:
    """Create and configure the research agent with all tools."""
    config = ModelConfig(
        model="claude-sonnet-4-20250514",
        max_tokens=8096,
        temperature=1.0,
    )

    tools = [
        ThinkTool(),
        WebSearchServerTool(),
        CodeExecutionServerTool(),
        FileReadTool(),
        FileWriteTool(),
    ]

    return Agent(
        name="ResearchAgent",
        system=SYSTEM_PROMPT,
        tools=tools,
        config=config,
        verbose=verbose,
    )


def print_response(response) -> None:
    """Extract and print text from the agent response."""
    for block in response.content:
        if hasattr(block, "text"):
            print(f"\n{block.text}")


def main():
    """Run the research agent in interactive mode."""
    verbose = "--verbose" in sys.argv or "-v" in sys.argv

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY environment variable is not set.")
        print("Get your API key at https://console.anthropic.com/")
        sys.exit(1)

    agent = create_agent(verbose=verbose)

    print("=" * 60)
    print("  Research Agent")
    print("  Powered by Claude")
    print("=" * 60)
    print()
    print("I can search the web, run code, read/write files,")
    print("and reason through complex problems.")
    print()
    print("Type 'quit' or 'exit' to end the session.")
    print("=" * 60)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        try:
            response = agent.run(user_input)
            print_response(response)
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try again.")


if __name__ == "__main__":
    main()
