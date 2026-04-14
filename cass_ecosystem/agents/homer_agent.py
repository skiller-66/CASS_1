
from __future__ import annotations


class HomerAgent:
    """Starter execution stub for the HOMER agent."""

    name = "HOMER"

    def run(self, instruction: str) -> str:
        return f"{self.name} received: {instruction}"


if __name__ == "__main__":
    agent = HomerAgent()
    print(agent.run("health check"))
