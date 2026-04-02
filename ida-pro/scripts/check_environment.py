#!/usr/bin/env python3
"""
Environment check script for IDA Pro MCP skill.
Verifies prerequisites and installation status.
"""

import sys
import subprocess
import os
import platform

def run_cmd(cmd, shell=False):
    """Run command and return (success, output)"""
    try:
        result = subprocess.run(cmd, shell=shell, capture_output=True, text=True, timeout=10)
        return result.returncode == 0, result.stdout.strip() + (f"\n{result.stderr.strip()}" if result.stderr else "")
    except subprocess.TimeoutExpired:
        return False, "Timeout"
    except Exception as e:
        return False, str(e)

def check_python():
    """Check Python version >= 3.11"""
    version = sys.version_info
    ok = version.major == 3 and version.minor >= 11
    return ok, f"{version.major}.{version.minor}.{version.micro}"

def check_mcporter():
    """Check if mcporter CLI is available"""
    success, output = run_cmd(["which", "mcporter"])
    if success:
        # Get version
        success_ver, ver_out = run_cmd(["mcporter", "--version"])
        if success_ver:
            return True, f"Found at {output}, version: {ver_out}"
        return True, f"Found at {output}"
    return False, "Not found in PATH"

def check_ida_installation():
    """Check for IDA Pro installation (common paths)"""
    paths = []
    
    # Linux paths
    if platform.system() == "Linux":
        paths = [
            "/opt/ida",
            "/opt/ida-pro",
            "/usr/local/ida",
            os.path.expanduser("~/ida"),
            os.path.expanduser("~/ida-pro"),
        ]
    # Windows paths (if running on Windows)
    elif platform.system() == "Windows":
        paths = [
            "C:\\Program Files\\IDA Pro",
            "C:\\Program Files (x86)\\IDA Pro",
            os.path.expanduser("~\\AppData\\Local\\Programs\\IDA Pro"),
        ]
    # macOS paths
    elif platform.system() == "Darwin":
        paths = [
            "/Applications/IDA Pro*.app",
            "/Applications/IDA*.app",
            os.path.expanduser("~/Applications/IDA Pro*.app"),
        ]
    
    found = []
    for path in paths:
        if os.path.exists(path):
            found.append(path)
        # Check for wildcard expansion
        if "*" in path:
            import glob
            matches = glob.glob(path)
            found.extend(matches)
    
    return bool(found), f"Found at: {', '.join(found)}" if found else "Not found in common locations"

def check_ida_mcp():
    """Check if ida-pro-mcp Python package is installed"""
    try:
        import ida_pro_mcp
        return True, f"Version: {getattr(ida_pro_mcp, '__version__', 'unknown')}"
    except ImportError:
        return False, "Package not importable"

def check_ida_process():
    """Check if IDA Pro process is running"""
    system = platform.system()
    if system == "Linux":
        success, output = run_cmd(["pgrep", "-f", "ida"])
        if success:
            pids = output.split()
            return True, f"Running PIDs: {', '.join(pids)}"
    elif system == "Windows":
        success, output = run_cmd(["tasklist", "/FI", "IMAGENAME eq ida*.exe"], shell=True)
        if success and "ida" in output.lower():
            return True, "IDA process found"
    elif system == "Darwin":
        success, output = run_cmd(["pgrep", "-f", "IDA"])
        if success:
            pids = output.split()
            return True, f"Running PIDs: {', '.join(pids)}"
    return False, "No running IDA process detected"

def check_mcporter_config():
    """Check if mcporter config exists"""
    config_paths = [
        os.path.expanduser("~/.mcporter/mcporter.json"),
        "./config/mcporter.json",
    ]
    for path in config_paths:
        if os.path.exists(path):
            return True, f"Config found at {path}"
    return False, "No mcporter config found"

def main():
    print("=== IDA Pro MCP Environment Check ===\n")
    
    checks = [
        ("Python 3.11+", check_python()),
        ("mcporter CLI", check_mcporter()),
        ("IDA Pro Installation", check_ida_installation()),
        ("ida-pro-mcp Package", check_ida_mcp()),
        ("Running IDA Process", check_ida_process()),
        ("mcporter Config", check_mcporter_config()),
    ]
    
    all_ok = True
    for name, (ok, detail) in checks:
        status = "✓" if ok else "✗"
        color = "\033[92m" if ok else "\033[91m"
        reset = "\033[0m"
        print(f"{color}{status}{reset} {name}: {detail}")
        if not ok:
            all_ok = False
    
    print(f"\n{'='*50}")
    if all_ok:
        print("\033[92m✓ All checks passed. Environment is ready.\033[0m")
    else:
        print("\033[91m✗ Some checks failed. See recommendations below.\033[0m")
        print("\nRecommendations:")
        if not checks[0][1][0]:  # Python
            print("- Install Python 3.11 or higher")
        if not checks[1][1][0]:  # mcporter
            print("- Install mcporter: npm install -g mcporter")
        if not checks[2][1][0]:  # IDA installation
            print("- Install IDA Pro 8.3+ (IDA Free not supported)")
        if not checks[3][1][0]:  # ida-pro-mcp package
            print("- Install ida-pro-mcp: pip install ida-pro-mcp")
            print("- Or install from GitHub: pip install https://github.com/mrexodia/ida-pro-mcp/archive/refs/heads/main.zip")
        if not checks[4][1][0]:  # Running IDA
            print("- Launch IDA Pro and open a binary file")
            print("- Start MCP plugin: Edit → Plugins → MCP (Ctrl+Alt+M)")
        if not checks[5][1][0]:  # Config
            print("- Create mcporter config: mcporter config add ida-pro-mcp <command>")
    
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())