import argparse

from langgraph.types import Command

from snackstack.graph import graph
from snackstack.logger import setup_logger
from snackstack.voice.recorder import VoiceRecorder
from snackstack.voice.speaker import VoiceSpeaker
from snackstack.state import StackState

logger = setup_logger("main")


class SnackStackAssistant:
    def __init__(self, voice: str = "nova", enable_voice: bool = False, thread_id: str = "test-1"):
        self.graph = graph
        self.config = {"configurable": {"thread_id": thread_id}}
        self.state = StackState()
        self.voice = voice
        self.enable_voice = enable_voice
        if enable_voice:
            self.speaker = VoiceSpeaker(voice=voice)
            self.recorder = VoiceRecorder()
        else:
            self.speaker = None
            self.recorder = None

    def ask(self, user_query: str) -> str:
        """Process the user query through the graph and return the final response."""
        self.state.update(
            {
                "user_query": user_query,
                "menu_response": None,
                "order_response": None,
            }
        )
        res = self.graph.invoke(self.state, config=self.config)
        while "__interrupt__" in res:
            prompt_msg = res["__interrupt__"][0].value["message"]
            if self.enable_voice:
                print(f"\nAssistant: {prompt_msg}")
                self.speaker.speak(prompt_msg)
                (_, user_reply) = self.recorder.record_and_transcribe()
            else:
                user_reply = input(f"{prompt_msg}\n> ")
            res = self.graph.invoke(Command(resume=user_reply), config=self.config)

        return res.get("final_answer", "No response generated.")

    def run_text_loop(self) -> None:
        """Run an interactive text REPL that reads user input, calls ask(), and logs responses."""
        logger.info("Starting SnackStack text REPL. Type 'exit' or 'quit' to stop.")
        while True:
            try:
                user_query = input("\nYou: ").strip()
            except (KeyboardInterrupt, EOFError):
                logger.info("Exiting SnackStack REPL.")
                break

            if not user_query:
                continue
            if user_query.lower() in {"exit", "quit", "q"}:
                logger.info("Goodbye!")
                break

            response = self.ask(user_query)
            logger.info("Assistant response: %s", response)
            print(f"\nAssistant: {response}")

    def run_voice_loop(self) -> None:
        """Run an interactive voice REPL that records user speech, calls ask(), and plays responses."""
        if not self.enable_voice:
            logger.error("Voice mode is not enabled. Please enable it to use voice features.")
            return

        logger.info("Starting SnackStack voice REPL. Speak your query after the beep.")
        while True:
            try:
                (_, user_query) = self.recorder.record_and_transcribe()
            except (KeyboardInterrupt, EOFError):
                logger.info("Exiting SnackStack voice REPL.")
                break

            if not user_query:
                continue
            if user_query.lower() in {"exit", "quit", "q"}:
                logger.info("Goodbye!")
                break

            response = self.ask(user_query)
            logger.info("Assistant response: %s", response)
            print(f"\nAssistant: {response}")
            self.speaker.speak(response)


def main() -> None:
    """Entry point for the SnackStack assistant."""
    parser = argparse.ArgumentParser(description="SnackStack Multi-Agent Assistant")
    parser.add_argument("--voice", action="store_true", help="Enable voice input/output mode")
    args = parser.parse_args()

    assistant = SnackStackAssistant(enable_voice=args.voice)
    if assistant.enable_voice:
        assistant.run_voice_loop()
    else:
        assistant.run_text_loop()

if __name__ == "__main__":
    main()
