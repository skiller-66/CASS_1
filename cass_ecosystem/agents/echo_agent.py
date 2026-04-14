
from __future__ import annotations


class EchoAgent:
    """Starter execution stub for the ECHO agent."""

    name = "ECHO"

    def run(self, instruction: str) -> str:
        return f"{self.name} received: {instruction}"


if __name__ == "__main__":
    agent = EchoAgent()
    print(agent.run("health check"))
