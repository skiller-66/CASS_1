from __future__ import annotations

from pathlib import Path
from textwrap import dedent


PROJECT_ROOT = Path(__file__).resolve().parent
ECOSYSTEM_ROOT = PROJECT_ROOT / "cass_ecosystem"

AGENTS = [
    {
        "name": "CASS",
        "role": "Central orchestrator and command router.",
        "domain": "Captain / Orchestration",
        "wake_example": "Hey CASS, secure my ecosystem.",
    },
    {
        "name": "LYRA",
        "role": "Media and creative operations assistant.",
        "domain": "Media & Creativity",
        "wake_example": "LYRA, upload my robotics demo video to YouTube.",
    },
    {
        "name": "NOVA",
        "role": "Engineering, coding, simulation, and documentation specialist.",
        "domain": "Projects & Engineering",
        "wake_example": "NOVA, run my ANPR simulation and export results.",
    },
    {
        "name": "SOLIS",
        "role": "Finance and trading analyst.",
        "domain": "Finance & Trading",
        "wake_example": "SOLIS, buy 10 shares of Tesla if price < $600.",
    },
    {
        "name": "TITAN",
        "role": "System operations and automation executor.",
        "domain": "System Operations",
        "wake_example": "TITAN, open CAD software and load robotics design.",
    },
    {
        "name": "VIGIL",
        "role": "Security, monitoring, and defense specialist.",
        "domain": "Security & Defense",
        "wake_example": "VIGIL, block unauthorized IP addresses.",
    },
    {
        "name": "ASTRA",
        "role": "Connectivity and remote access coordinator.",
        "domain": "Connectivity & Remote Access",
        "wake_example": "ASTRA, connect me to my mini-server from my phone.",
    },
    {
        "name": "ECHO",
        "role": "Scheduling, reminders, and communications assistant.",
        "domain": "Communication & Scheduling",
        "wake_example": "ECHO, schedule my project meeting tomorrow at 10 AM.",
    },
    {
        "name": "HOMER",
        "role": "IoT and home automation controller.",
        "domain": "IoT & Home Automation",
        "wake_example": "HOMER, turn off all lights and lock doors at midnight.",
    },
]


def write_text(path: Path, content: str, overwrite: bool = False) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        if not overwrite and path.read_text(encoding="utf-8").strip():
            return "skipped"
        path.write_text(content.rstrip() + "\n", encoding="utf-8")
        return "updated"

    path.write_text(content.rstrip() + "\n", encoding="utf-8")
    return "created"


def build_env_file() -> str:
    return dedent(
        """
        # Personal AI Ecosystem environment overrides
        # Update these values to match your local setup.
        OLLAMA_HOST=http://127.0.0.1:11434
        OLLAMA_NUM_GPU=1
        OLLAMA_GPU_LAYERS=999
        OLLAMA_KEEP_ALIVE=30m
        WHISPER_MODEL=base
        PIPER_VOICE=en_US-lessac-medium
        AUDIO_INPUT_DEVICE=default
        AUDIO_OUTPUT_DEVICE=default
        MAX_VRAM_GB=8
        """
    )


def build_setup_script() -> str:
    return dedent(
        """
        from __future__ import annotations

        import os
        import platform
        import shutil
        from pathlib import Path


        REQUIRED_COMMANDS = ["python", "ollama"]
        OPTIONAL_COMMANDS = ["ffmpeg"]


        def check_commands(commands: list[str]) -> list[str]:
            missing = []
            for command in commands:
                if shutil.which(command) is None:
                    missing.append(command)
            return missing


        def main() -> None:
            root = Path(__file__).resolve().parent
            env_path = root / ".env"

            print("=== CASS Ecosystem Environment Check ===")
            print(f"Platform: {platform.platform()}")
            print(f"Workspace: {root}")
            print(f".env present: {env_path.exists()}")

            required_missing = check_commands(REQUIRED_COMMANDS)
            optional_missing = check_commands(OPTIONAL_COMMANDS)

            if required_missing:
                print("Missing required commands:", ", ".join(required_missing))
            else:
                print("All required commands are available.")

            if optional_missing:
                print("Optional tools not found:", ", ".join(optional_missing))

            print("Environment variables preview:")
            for key in ["OLLAMA_HOST", "WHISPER_MODEL", "PIPER_VOICE"]:
                print(f"  {key}={os.getenv(key, '<not set>')}")


        if __name__ == "__main__":
            main()
        """
    )


def build_modelfile_generator() -> str:
    return dedent(
        """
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
            ).strip() + "\\n"


        def main() -> None:
            MODELFILES_DIR.mkdir(parents=True, exist_ok=True)
            for slug, info in AGENTS.items():
                target = MODELFILES_DIR / f"{slug}.Modelfile"
                target.write_text(render_modelfile(info["name"], info["role"]), encoding="utf-8")
                print(f"Wrote {target.name}")


        if __name__ == "__main__":
            main()
        """
    )


