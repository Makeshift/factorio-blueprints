# factorio-blueprints

A Python project for creating Factorio blueprints programmatically using [factorio-draftsman](https://github.com/redruin1/factorio-draftsman).

## Prerequisites

- [mise](https://mise.jdx.dev/) for tool version management
- [uv](https://docs.astral.sh/uv/) for Python package management

## Setup

### Install mise and uv

```bash
# Install mise
curl https://mise.run | sh

# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Install Python and dependencies

```bash
# Install Python version specified in .mise.toml
mise install

# Install project dependencies
uv sync
```

## Usage

### Run the example blueprint

```bash
uv run python example_blueprint.py
```

This will create a simple blueprint demonstrating:
- Constant combinators spelling out "hello"
- Display panels for each letter
- A blinking lamp circuit controlled by combinators

The blueprint string will be exported to `example_blueprint.txt` which you can import into Factorio.

### Run the main script

```bash
uv run python main.py
```

## Development

### VSCode Integration

This project is configured for optimal VSCode intellisense support with Pylance:

1. Open the project in VSCode
2. Install the Python extension
3. VSCode will automatically use the virtual environment at `.venv/`
4. Type hints and autocompletion should work out of the box

### Adding dependencies

```bash
uv add <package-name>
```

### Removing dependencies

```bash
uv remove <package-name>
```

## Project Structure

- `example_blueprint.py` - Example script demonstrating factorio-draftsman usage
- `main.py` - Entry point for the application
- `pyproject.toml` - Project configuration and dependencies
- `.mise.toml` - Tool version management configuration
- `.vscode/settings.json` - VSCode configuration for Pylance

## Resources

- [factorio-draftsman Documentation](https://factorio-draftsman.readthedocs.io/)
- [factorio-draftsman GitHub](https://github.com/redruin1/factorio-draftsman)
- [uv Documentation](https://docs.astral.sh/uv/)
- [mise Documentation](https://mise.jdx.dev/)