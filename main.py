#!/usr/bin/env python3
"""Jarvis AI Assistant - run: python main.py   (voice: python main.py --voice)"""
import sys

from jarvis.commands import handle
from jarvis.voice import listen, speak


def main():
    voice_mode = "--voice" in sys.argv
    print("Jarvis is ready. Type 'help' for commands, 'exit' to quit.")
    if voice_mode:
        speak("Jarvis is ready.")
    while True:
        command = None
        if voice_mode:
            command = listen()
            if command:
                print("You said:", command)
            else:
                print("(voice not heard - type instead)")
        if not command:
            try:
                command = input("You: ")
            except (EOFError, KeyboardInterrupt):
                print("\nGoodbye!")
                break
        reply, should_exit = handle(command)
        print("Jarvis:", reply)
        if voice_mode:
            speak(reply.splitlines()[0] if reply else "")
        if should_exit:
            break


if __name__ == "__main__":
    main()
