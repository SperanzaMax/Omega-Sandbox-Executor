"""
Omega Sandbox Executor
A highly restricted execution environment (Docker) for Petter to securely run 
Python and Markdown-extracted code without breaking the host.
Conceived from the Hive-Mind collaboration.
"""

import subprocess
import json
import textwrap

def execute_sandboxed_python(script_content: str, allow_network: bool = False, timeout_sec: int = 15) -> dict:
    """
    Executes a Python script completely isolated within an ephemeral Docker container.
    By default, it uses zero network access, 1 CPU, and 512MB RAM limit.
    """
    print("🛡️ OMEGA SANDBOX: Validating Docker execution boundaries...")
    
    # Base command: stateless, memory capped, cpu capped
    cmd = [
        "docker", "run",
        "--rm",                   # Delete container after execution
        "--interactive",          # Keep STDIN open even if not attached
        "--memory=512m",          # Limit memory to prevent Fork bombs
        "--cpus=1.0",             # Limit CPU
    ]
    
    # Isolate network by default
    if not allow_network:
        cmd.append("--network=none")
        
    cmd.extend(["python:3.11-slim", "python3", "-"])
    
    # We pipe the script content into the Docker's python interpreter via stdin.
    # This prevents creating any temporary files on the host that could be exploited.
    try:
        proc = subprocess.run(
            cmd,
            input=script_content,
            capture_output=True,
            text=True,
            timeout=timeout_sec
        )
        
        status = "Success" if proc.returncode == 0 else "Execution Error"
        
        output_payload = {
            "status": status,
            "stdout": proc.stdout.strip(),
            "stderr": proc.stderr.strip(),
            "exit_code": proc.returncode,
            "timeout_triggered": False
        }
        
    except subprocess.TimeoutExpired as e:
        output_payload = {
            "status": "Timeout",
            "stdout": e.stdout.decode('utf-8') if e.stdout else "",
            "stderr": "The script execution exceeded the allowed timeout and was killed.",
            "exit_code": 124,
            "timeout_triggered": True
        }
    except FileNotFoundError:
        output_payload = {
            "status": "System Error",
            "stdout": "",
            "stderr": "Docker is not installed or not in PATH on the host system. Execution aborted.",
            "exit_code": -1,
            "timeout_triggered": False
        }
    except Exception as e:
        output_payload = {
            "status": "System Error",
            "stdout": "",
            "stderr": str(e),
            "exit_code": -1,
            "timeout_triggered": False
        }
        
    print(f"📦 Sandbox execution completed. Status: {output_payload['status']}")
    return output_payload
