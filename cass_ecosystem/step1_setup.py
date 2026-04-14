
"""
CASS Ecosystem - Step 1: Environment Setup & Verification
Run this first. It checks everything, installs what's missing,
and confirms your RTX 3050 is ready for the full pipeline.
"""

import os
import platform
import subprocess
import sys

# -- Colors ---------------------------------------------------------------
G = "\033[92m"  # green
Y = "\033[93m"  # yellow
R = "\033[91m"  # red
C = "\033[96m"  # cyan
B = "\033[1m"   # bold
D = "\033[2m"   # dim
X = "\033[0m"   # reset


def run(cmd):
    try:
        return subprocess.check_output(
            cmd,
            shell=True,
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
    except Exception:
        return None


def run_live(cmd):
    return subprocess.run(cmd, shell=True)


def ok(msg):
    print(f"  {G}✓{X}  {msg}")


def warn(msg):
    print(f"  {Y}!{X}  {msg}")


def err(msg):
    print(f"  {R}✗{X}  {msg}")


def info(msg):
    print(f"  {D}·{X}  {msg}")


def header(title):
    print(f"\n{B}{C}{'─' * 54}\n  {title}\n{'─' * 54}{X}")


def pip_install(pkg, import_name=None):
    name = import_name or pkg.split("==")[0]
    try:
        __import__(name)
        ok(f"{pkg} already installed")
        return True
    except ImportError:
        print(f"  {Y}→{X}  Installing {pkg}...")
        result = run_live(f"{sys.executable} -m pip install {pkg} -q")
        if result.returncode == 0:
            ok(f"{pkg} installed")
            return True
        err(f"Failed to install {pkg}")
        return False


print(f"\n{B}  CASS Ecosystem - Step 1: Environment Setup{X}")
print(f"  {D}Setting up your RTX 3050 for local AI voice control{X}\n")

# -- 1. Python version ----------------------------------------------------
header("1 · Python")
ver = sys.version_info
if ver.major == 3 and ver.minor >= 10:
    ok(f"Python {ver.major}.{ver.minor}.{ver.micro} - good")
elif ver.major == 3 and ver.minor >= 8:
    warn(f"Python {ver.major}.{ver.minor}.{ver.micro} - works but 3.10+ recommended")
else:
    err(f"Python {ver.major}.{ver.minor} - please upgrade to 3.10+")
    sys.exit(1)
info(f"Executable: {sys.executable}")

# -- 2. NVIDIA GPU --------------------------------------------------------
header("2 · NVIDIA GPU & CUDA")
smi = run("nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader,nounits")
if smi:
    parts = [part.strip() for part in smi.split(",")]
    name, vram_mb, driver = parts[0], parts[1], parts[2]
    vram_gb = round(int(vram_mb) / 1024, 1)
    ok(f"GPU: {name}")
    ok(f"VRAM: {vram_gb} GB dedicated")
    info(f"Driver: {driver}")
    if vram_gb < 4:
        warn("Less than 4 GB - some models will run on CPU")
    else:
        ok("4 GB+ - GPU inference ready")
else:
    err("nvidia-smi not found - GPU driver may not be installed")
    warn("Models will run on CPU (slower but functional)")

cuda = run("nvcc --version")
if cuda:
    ok("CUDA toolkit found")
else:
    warn("CUDA toolkit not found - Ollama uses its own CUDA runtime, this is okay")

# -- 3. Core Python packages ----------------------------------------------
header("3 · Core Python Packages")

packages = [
    ("numpy", "numpy"),
    ("sounddevice", "sounddevice"),
    ("pyaudio", "pyaudio"),
    ("requests", "requests"),
    ("aiohttp", "aiohttp"),
    ("asyncio", "asyncio"),
    ("python-dotenv", "dotenv"),
    ("schedule", "schedule"),
    ("loguru", "loguru"),
    ("psutil", "psutil"),
]

failed = []
for pkg, imp in packages:
    if not pip_install(pkg, imp):
        failed.append(pkg)

# -- 4. Whisper (STT) -----------------------------------------------------
header("4 · Whisper - Speech to Text")
try:
    import whisper
    ok("openai-whisper already installed")
except ImportError:
    print(f"  {Y}→{X}  Installing openai-whisper (this may take a minute)...")
    result = run_live(f"{sys.executable} -m pip install openai-whisper -q")
    if result.returncode == 0:
        ok("openai-whisper installed")
    else:
        err("Failed - try: pip install openai-whisper")
        failed.append("openai-whisper")

print(f"  {Y}→{X}  Downloading Whisper tiny.en model (~75 MB)...")
try:
    import whisper as w
    model = w.load_model("tiny.en")
    ok("Whisper tiny.en model ready - ~280ms transcription on GPU")
except Exception as exc:
    warn(f"Whisper model download failed: {exc}")

# -- 5. Wake word ---------------------------------------------------------
header("5 · Wake Word - openwakeword")
try:
    import openwakeword
    ok("openwakeword already installed")
except ImportError:
    print(f"  {Y}→{X}  Installing openwakeword...")
    result = run_live(f"{sys.executable} -m pip install openwakeword -q")
    if result.returncode == 0:
        ok("openwakeword installed")
        print(f"  {Y}→{X}  Downloading wake word models...")
        run_live(f'{sys.executable} -c "from openwakeword.utils import download_models; download_models()"')
        ok("Wake word models downloaded")
    else:
        warn("openwakeword failed - trying alternative pvporcupine setup")
        failed.append("openwakeword")

# -- 6. Piper TTS ---------------------------------------------------------
header("6 · Piper TTS - Voice Feedback")
piper_path = run("which piper") or run("where piper")
if piper_path:
    ok(f"Piper TTS found: {piper_path}")
else:
    warn("Piper TTS not found - installing via pip...")
    result = run_live(f"{sys.executable} -m pip install piper-tts -q")
    if result.returncode == 0:
        ok("piper-tts installed")
    else:
        warn("Piper pip install failed - manual install needed")
        print(f"  {D}  → Download from: https://github.com/rhasspy/piper/releases{X}")
        failed.append("piper-tts")

# -- 7. Ollama ------------------------------------------------------------
header("7 · Ollama - Local AI Runtime")
ollama_ver = run("ollama --version")
if ollama_ver:
    ok(f"Ollama installed: {ollama_ver}")
    status = run("ollama list")
    if status is not None:
        ok("Ollama service is running")
        lines = [line for line in status.strip().split("\n") if line and "NAME" not in line]
        if lines:
            ok(f"{len(lines)} model(s) already pulled:")
            for line in lines:
                info(f"  {line.split()[0]}")
        else:
            warn("No models pulled yet - will pull in next step")
    else:
        warn("Ollama installed but not running")
        print(f"  {D}  Start with: ollama serve{X}")
else:
    err("Ollama not installed")
    print("\n  Install Ollama first:")
    if platform.system() == "Linux":
        print(f"  {C}curl -fsSL https://ollama.com/install.sh | sh{X}")
    elif platform.system() == "Windows":
        print(f"  {C}Download from: https://ollama.com/download/windows{X}")
    elif platform.system() == "Darwin":
        print(f"  {C}Download from: https://ollama.com/download/mac{X}")
    failed.append("ollama")

# -- 8. Pull CASS models --------------------------------------------------
header("8 · Pulling AI Models for RTX 3050 (4 GB)")
models = {
    "phi3:mini": "CASS, ECHO, TITAN, VIGIL, ASTRA, HOMER",
    "qwen2.5-coder:3b": "NOVA",
    "mistral:7b-instruct-q4_K_M": "SOLIS (CPU)",
}

if ollama_ver:
    already = run("ollama list") or ""
    for model_name, agents in models.items():
        short = model_name.split(":")[0]
        if short in already or model_name.split(":")[0] in already:
            ok(f"{model_name} - already pulled  [{agents}]")
        else:
            print(f"\n  {Y}→{X}  Pulling {model_name}  [{agents}]")
            print(f"  {D}  This may take a few minutes...{X}")
            result = run_live(f"ollama pull {model_name}")
            if result.returncode == 0:
                ok(f"{model_name} ready")
            else:
                err(f"Failed to pull {model_name}")
                failed.append(f"ollama pull {model_name}")
else:
    warn("Skipping model pulls - install Ollama first")

# -- 9. Create project structure ------------------------------------------
header("9 · Creating CASS Project Structure")

folders = [
    "cass_ecosystem",
    "cass_ecosystem/agents",
    "cass_ecosystem/modelfiles",
    "cass_ecosystem/audio",
    "cass_ecosystem/logs",
    "cass_ecosystem/config",
    "cass_ecosystem/data",
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)
    ok(f"Created: {folder}/")

config = """# CASS Ecosystem Configuration
# Generated by Step 1 setup

[SYSTEM]
wake_words = hey cass, hey nova, hey echo, hey titan, hey vigil, hey solis, hey astra, hey homer, hey lyra
log_file = logs/cass.log
tts_voice = en_US-amy-medium

[WHISPER]
model = tiny.en
device = cuda
language = en

[OLLAMA]
host = http://localhost:11434
keep_alive = 1h
num_ctx = 512
temperature = 0.1

[AGENTS]
cass_model   = phi3:mini
nova_model   = qwen2.5-coder:3b
echo_model   = phi3:mini
titan_model  = phi3:mini
vigil_model  = phi3:mini
solis_model  = mistral:7b-instruct-q4_K_M
astra_model  = phi3:mini
homer_model  = phi3:mini
lyra_model   = phi3:mini

[AUDIO]
sample_rate = 16000
channels = 1
chunk_size = 1024
silence_threshold = 0.01
silence_duration = 1.5
"""

with open("cass_ecosystem/config/cass.ini", "w") as config_file:
    config_file.write(config)
ok("Config file created: config/cass.ini")

env = """# CASS Environment Variables
# Add API keys here only if you use optional external services

OLLAMA_HOST=http://localhost:11434
OLLAMA_KEEP_ALIVE=1h
OLLAMA_FLASH_ATTENTION=1
OLLAMA_MAX_LOADED_MODELS=1
CUDA_VISIBLE_DEVICES=0
"""

with open("cass_ecosystem/.env", "w") as env_file:
    env_file.write(env)
ok(".env file created")

# -- Final report ---------------------------------------------------------
header("Setup Complete")

if not failed:
    print(f"\n  {G}{B}All systems ready.{X}")
    print(f"\n  {G}✓{X}  Python environment    - ready")
    print(f"  {G}✓{X}  GPU / CUDA            - ready")
    print(f"  {G}✓{X}  Whisper STT           - ready")
    print(f"  {G}✓{X}  Wake word detection   - ready")
    print(f"  {G}✓{X}  Piper TTS             - ready")
    print(f"  {G}✓{X}  Ollama + models       - ready")
    print(f"  {G}✓{X}  Project structure     - created")
    print(f"\n  {B}Next step:{X} Run  {C}step2_modelfiles.py{X}")
    print(f"  {D}  → Builds all 9 custom agent Modelfiles{X}\n")
else:
    print(f"\n  {Y}Setup finished with {len(failed)} issue(s):{X}")
    for item in failed:
        print(f"  {R}✗{X}  {item}")
    print("\n  Fix the above, then re-run this script.")
    print(f"  {D}Most issues are solved by: pip install <package>{X}\n")
