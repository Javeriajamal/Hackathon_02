# Evolution of Todo

This repository contains the **Evolution of Todo** project developed using
**Spec-Driven Development** and **AI-generated code (Claude Code)**.

The project is implemented in **five strictly ordered phases**, from a
Python CLI application to a cloud-native, distributed AI system.

See `Constitution.md` for governing rules and each `phase-*` directory
for phase-specific details.



---

## Phase 1 – CLI Todo Application

### Usage
This is a command-based CLI application. Each command is executed using:

python main.py <command> [arguments]

Example:
python main.py add "Buy milk" "Remember to buy from the store"

### Data Storage
This CLI Todo application stores tasks **in memory only**.
Tasks are not persisted to disk and are cleared each time the program exits.

### Task IDs
Each task is assigned a numeric id to ensure uniqueness.