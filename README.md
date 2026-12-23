# cookiecutter-llmops-pypackage-project-template

Initialize llmops python package project template

## 1.  Project Configuration

Generate the project structure by type :

```bash
uvx cruft create https://github.com/TouyeAchille/cookiecutter-llmops-pypackage-project-template.git
```

When creating a new project from this template, you will be prompted to provide the following configuration variables.

These variables define your project metadata, Python package structure, development environment, and MLOps tooling.

| Variable | Description | Default |
| --- | --- | --- |
| `project_name` | Human-readable name of your project. Used in documentation and project metadata. | `RAG` |
| `project_slug` | The project directory name. Use lowercase letters and hyphens. | `RAG` |
| `RAG` | Python import package name. Use lowercase letters and underscores. | `RAG` |
| `project_team` | Name of the team or organization responsible for developing and maintaining the project. | — |
| `author_name` | Full name of the initial project author or maintainer. | — |
| `author_mail` | Email address of the initial project author or maintainer. | — |
| `version` | Initial project release version, following Semantic Versioning (SemVer). | `0.1.0` |
| `year` | Copyright year embedded in the project license. | `2026` |
| `description` | A concise summary of the project's purpose, scope, and primary functionality. | — |
| `python_version` | Target Python version used to configure the development environment, `.python-version`, and `requires-python`. | `3.11` |
| `mlflow_version` | MLflow version pinned for experiment tracking, model lifecycle management, and MLOps workflows. | `3.18.2` |

### Configuration Guidelines

- **Naming conventions:** Use human-readable names for `project_name`, kebab-case for `project_slug`, and snake_case for `package_name`.
- **Project ownership:** Provide the appropriate team and author information to establish project ownership and maintainability.
- **Versioning:** Follow Semantic Versioning (`MAJOR.MINOR.PATCH`) for project releases.
- **Python compatibility:** Select a Python version compatible with your dependencies and deployment infrastructure.
- **MLOps reproducibility:** Pin the MLflow version to ensure consistent experiment tracking and model lifecycle management across environments.

> **Note:** Default values are provided as starting points. Customize them according to your project's requirements and organizational standards.

## Ressources

- <a href="https://cookiecutter.readthedocs.io/en/stable/index.html">cookiecutter</a>
- <a href="https://cruft.github.io/cruft/"> cruft </a>
- <a href="https://jinja.palletsprojects.com/en/stable/">jinja</a>
- <a href="https://docs.astral.sh/uv/"> uv </a>e
