"""
PyC2 - File Operations Module
List, read and search files for authorized lab environments
"""

import os
import base64

def list_directory(path="."):
    """List contents of a directory."""
    try:
        path    = os.path.expanduser(path)
        entries = os.listdir(path)
        output  = f"[+] Directory listing: {os.path.abspath(path)}\n"
        output += f"{'─'*50}\n"

        dirs  = sorted([e for e in entries if os.path.isdir(os.path.join(path, e))])
        files = sorted([e for e in entries if os.path.isfile(os.path.join(path, e))])

        for d in dirs:
            output += f"  📁 {d}/\n"
        for f in files:
            size    = os.path.getsize(os.path.join(path, f))
            output += f"  📄 {f:<40} {size} bytes\n"

        output += f"\n  {len(dirs)} dirs, {len(files)} files"
        return output
    except Exception as e:
        return f"[-] Directory listing error: {e}"

def read_file(path):
    """Read contents of a text file."""
    try:
        path = os.path.expanduser(path)
        if not os.path.exists(path):
            return f"[-] File not found: {path}"
        if os.path.getsize(path) > 50000:
            return f"[-] File too large (>50KB). Use file.download instead."
        with open(path, "r", errors="replace") as f:
            content = f.read()
        return f"[+] File: {path}\n{'─'*50}\n{content}"
    except Exception as e:
        return f"[-] Read error: {e}"

def download_file(path):
    """Download a file as base64 encoded string."""
    try:
        path = os.path.expanduser(path)
        if not os.path.exists(path):
            return f"[-] File not found: {path}"
        with open(path, "rb") as f:
            data = f.read()
        encoded = base64.b64encode(data).decode()
        return f"[+] FILE_DOWNLOAD:{os.path.basename(path)}:{encoded}"
    except Exception as e:
        return f"[-] Download error: {e}"

def search_files(directory, keyword):
    """Search for files containing a keyword."""
    try:
        results = []
        for root, dirs, files in os.walk(directory):
            # Skip system directories
            dirs[:] = [d for d in dirs if d not in
                      ['.git', '__pycache__', 'proc', 'sys']]
            for fname in files:
                if keyword.lower() in fname.lower():
                    fpath = os.path.join(root, fname)
                    results.append(fpath)
                if len(results) >= 20:
                    break
            if len(results) >= 20:
                break

        output = f"[+] Search '{keyword}' in {directory}:\n"
        if results:
            for r in results:
                output += f"  📄 {r}\n"
        else:
            output += "  No files found\n"
        return output
    except Exception as e:
        return f"[-] Search error: {e}"

def run_file_ops(command):
    """Route file operation commands."""
    parts = command.strip().split(" ", 2)
    cmd   = parts[0].lower()

    if cmd == "file.ls":
        path = parts[1] if len(parts) > 1 else "."
        return list_directory(path)
    elif cmd == "file.read":
        if len(parts) < 2:
            return "[-] Usage: file.read <path>"
        return read_file(parts[1])
    elif cmd == "file.download":
        if len(parts) < 2:
            return "[-] Usage: file.download <path>"
        return download_file(parts[1])
    elif cmd == "file.search":
        if len(parts) < 3:
            return "[-] Usage: file.search <directory> <keyword>"
        return search_files(parts[1], parts[2])
    else:
        return None  # Not a file command
