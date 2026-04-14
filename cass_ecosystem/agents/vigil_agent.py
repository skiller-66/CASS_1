
from __future__ import annotations


class VigilAgent:
    """Starter execution stub for the VIGIL agent."""

    name = "VIGIL"

    def run(self, instruction: str) -> str:
        return f"{self.name} received: {instruction}"


if __name__ == "__main__":
    agent = VigilAgent()
    print(agent.run("health check"))
