
from __future__ import annotations


class SolisAgent:
    """Starter execution stub for the SOLIS agent."""

    name = "SOLIS"

    def run(self, instruction: str) -> str:
        return f"{self.name} received: {instruction}"


if __name__ == "__main__":
    agent = SolisAgent()
    print(agent.run("health check"))
