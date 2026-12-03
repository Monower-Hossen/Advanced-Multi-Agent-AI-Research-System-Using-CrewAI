# Advanced Multi-Agent AI Research System Using CrewAI

An autonomous AI research platform built with **CrewAI**, **Streamlit**, and a JSON-first configuration architecture. It uses specialized AI agents to conduct research, verify facts, perform technical analysis, and generate structured professional research reports through an interactive web interface.

## Key Features

- **Multi-Agent Collaboration:** Multiple specialized AI agents work together through a sequential research workflow.
- **Interactive Web Interface:** Streamlit-powered frontend for submitting research topics and viewing generated reports.
- **Research Analysis:** Collects and analyzes information about user-provided research topics.
- **Fact-Checking:** Evaluates research findings for accuracy and consistency.
- **Technical Analysis:** Examines technical concepts, methodologies, and emerging technologies.
- **Automated Report Generation:** Produces structured Markdown research reports.
- **JSON-First Configuration:** Defines agents, tasks, and crew settings using JSONC configuration files.
- **Custom Tools:** Supports Python-based custom tools for extending agent capabilities.
- **Knowledge Integration:** Provides knowledge files to support agent-specific research tasks.

## Screenshots

### Research Dashboard

![Research Dashboard](screenshots/dashboard.png)

## Running

**1. Run with CrewAI CLI**

```bash
crewai run
```

**2. Launch the Streamlit Web Application**

```bash
uv run python -m streamlit run app.py
```

## Project Structure

```text
.
├── agents/          # Agent definitions (JSONC)
├── crew.jsonc       # Crew definition, tasks, and configuration
├── tools/           # Custom Python tools
├── knowledge/       # Knowledge files for agents
├── screenshots/     # Project screenshots
│   └── dashboard.png
├── app.py           # Streamlit frontend
└── README.md
```

## Technology Stack

- Python
- CrewAI
- Streamlit
- Large Language Models (LLMs)
- JSONC Configuration
- Custom Python Tools
- Markdown

## Custom Tools & Security

`custom:<name>` tool references execute `tools/<name>.py` as local Python code when the crew loads.

**Security Notice:** Only run CrewAI projects and custom tools from sources you trust.

## Project Goal

The goal of this project is to explore autonomous AI research workflows through multi-agent collaboration, demonstrating how specialized AI agents can work together to produce structured, fact-checked, and technically informed research reports through an interactive Streamlit application.

---

## Author

**Monower Hossen**  
AI Engineer | Agentic AI Enthusiast

GitHub: [@Monower-Hossen](https://github.com/Monower-Hossen)