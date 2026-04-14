
from __future__ import annotations


class LyraAgent:
    """Starter execution stub for the LYRA agent."""

    name = "LYRA"

    def run(self, instruction: str) -> str:
        return f"{self.name} received: {instruction}"


if __name__ == "__main__":
    agent = LyraAgent()
    print(agent.run("health check"))
