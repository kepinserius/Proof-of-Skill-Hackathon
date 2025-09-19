import docker
import tempfile
import os
import time
from typing import Dict, List, Tuple

# Docker sandbox configuration
SANDBOX_CONFIG = {
    "network_disabled": True,
    "mem_limit": "256m",
    "cpu_quota": 10000,  # 10% of CPU time
    "timeout": 10,  # seconds
    "image": "python:3.9-alpine"
}

def run_code_in_sandbox(code: str, tests: str) -> Tuple[bool, List[str]]:
    """
    Run code in a Docker sandbox with security constraints.
    
    Args:
        code: The user's code to execute
        tests: The test code to run against the user's code
        
    Returns:
        Tuple of (success, logs)
    """
    client = docker.from_env()
    
    # Create a temporary directory for the code
    with tempfile.TemporaryDirectory() as temp_dir:
        # Write code and tests to files
        with open(os.path.join(temp_dir, "solution.py"), "w") as f:
            f.write(code)
            
        with open(os.path.join(temp_dir, "test_solution.py"), "w") as f:
            f.write(tests)
        
        try:
            # Run the code in a Docker container with security constraints
            container = client.containers.run(
                SANDBOX_CONFIG["image"],
                command=["python", "test_solution.py"],
                volumes={temp_dir: {"bind": "/app", "mode": "ro"}},
                working_dir="/app",
                network_disabled=SANDBOX_CONFIG["network_disabled"],
                mem_limit=SANDBOX_CONFIG["mem_limit"],
                cpu_quota=SANDBOX_CONFIG["cpu_quota"],
                detach=True
            )
            
            # Wait for the container to finish with timeout
            result = container.wait(timeout=SANDBOX_CONFIG["timeout"])
            
            # Get the logs
            logs = container.logs().decode("utf-8").strip().split("\n")
            
            # Remove the container
            container.remove()
            
            # Return success status and logs
            return result["StatusCode"] == 0, logs
            
        except Exception as e:
            return False, [f"Error running code in sandbox: {str(e)}"]

# Example usage:
# code = "def add(a, b): return a + b"
# tests = "from solution import add\nassert add(2, 3) == 5\nprint('All tests passed')"
# success, logs = run_code_in_sandbox(code, tests)