"""
PyC2 - Recon Module
Network discovery and enumeration for authorized lab environments
"""

import subprocess
import socket
import platform

def get_sysinfo():
    """Gather detailed system information."""
    try:
        info = {
            "hostname":    socket.gethostname(),
            "os":          platform.system(),
            "os_version":  platform.release(),
            "architecture":platform.machine(),
            "processor":   platform.processor(),
            "ip_address":  socket.gethostbyname(socket.gethostname()),
        }
        result = "\n".join([f"  {k:<16}: {v}" for k, v in info.items()])
        return f"[+] System Information:\n{result}"
    except Exception as e:
        return f"[-] Sysinfo error: {e}"

def get_network_interfaces():
    """List all network interfaces and IPs."""
    try:
        result = subprocess.run(
            "ip a", shell=True,
            capture_output=True, text=True
        )
        return f"[+] Network Interfaces:\n{result.stdout}"
    except Exception as e:
        return f"[-] Network interface error: {e}"

def get_running_processes():
    """List all running processes."""
    try:
        result = subprocess.run(
            "ps aux --no-headers | awk '{print $1, $2, $11}' | head -30",
            shell=True, capture_output=True, text=True
        )
        return f"[+] Running Processes (top 30):\n{result.stdout}"
    except Exception as e:
        return f"[-] Process list error: {e}"

def get_open_ports():
    """List open ports on target."""
    try:
        result = subprocess.run(
            "ss -tlnp",
            shell=True, capture_output=True, text=True
        )
        return f"[+] Open Ports:\n{result.stdout}"
    except Exception as e:
        return f"[-] Port scan error: {e}"

def get_active_connections():
    """Show active network connections."""
    try:
        result = subprocess.run(
            "ss -tnp | head -20",
            shell=True, capture_output=True, text=True
        )
        return f"[+] Active Connections:\n{result.stdout}"
    except Exception as e:
        return f"[-] Connections error: {e}"

def get_users():
    """List system users."""
    try:
        result = subprocess.run(
            "cat /etc/passwd | cut -d: -f1,3,7 | grep -v nologin | grep -v false",
            shell=True, capture_output=True, text=True
        )
        return f"[+] System Users:\n{result.stdout}"
    except Exception as e:
        return f"[-] Users error: {e}"

def get_sudo_rights():
    """Check sudo privileges."""
    try:
        result = subprocess.run(
            "sudo -l 2>/dev/null",
            shell=True, capture_output=True, text=True
        )
        output = result.stdout or "No sudo rights or requires password"
        return f"[+] Sudo Rights:\n{output}"
    except Exception as e:
        return f"[-] Sudo check error: {e}"

def ping_sweep(subnet):
    """Basic ping sweep on a subnet e.g. 192.168.56."""
    try:
        alive  = []
        output = f"[+] Ping sweep on {subnet}.0/24:\n"
        for i in range(1, 10):  # Sweep first 10 hosts for lab demo
            ip = f"{subnet}.{i}"
            result = subprocess.run(
                f"ping -c 1 -W 1 {ip}",
                shell=True, capture_output=True
            )
            if result.returncode == 0:
                alive.append(ip)
                output += f"  ✅ {ip} — ALIVE\n"
            else:
                output += f"  ❌ {ip} — no response\n"
        output += f"\n[+] {len(alive)} host(s) alive"
        return output
    except Exception as e:
        return f"[-] Ping sweep error: {e}"

def run_recon(command):
    """Route recon commands."""
    cmd = command.strip().lower()

    if cmd == "recon.sysinfo":
        return get_sysinfo()
    elif cmd == "recon.network":
        return get_network_interfaces()
    elif cmd == "recon.processes":
        return get_running_processes()
    elif cmd == "recon.ports":
        return get_open_ports()
    elif cmd == "recon.connections":
        return get_active_connections()
    elif cmd == "recon.users":
        return get_users()
    elif cmd == "recon.sudo":
        return get_sudo_rights()
    elif cmd.startswith("recon.ping "):
        subnet = command.split(" ", 1)[1].strip()
        return ping_sweep(subnet)
    else:
        return None  # Not a recon command
