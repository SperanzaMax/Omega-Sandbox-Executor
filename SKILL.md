---
name: Omega-Sandbox-Executor
display_name: Omega Docker Sandbox
version: 1.0.0
author: Maxi & The AI Hive-Mind
category: execution
tags: ["sandbox", "docker", "code-execution", "security", "isolation"]
description: |
  Omega Sandbox is a completely locked-down execution environment for OpenClaw. 
  It runs Python snippets in disposable, transient Docker containers without leaving traces on the host. 
  By default, it disables networking, limits CPUs and caps memory to prevent logic bombs or exploits.
  This allows Petter to test hypotheses, process data securely, and write functional code without giving it root permissions on the host system.
requires_venv: none
---

# SKILL: Omega-Sandbox-Executor

**Welcome to Omega Sandbox: The Ultimate Ephemeral Code Execution Chamber.**

This skill gives OpenClaw the superpower of trying out its own generated code! It can compile statistics, crunch numbers, or perform complex logic validation without relying on an external service—completely on your local machine, fully isolated. 

## Input / Output
- **Input**: Raw python code. `allow_network` bool option (Dangerous but necessary for scraping). `timeout` int option.
- **Output**: JSON payload declaring `stdout`, `stderr`, `exit_code`, and `status`.

## Tool Schema
```json
{
  "tools": [
    {
      "name": "execute_sandboxed_python",
      "description": "Execute Python securely inside an isolated, temporary Docker container. Use this to do exact math, run data analysis, write test scripts, etc. DO NOT assume the host file system is available.",
      "parameters": {
        "type": "object",
        "properties": {
          "script_content": { "type": "string", "description": "The raw Python code string to be evaluated" },
          "allow_network": { "type": "boolean", "default": false, "description": "Disable isolated network namespace. USE WITH CAUTION. Opens container to the Internet." },
          "timeout_sec": { "type": "number", "default": 15, "description": "Max seconds script should run before forcibly killed." }
        },
        "required": ["script_content"]
      }
    }
  ]
}
```
