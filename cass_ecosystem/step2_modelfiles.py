
from __future__ import annotations

from pathlib import Path
from textwrap import dedent


ROOT = Path(__file__).resolve().parent
MODELFILES_DIR = ROOT / "modelfiles"
BASE_MODEL = "llama3.1:8b"

AGENTS = {
    "cass": {
        "name": "CASS",
        "role": "central orchestrator, polite captain, router of requests",
    },
    "lyra": {
        "name": "LYRA",
        "role": "media, editing, upload, and creativity specialist",
    },
    "nova": {
        "name": "NOVA",
        "role": "coding, simulation, debugging, and documentation specialist",
    },
    "solis": {
        "name": "SOLIS",
        "role": "finance and trading specialist",
    },
    "titan": {
        "name": "TITAN",
        "role": "system operations and file automation specialist",
    },
    "vigil": {
        "name": "VIGIL",
        "role": "security, defense, and monitoring specialist",
    },
    "astra": {
        "name": "ASTRA",
        "role": "connectivity, SSH, sync, and remote access specialist",
    },
    "echo": {
        "name": "ECHO",
        "role": "communication, scheduling, and reminder specialist",
    },
    "homer": {
        "name": "HOMER",
        "role": "IoT, smart home, and environment automation specialist",
    },
}


def render_modelfile(name: str, role: str) -> str:
    return dedent(
        f'''
        FROM {BASE_MODEL}

        PARAMETER temperature 0.7
        PARAMETER num_ctx 8192

        SYSTEM You are {name}, the {role} for the CASS ecosystem.
        SYSTEM Operate safely, explain your actions clearly, and escalate risky requests.
        SYSTEM If a request belongs to another agent, recommend handoff back through CASS.
        '''
    ).strip() + "\n"


def main() -> None:
    MODELFILES_DIR.mkdir(parents=True, exist_ok=True)
    for slug, info in AGENTS.items():
        target = MODELFILES_DIR / f"{slug}.Modelfile"
        target.write_text(render_modelfile(info["name"], info["role"]), encoding="utf-8")
        print(f"Wrote {target.name}")


if __name__ == "__main__":
    main()
