
from __future__ import annotations


class AstraAgent:
    """Starter execution stub for the ASTRA agent."""

    name = "ASTRA"

    def run(self, instruction: str) -> str:
        return f"{self.name} received: {instruction}"


if __name__ == "__main__":
    agent = AstraAgent()
    print(agent.run("health check"))