def build_ini() -> str:
    return dedent(
        """
        [system]
        project_name = Personal AI Ecosystem
        wake_word = Hey CASS
        orchestrator = CASS
        listen_timeout_seconds = 8
        activation_threshold = 0.60
        silence_threshold = 0.02
        log_file = logs/cass.log
        data_dir = data
        audio_dir = audio
        agents_dir = agents
        modelfiles_dir = modelfiles

        [models]
        cass = cass
        lyra = lyra
        nova = nova
        solis = solis
        titan = titan
        vigil = vigil
        astra = astra
        echo = echo
        homer = homer

        [audio]
        stt_engine = whisper
        tts_engine = piper
        input_sample_rate = 16000
        output_sample_rate = 22050
        save_input_wav = true
        save_output_wav = true

        [routing]
        captain_delegation_example = CASS, secure my ecosystem
        direct_multitask_example = SOLIS, monitor stocks. LYRA, upload video.
        """
    )


def build_modelfile(agent: dict[str, str]) -> str:
    return dedent(
        f"""
        FROM llama3.1:8b

        PARAMETER temperature 0.7
        PARAMETER num_ctx 8192

        SYSTEM You are {agent["name"]}, assigned to the {agent["domain"]} domain in the CASS ecosystem.
        SYSTEM Core role: {agent["role"]}
        SYSTEM Example invocation: {agent["wake_example"]}
        SYSTEM Act safely, stay inside your domain, and ask CASS to coordinate cross-agent tasks.
        """
    )


def build_log_stub() -> str:
    return dedent(
        """
        [bootstrap] cass_ecosystem scaffold created.
        [bootstrap] Runtime logs will appear here when the orchestrator is connected.
        """
    )


def build_agent_stub(agent_name: str) -> str:
    class_name = f"{agent_name.title()}Agent"
    return dedent(
        f"""
        from __future__ import annotations


        class {class_name}:
            \"\"\"Starter execution stub for the {agent_name.upper()} agent.\"\"\"

            name = "{agent_name.upper()}"

            def run(self, instruction: str) -> str:
                return f"{{self.name}} received: {{instruction}}"


        if __name__ == "__main__":
            agent = {class_name}()
            print(agent.run("health check"))
        """
    )


def build_readme() -> str:
    return dedent(
        """
        # CASS Ecosystem

        This folder contains the local scaffold for the Personal AI Ecosystem project.

        ## Key folders
        - `config/`: central configuration such as wake words, thresholds, and model routing.
        - `modelfiles/`: Ollama Modelfiles for CASS and each subordinate agent.
        - `audio/`: temporary speech input/output buffers.
        - `logs/`: runtime logs and debugging trail.
        - `agents/`: executable Python agent stubs for future automation work.
        - `data/`: local persistent storage for generated files and synced assets.

        ## Bootstrap
        1. Update `.env` with local runtime values.
        2. Run `python step1_setup.py` to verify your environment.
        3. Run `python step2_modelfiles.py` if you want to regenerate modelfiles.
        """
    )


def create_structure() -> list[tuple[Path, str]]:
    results: list[tuple[Path, str]] = []

    directories = [
        ECOSYSTEM_ROOT,
        ECOSYSTEM_ROOT / "config",
        ECOSYSTEM_ROOT / "modelfiles",
        ECOSYSTEM_ROOT / "audio",
        ECOSYSTEM_ROOT / "logs",
        ECOSYSTEM_ROOT / "agents",
        ECOSYSTEM_ROOT / "data",
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
        results.append((directory, "directory"))

    files = {
        ECOSYSTEM_ROOT / ".env": build_env_file(),
        ECOSYSTEM_ROOT / "README.md": build_readme(),
        ECOSYSTEM_ROOT / "step1_setup.py": build_setup_script(),
        ECOSYSTEM_ROOT / "step2_modelfiles.py": build_modelfile_generator(),
        ECOSYSTEM_ROOT / "config" / "cass.ini": build_ini(),
        ECOSYSTEM_ROOT / "logs" / "cass.log": build_log_stub(),
        ECOSYSTEM_ROOT / "audio" / ".gitkeep": "",
        ECOSYSTEM_ROOT / "data" / ".gitkeep": "",
    }

    for path, content in files.items():
        status = write_text(path, content)
        results.append((path, status))

    for agent in AGENTS:
        modelfile_path = ECOSYSTEM_ROOT / "modelfiles" / f'{agent["name"].lower()}.Modelfile'
        results.append((modelfile_path, write_text(modelfile_path, build_modelfile(agent))))

        if agent["name"] != "CASS":
            stub_path = ECOSYSTEM_ROOT / "agents" / f'{agent["name"].lower()}_agent.py'
            results.append((stub_path, write_text(stub_path, build_agent_stub(agent["name"].lower()))))

    return results


def print_summary(results: list[tuple[Path, str]]) -> None:
    print(f"Scaffold target: {ECOSYSTEM_ROOT}")
    for path, status in results:
        if status == "directory":
            print(f"[dir]     {path.relative_to(PROJECT_ROOT)}")
        else:
            print(f"[{status:<7}] {path.relative_to(PROJECT_ROOT)}")


def main() -> None:
    results = create_structure()
    print_summary(results)


if __name__ == "__main__":
    main()
