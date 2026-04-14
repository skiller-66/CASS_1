# CASS Ecosystem

CASS Ecosystem is a local AI voice control environment optimized for an RTX 3050 (4 GB VRAM) setup. It orchestrates a primary AI agent (CASS) and several specialized subordinate agents (ECHO, TITAN, VIGIL, ASTRA, HOMER, NOVA, SOLIS, LYRA) running on local LLMs using Ollama.

## Features
- **Local AI Inference**: Powered by Ollama using models like `phi3:mini`, `qwen2.5-coder:3b`, and `mistral:7b-instruct-q4_K_M`.
- **Speech to Text**: Real-time transcription using `openai-whisper`.
- **Wake Word Detection**: Local wake word recognition using `openwakeword`.
- **Text to Speech**: Fast local voice feedback with `piper-tts`.
- **Hardware Optimized**: Tuned specifically for 4 GB VRAM NVIDIA GPUs.

## Repository Structure
- `cass_ecosystem/`: Contains the core setup scripts, agents, configuration, and logs for the ecosystem.
  - `step1_setup.py`: Environment verification, dependency installation, and model downloading.
  - `step2_modelfiles.py`: Generates the Ollama Modelfiles for all agents.
  - `agents/`: Python stubs for specialized subordinate agents.
  - `config/`: Central configurations including wake words and model routing.
  - `modelfiles/`: Generated Ollama Modelfiles for CASS and subordinate agents.
- `build_folders.py`: Helper script to construct initial project directories.
- `requirements.txt`: Python dependencies required for the project.

## Installation & Setup

1. **Prerequisites**: 
   Ensure you have Python 3.10+, NVIDIA Drivers, CUDA Toolkit, and [Ollama](https://ollama.com/) installed.

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Setup**:
   The `step1_setup.py` script verifies your environment, installs missing components (like `whisper` and `openwakeword` models), downloads Ollama models, and initializes the `.env` and `cass.ini` configurations.
   ```bash
   cd cass_ecosystem
   python step1_setup.py
   ```

4. **Generate Modelfiles**:
   Build the custom agent Modelfiles for Ollama to use.
   ```bash
   python step2_modelfiles.py
   ```

## Agents
- **CASS**: The primary orchestrator.
- **Subordinates**: ECHO, TITAN, VIGIL, ASTRA, HOMER, NOVA, SOLIS, LYRA. Each agent has its own specific system prompt and capabilities, configured via the generated Modelfiles.

## License
[MIT License](LICENSE)