# SmartDQ

AI-powered Multi-Agent Data Quality Analyzer.

## Overview

SmartDQ analyses uploaded data files using specialised AI agents.

The system profiles datasets, recommends relevant data-quality
rules, executes deterministic validation checks and generates
an explainable data-quality report.

## Technology Stack

- Python
- Ollama
- Streamlit
- Pandas
- Pydantic
- Model Context Protocol (MCP)
- GitHub Actions

## Architecture

The application consists of three specialised agents:

1. Profiler Agent
2. Rule Planning Agent
3. Validation and Reporting Agent

A Python orchestrator coordinates the workflow.

## Project Status

Under development.

## Future Scope

- AWS S3 integration
- SharePoint integration
- Automated file-arrival triggers