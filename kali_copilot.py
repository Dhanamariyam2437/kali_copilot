#!/usr/bin/env python3

import os
import sys
import subprocess
import argparse

try:
    from groq import Groq
except ImportError:
    print("ERROR: groq library not installed. Run: pip install groq")
    sys.exit(1)

try:
    from rich.console import Console
    from rich.markdown import Markdown
    from rich.panel import Panel
    from rich.prompt import Prompt
    from rich.syntax import Syntax
    from rich.theme import Theme
except ImportError:
    print("ERROR: rich library not installed. Run: pip install rich")
    sys.exit(1)

KALI_THEME = Theme({
    "info":    "bold cyan",
    "warn":    "bold yellow",
    "error":   "bold red",
    "success": "bold green",
    "header":  "bold bright_cyan",
    "cmd":     "bold bright_green",
})

console = Console(theme=KALI_THEME)

SYSTEM_PROMPT = """You are KaliCopilot, an expert AI assistant for Kali Linux and cybersecurity.
You help with:
- Explaining output from tools like nmap, gobuster, nikto, sqlmap, hashcat, etc.
- Suggesting the right commands and explaining each flag
- Teaching cybersecurity concepts, attack techniques, and methodologies

Always remind users to only test systems they have permission to access.
Format commands in code blocks. Be clear and direct.
"""

conversation_history = []


def get_client():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        console.print(Panel(
            "[error]GROQ_API_KEY is not set![/error]\n\n"
            "Run this command first:\n\n"
            "[cmd]$env:GROQ_API_KEY=\"your-key-here\"[/cmd]\n\n"
            "Get your free key at: https://console.groq.com",
            title="[error]Missing API Key[/error]",
            border_style="red"
        ))
        sys.exit(1)
    return Groq(api_key=api_key)


def get_response(client, user_message):
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    all_messages = [{"role": "system", "content": SYSTEM_PROMPT}] + conversation_history

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=all_messages,
            max_tokens=2048,
            temperature=0.7,
        )
        reply = response.choices[0].message.content

    except Exception as e:
        error_msg = str(e)
        console.print(f"\n[error]Error: {error_msg}[/error]\n")
        conversation_history.pop()
        return

    conversation_history.append({
        "role": "assistant",
        "content": reply
    })

    console.print()
    console.print(Panel(
        Markdown(reply),
        title="[header]KaliCopilot[/header]",
        border_style="cyan",
        padding=(1, 2),
    ))
    console.print()


def run_command_and_explain(client, command):
    console.print(Panel(
        f"[cmd]{command}[/cmd]",
        title="[warn]Running Command[/warn]",
        border_style="yellow"
    ))

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=60
        )
        output = result.stdout or result.stderr or "(no output)"
    except subprocess.TimeoutExpired:
        output = "Command timed out after 60 seconds."
    except Exception as e:
        output = f"Could not run command: {str(e)}"

    console.print(Panel(
        Syntax(output[:3000], "bash", theme="monokai"),
        title="[info]Output[/info]",
        border_style="dim"
    ))

    prompt = f"""I ran this command on my system:

{command}

Here is the output:
{output[:3000]}

Please explain:
1. What this output means
2. What was discovered
3. What should I do next?
"""
    get_response(client, prompt)


def show_help():
    console.print(Panel(
        "[info]Available commands:[/info]\n\n"
        "  [cmd]/run <command>[/cmd]   Run a command and explain the output\n"
        "  [cmd]/clear[/cmd]           Clear conversation history\n"
        "  [cmd]/help[/cmd]            Show this help\n"
        "  [cmd]/exit[/cmd]            Quit\n\n"
        "[info]Example questions:[/info]\n\n"
        "  What does nmap -sV do?\n"
        "  How do I find open ports?\n"
        "  Explain SQL injection\n"
        "  What tools are good for web enumeration?\n"
        "  /run ipconfig",
        title="[header]Help[/header]",
        border_style="cyan"
    ))


def interactive_shell(client):
    console.print(Panel(
        "[header]KaliCopilot[/header] - AI Assistant for Kali Linux\n"
        "Powered by Groq (Free)\n\n"
        "Type [cmd]/help[/cmd] to see available commands\n"
        "Or just ask any cybersecurity question!",
        title="[header]Welcome[/header]",
        border_style="cyan",
        padding=(1, 2),
    ))

    while True:
        try:
            user_input = Prompt.ask("\n[bold magenta]kali-copilot[/bold magenta]").strip()
        except (KeyboardInterrupt, EOFError):
            console.print("\n[info]Goodbye! Stay legal.[/info]")
            break

        if not user_input:
            continue

        if user_input.lower() in ("/exit", "/quit", "exit", "quit"):
            console.print("[info]Goodbye! Stay legal.[/info]")
            break

        elif user_input.lower() == "/clear":
            conversation_history.clear()
            console.clear()
            console.print("[success]Conversation cleared.[/success]")

        elif user_input.lower() in ("/help", "help"):
            show_help()

        elif user_input.lower().startswith("/run "):
            command = user_input[5:].strip()
            if command:
                run_command_and_explain(client, command)
            else:
                console.print("[warn]Usage: /run <command>[/warn]")

        else:
            get_response(client, user_input)


def main():
    parser = argparse.ArgumentParser(
        prog="kali-copilot",
        description="AI Copilot for Kali Linux - Powered by Groq"
    )
    parser.add_argument("-q", "--query", help="Ask a single question and exit")
    parser.add_argument("-r", "--run", help="Run a command and explain its output")
    args = parser.parse_args()

    client = get_client()

    if args.query:
        get_response(client, args.query)
    elif args.run:
        run_command_and_explain(client, args.run)
    else:
        interactive_shell(client)


if __name__ == "__main__":
    main()
