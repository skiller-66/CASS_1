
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
