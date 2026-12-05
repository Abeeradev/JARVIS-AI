
import time

from src.core.command_router import process_command
from src.core.voice_input import listen
from src.core.speech_engine import speak


def main():
    print("JARVIS AI Assistant is running.")

    while True:

        # SLEEPING MODE
        print("\nJARVIS: Sleeping...")

        while True:
            command = listen(timeout=1, phrase_time_limit=3)

            if command == "speech_service_error":
                continue

            if command == "microphone_error":
                print("JARVIS: Microphone unavailable.")
                return

            command = command.strip().lower().strip(" .,!?:;")

            # Exit works even while sleeping
            if command == "exit":
                print("JARVIS: Shutting down...")
                speak("Goodbye! Shutting down.")
                return

            if command == "jarvis":
                print("JARVIS: Listening...")
                speak("Yes, I'm listening.")
                break

        # ACTIVE MODE
        last_activity = time.monotonic()

        while True:
            remaining = 10 - (time.monotonic() - last_activity)

            if remaining <= 0:
                speak("Going back to sleep.")
                break

            command = listen(
                timeout=remaining,
                phrase_time_limit=7
            )

            if command == "silence_timeout":
                continue

            if command == "speech_service_error":
                continue

            if command == "microphone_error":
                print("JARVIS: Microphone unavailable.")
                return

            if not command:
                continue

            command = command.strip().lower().strip(" .,!?:;")

            print(f"You: {command}")

            if command == "exit":
                print("JARVIS: Shutting down...")
                speak("Goodbye! Shutting down.")
                return

            if command == "jarvis":
                response = "I'm already listening."
            else:
                response = process_command(command)

            print(f"JARVIS: {response}")
            speak(response)

            last_activity = time.monotonic()


if __name__ == "__main__":
    main()
