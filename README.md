# ⟡ KaliCopilot

> An AI-powered CLI copilot for Kali Linux — built with Python and Claude.

---

## What it does

KaliCopilot sits in your terminal and helps you:

- **Explain tool outputs** — Paste or pipe output from nmap, gobuster, sqlmap, nikto, john, hashcat, etc. and get a plain-English breakdown with next steps
- **Suggest commands** — Describe what you want to do and get the exact Kali command with flag explanations
- **Learn on the go** — Ask about attack techniques, CVEs, protocols, methodologies (PTES, OWASP, MITRE ATT&CK)

---

## Installation

### 1. Clone / download the project

```bash
git clone https://github.com/yourname/kali-copilot.git
cd kali-copilot
```

### 2. Install dependencies

```bash
pip install anthropic rich
```

### 3. Install as a CLI command (optional)

```bash
pip install -e .
```

### 4. Set your Anthropic API key

```bash
export ANTHROPIC_API_KEY="your-key-here"
```

Add this to your `~/.bashrc` or `~/.zshrc` to make it permanent:

```bash
echo 'export ANTHROPIC_API_KEY="your-key-here"' >> ~/.zshrc
source ~/.zshrc
```

Get your key at: https://console.anthropic.com

---

## Usage

### Interactive shell (recommended)

```bash
kali-copilot
# or if not installed:
python3 kali_copilot.py
```

Inside the shell:

| Command | What it does |
|---|---|
| `/run <command>` | Runs the command and explains the output |
| `/clear` | Clears conversation history |
| `/help` | Shows help |
| `/exit` | Quit |
| Anything else | Chat with the AI |

### One-shot query

```bash
kali-copilot -q "How do I enumerate SMB shares?"
kali-copilot -q "What is a reverse shell and how do I set one up with netcat?"
```

### Run a command and auto-explain

```bash
kali-copilot -r "nmap -sV -sC 192.168.1.1"
kali-copilot -r "gobuster dir -u http://target.com -w /usr/share/wordlists/dirb/common.txt"
```

### Explain a saved output file

```bash
kali-copilot -f nmap_scan.txt
kali-copilot -f nikto_output.txt
```

---

## Example interactions

```
└─▶ What does nmap -sV -sC -p- do?

└─▶ /run nmap -F 192.168.1.0/24

└─▶ I found port 8080 open with Apache Tomcat 7 — what should I try next?

└─▶ Explain the difference between a bind shell and a reverse shell

└─▶ How does SQL injection work and how do I test for it with sqlmap?
```

---

## Legal Notice

This tool is intended for **authorized penetration testing, CTF challenges, and educational purposes only**.  
Unauthorized access to computer systems is illegal. Always obtain written permission before testing.

---

## Tech Stack

| Component | Library |
|---|---|
| AI | `anthropic` (Claude Sonnet) |
| Terminal UI | `rich` |
| CLI | `argparse` |
| Shell execution | `subprocess` |
