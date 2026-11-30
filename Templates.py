
import os
import logging
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s]: %(message)s:"
)

project_name = "cnn_classification"

list_of_files = [
    ".github/workflows/.gitkeep",

    f"src/{project_name}/__init__.py",

    f"src/{project_name}/components/__init__.py",
    f"src/{project_name}/components/data_ingestion.py",
    f"src/{project_name}/components/model_trainer.py",

    f"src/{project_name}/utils/__init__.py",
    f"src/{project_name}/utils/common.py",

    f"src/{project_name}/config/__init__.py",
    f"src/{project_name}/config/configuration.py",

    f"src/{project_name}/pipeline/__init__.py",

    f"src/{project_name}/entity/__init__.py",

    f"src/{project_name}/constants/__init__.py",


    "config/config.yaml",
    "dvc.yaml",
    "params.yaml",
    "requirements.txt",
    "setup.py",

    "research/trials.ipynb",
    "test.py",
    "templates/index.html"
]

for filepath in list_of_files:

    filepath = Path(filepath)

    filedir = filepath.parent
    filename = filepath.name

    if filedir != Path("."):
        filedir.mkdir(parents=True, exist_ok=True)
        logging.info(
            f"Creating directory: {filedir}"
        )

    if not filepath.exists() or filepath.stat().st_size == 0:

        if filepath.suffix == ".ipynb":
            filepath.write_text(
                '{"cells": [], "metadata": {}, '
                '"nbformat": 4, "nbformat_minor": 5}',
                encoding="utf-8"
            )
        else:
            filepath.touch()

        logging.info(f"Creating empty file: {filepath}")

    else:
        logging.info(f"{filename} already exists")
