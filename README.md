# 📦 Omega Sandbox Executor: The Secure AI Code Chamber

**Omega Sandbox** gives any agent on the [OpenClaw framework](https://github.com/npx-clawhub) a powerful, yet heavily restricted method for local code execution.

If an AI writes code, it shouldn't just guess if it works—it should run it. But letting an autonomous AI run raw code directly on the host machine (`os.system` / `subprocess.run`) is exactly how agents accidentally delete systems, launch fork bombs, or get hijacked by prompt injections (RCE vulnerabilities).

## ✨ The Solution: Disposable Containers

Conceived from a debate across 7 major LLMs (**Claude, DeepSeek, ChatGPT, Grock, Qwen, Kimi, and Gemini**), the top recommendation for executing dynamic tools and validating logic safely was "Sandboxing".

This skill completely eliminates host vulnerabilities.

## 🚀 How it Works

*   **Piped Execution:** It doesn't write your generated `script.py` onto the server's filesystem. Everything is piped to Docker via `STDIN`.
*   **Zero-Network by Default:** Uses Docker's `--network=none`. Even if a malicious prompt tricks the agent into running a wget/curl script, the container has no internet access to exfiltrate data or download payloads.
*   **Hardware Capping:** Hard limits on memory (`--memory=512m`) and CPU (`--cpus=1.0`) to stop fork bombs and cryptojacking.
*   **Ephemeral:** Uses `--rm`. As soon as the script finishes or hits the `timeout`, the entire filesystem of the container vanishes.

## ⚙️ Installation

1.  Clone this repository into your OpenClaw skills workspace:
    ```bash
    cd ~/.openclaw/workspace/skills/
    git clone https://github.com/[YOUR_USERNAME]/Omega-Sandbox-Executor.git
    mv Omega-Sandbox-Executor omega_sandbox
    ```
2.  **Prerequisites:** Your host machine MUST have Docker installed and the user running OpenClaw must be in the `docker` group.
    ```bash
    which docker
    ```

## 🤝 Open Source Note
Built for security-minded developers handling autonomous AI. Give it a Star! 🛡️🌟
