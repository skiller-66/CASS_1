
from __future__ import annotations


class TitanAgent:
    """Starter execution stub for the TITAN agent."""

    name = "TITAN"

    def run(self, instruction: str) -> str:
        return f"{self.name} received: {instruction}"


if __name__ == "__main__":
    agent = TitanAgent()
    print(agent.run("health check"))
