import subprocess

def run_cmd(cmd, timeout=10):
    try:
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
            text=True
        )
        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip())
        return result.stdout
    except FileNotFoundError:
        raise FileNotFoundError(f"Command not found: {cmd[0]}")
