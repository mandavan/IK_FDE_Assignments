from langgraph.types import Command

from snackstack.graph import graph
from snackstack.logger import setup_logger
from snackstack.state import StackState

logger = setup_logger("main")


class SnackStackAssistant:
    def __init__(self, thread_id: str = "test-1"):
        self.graph = graph
        self.config = {"configurable": {"thread_id": thread_id}}
        self.state = StackState()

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


if __name__ == "__main__":
    assistant = SnackStackAssistant()
    assistant.run_text_loop()

