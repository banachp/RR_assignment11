# RR Assignment 11 – Reproducible Project

A minimal reproducible Python project managed with [uv](https://docs.astral.sh/uv/).

## Prerequisites

- Python 3.10+
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Setup

```bash
# Clone the repo
git clone https://github.com/<your-username>/RR_assignment11.git
cd RR_assignment11

# Install dependencies (creates .venv automatically)
uv sync
```

## Run

```bash
uv run main.py
```

This loads the seaborn "penguins" dataset and prints a summary.
