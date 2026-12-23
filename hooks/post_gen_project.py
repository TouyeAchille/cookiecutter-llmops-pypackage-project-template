"""This script is executed after the project is generated from the template."""

from pathlib import Path


for directory in ("mlruns",):
    Path(directory).mkdir(parents=True, exist_ok=True)

for file in ("mlflow.db",):
    Path(file).touch(exist_ok=True)

print("LLMOPS Python Package Template generation completed.")