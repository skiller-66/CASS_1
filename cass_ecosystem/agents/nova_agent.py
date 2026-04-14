
from __future__ import annotations


class NovaAgent:
    """Starter execution stub for the NOVA agent."""

    name = "NOVA"

    def run(self, instruction: str) -> str:
        return f"{self.name} received: {instruction}"


if __name__ == "__main__":
    agent = NovaAgent()
    print(agent.run("health check"))
