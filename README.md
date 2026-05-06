# ⚡ PyC2 — Red Team Command & Control Framework

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.x-black?style=flat-square&logo=flask)
![License](https://img.shields.io/badge/License-Educational-red?style=flat-square)
![Platform](https://img.shields.io/badge/Platform-Kali%20Linux-purple?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

> ⚠️ **DISCLAIMER:** This tool is built strictly for **educational purposes**,
> **CTF competitions**, and **authorized penetration testing lab environments only**.
> Never use against systems you don't own or have explicit written permission to test.
> The author is not responsible for any misuse.

---

## 📌 About

**PyC2** is a fully functional Python-based **Command & Control (C2) Framework**
built as a portfolio project to demonstrate red team skills including:

- Custom C2 server/agent architecture
- AES-256 encrypted communications
- Post-exploitation modules
- Web-based operator dashboard
- Automated PDF engagement report generation

Built and tested on **Kali Linux** in an **isolated VMware lab environment**.

---

## 🖥️ Dashboard Preview

╔══════════════════════════════════════════════════╗
║         ⚡ PyC2 RED TEAM DASHBOARD               ║
║  Active Sessions | Command Panel | Activity Log  ║
╚══════════════════════════════════════════════════╝

---

## 🏗️ Architecture

┌─────────────────────────────────────────────────────┐
│              ATTACKER MACHINE (Kali)                │
│                                                     │
│  ┌─────────────┐     ┌──────────────────────────┐  │
│  │ Operator CLI │     │  Flask C2 Server :8080   │  │
│  │ (Terminal)  │────▶│  /register  /checkin     │  │
│  └─────────────┘     │  /result    /dashboard   │  │
│                       └──────────┬───────────────┘  │
│  ┌─────────────┐                 │                  │
│  │  Web        │                 │ HTTP (AES-256)   │
│  │  Dashboard  │                 │                  │
│  └─────────────┘     ┌──────────▼───────────────┐  │
│                       │      TARGET MACHINE       │  │
│                       │  Agent (Beacon 3-8s)      │  │
│                       │  Encrypted Comms          │  │
│                       └──────────────────────────┘  │
└─────────────────────────────────────────────────────┘

---

## ✨ Features

### 🔐 Encrypted Communications
- AES-256-CBC encryption on all C2 traffic
- Random IV per message — prevents pattern analysis
- Encrypted commands AND results

### 📡 Agent Beaconing
- HTTP-based callback agent
- Randomized jitter (3–8s intervals) — evades timing detection
- Auto-registration on first connect
- Survives connection drops with auto-retry

### 🖥️ Web Operator Dashboard
- Dark-themed SOC-style browser interface
- Live session table with agent details
- One-click quick commands
- Real-time terminal output
- Activity log with color-coded events
- PDF report export

### ⌨️ Terminal Operator Console
- Interactive CLI for session management
- Session listing and interaction
- Built-in help menu

### 🔍 Recon Module
| Command | Description |
|---------|-------------|
| `recon.sysinfo` | Full system information |
| `recon.network` | Network interfaces & IPs |
| `recon.processes` | Running processes |
| `recon.ports` | Open ports |
| `recon.connections` | Active connections |
| `recon.users` | Local system users |
| `recon.sudo` | Sudo privileges |
| `recon.ping <subnet>` | Ping sweep |

### 📁 File Module
| Command | Description |
|---------|-------------|
| `file.ls <path>` | List directory |
| `file.read <path>` | Read text file |
| `file.download <path>` | Download file (base64) |
| `file.search <dir> <kw>` | Search files by keyword |

### 💾 Persistence Module *(Lab Only)*
| Command | Description |
|---------|-------------|
| `persist.install` | Add crontab persistence |
| `persist.check` | Check persistence status |
| `persist.remove` | Remove persistence ✅ |

---

## 🗂️ Project Structure

PyC2/
├── server/
│   ├── c2_server.py        # Flask C2 server + all API routes
│   └── operator_cli.py     # Interactive terminal console
├── agent/
│   └── agent.py            # Beacon agent (runs on target)
├── modules/
│   ├── crypto.py           # AES-256 encryption module
│   ├── recon.py            # Network recon module
│   ├── file_ops.py         # File operations module
│   └── persistence.py      # Persistence module (lab only)
├── templates/
│   └── dashboard.html      # Dark web operator dashboard
├── logs/                   # Auto-generated activity logs
├── .gitignore
├── requirements.txt
└── README.md

---

## ⚙️ Installation & Setup

### Requirements
- Kali Linux (recommended) or any Debian-based Linux
- Python 3.8+
- Two VMs on Host-Only network (attacker + target)

### 1. Clone the repository
```bash
git clone https://github.com/tejaslokare001/PyC2-RedTeam-Framework.git
cd PyC2-RedTeam-Framework
```

### 2. Install dependencies
```bash
pip3 install -r requirements.txt
```

### 3. Start C2 Server (Attacker VM)
```bash
python3 server/c2_server.py
```

### 4. Configure & Deploy Agent (Target VM)
```bash
# Edit agent IP to point to your C2 server
nano agent/agent.py
# Change: C2_SERVER = "http://YOUR_KALI_IP:8080"

python3 agent/agent.py
```

### 5. Open Web Dashboard
http://127.0.0.1:8080/dashboard

### 6. Or use Terminal Console
```bash
python3 server/operator_cli.py
```

---

## 🗺️ MITRE ATT&CK Mapping

| Technique ID | Name | Tactic | Implementation |
|-------------|------|--------|----------------|
| T1059 | Command & Scripting Interpreter | Execution | Shell command handler |
| T1071 | Application Layer Protocol | C2 | HTTP beacon |
| T1573 | Encrypted Channel | C2 | AES-256-CBC |
| T1053 | Scheduled Task/Job | Persistence | Crontab module |
| T1082 | System Information Discovery | Discovery | recon.sysinfo |
| T1049 | System Network Connections | Discovery | recon.network |
| T1057 | Process Discovery | Discovery | recon.processes |
| T1083 | File and Directory Discovery | Discovery | file.ls |

---

## 🧪 Lab Setup (VMware)
VM 1 — Kali Linux (Attacker)
└── Runs: c2_server.py + operator_cli.py
└── Network: VMnet1 Host-Only
VM 2 — Target Linux/Windows
└── Runs: agent.py
└── Network: VMnet1 Host-Only (same as VM1)

Both VMs communicate over isolated Host-Only network.
No internet access — completely safe lab environment.

---

## 📦 Dependencies
flask
requests
cryptography
colorama
reportlab
python-dotenv

Install all:
```bash
pip3 install flask requests cryptography colorama reportlab python-dotenv
```

---

## 🚧 Development Roadmap

- [x] Core C2 server + agent architecture
- [x] AES-256 encrypted communications
- [x] Randomized beacon jitter
- [x] Recon module
- [x] File operations module
- [x] Persistence module
- [x] Web operator dashboard
- [x] PDF engagement report generator
- [ ] HTTPS transport (Week 5)
- [ ] Multiple agent support
- [ ] Windows agent support
- [ ] Screenshot module

---

## 👨‍💻 Author

**Tejas Lokare**
SOC Analyst | Red Teamer | Cybersecurity Professional

- 📧 Lokaretejas122@gmail.com
- 🔗 [LinkedIn](https://www.linkedin.com/in/tejas-lokare-b18388299/)
- 🐙 [GitHub](https://github.com/tejaslokare001)

---

## 📜 License

This project is for **educational purposes only**.
Built as a portfolio project to demonstrate red team skills.
Only use in authorized lab environments.

---

> *"The best way to learn security is to understand how attacks work."*

