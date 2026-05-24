#!/usr/bin/env python3
"""Tiny chat agent using Gemma via local Ollama."""

import json
import sys
import urllib.error
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "gemma2:2b"
VERSION = "1.2.0"


def ask(question: str) -> str:
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are a helpful, brief assistant."},
            {"role": "user", "content": question},
        ],
        "stream": False,
    }
    req = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode())
    return data["message"]["content"]


def main() -> None:
    print(f"Simple Gemma agent v{VERSION} (model: {MODEL})")
    print("Type 'quit' to exit.\n")

    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if not question:
            continue
        if question.lower() in {"quit", "exit", "q"}:
            print("Bye!")
            break
        if question.lower() == "help":
            print("Commands: help, quit. Ask anything else!\n")
            continue

        try:
            answer = ask(question)
            print(f"Agent: {answer}\n")
        except urllib.error.URLError:
            print("Error: Is Ollama running? Try: ollama serve\n", file=sys.stderr)
        except Exception as exc:
            print(f"Error: {exc}\n", file=sys.stderr)


if __name__ == "__main__":
    main()
