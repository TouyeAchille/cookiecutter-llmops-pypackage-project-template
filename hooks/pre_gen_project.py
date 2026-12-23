"""This script is executed before the project is generated from the template."""

import re
import sys

project_slug = "{{ cookiecutter.project_slug }}"
package_version = "{{ cookiecutter.version }}"
python_version = "{{ cookiecutter.python_version }}"
mlflow_version = "{{ cookiecutter.mlflow_version }}"

if not re.fullmatch(r"^[a-z][a-z0-9_]*$", project_slug):
    raise SystemExit(
        "ERROR: project_slug must contain only lowercase letters, numbers, and underscores."
    )

if not re.fullmatch(r"^\d+\.\d+\.\d+$", package_version):
    raise SystemExit(
        "ERROR: package_version must be in the format x.y.z (e.g., 0.1.0, 1.0.0, 2.3.4)"
    )

if not re.fullmatch(r"^\d+\.\d+$", python_version):
    raise SystemExit(
        "ERROR: python_version must be in the format x.y (e.g., 3.10, 3.11, 3.12, 3.13)"
    )

if not re.fullmatch(r"^\d+\.\d+\.\d+$", mlflow_version):
    raise SystemExit(
        "ERROR: mlflow_version must be in the format x.y.z (e.g., 3.17.0, 3.18.0)"
    )