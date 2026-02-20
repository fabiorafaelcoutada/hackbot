# AI Agent Workspace

This repository serves as a workspace to manage various AI agents and tools. It integrates configurations for different models and a suite of IoT security tools.

## Structure

- **agents/**: Configurations and specific files for each agent.
  - `claude/`: Claude Code agent.
  - `kimi/`: Kimi Code agent.
  - `gemini/`: Gemini CLI agent.
  - `antigravity/`: Google Antigravity agent.
  - `codex/`: Codex agent.
  - `web-search-researcher/`: Web Search Researcher agent configuration.
- **bin/**: Launch scripts for the agents.
- **iothackbot/**: The original IoT HackBot toolkit (moved from root).

## Usage

### Launching Agents

Scripts are provided in `bin/` to launch or configure each agent. Add `bin/` to your PATH to use them easily.

```bash
export PATH="$PATH:$(pwd)/bin"
```

- `claude-agent`
- `kimi-agent`
- `gemini-agent`
- `antigravity-agent`
- `codex-agent`
- `web-search-agent` (Displays the configuration for the Web Search Researcher)

### IoT Security Tools

The IoT security tools are now located in the `iothackbot` directory. Refer to [iothackbot/README.md](iothackbot/README.md) for detailed documentation on using `wsdiscovery`, `onvifscan`, `esp32`, etc.

## Agents

### Web Search Researcher

An expert web research specialist focused on finding accurate, relevant information from web sources. Configuration is available in `agents/web-search-researcher/agent.md`.

## License

See [LICENSE](LICENSE).
