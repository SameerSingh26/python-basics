# Python Virtual Environment

To create a new Python environment, use the built-in `venv` module.

## On macOS and Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## On Windows

```bash
py -m venv .venv
.venv\Scripts\activate
```

## Useful commands

- To install packages inside the environment:
  ```bash
  pip install <package-name>
  ```
- To deactivate the environment:
  ```bash
  deactivate
  ```

This keeps your project dependencies isolated from the global Python installation.