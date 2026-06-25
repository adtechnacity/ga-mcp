# How to Contribute

This repository is a fork of
[`googleanalytics/google-analytics-mcp`](https://github.com/googleanalytics/google-analytics-mcp),
maintained at [`adtechnacity/ga-mcp`](https://github.com/adtechnacity/ga-mcp).
Contributions to the fork are welcome via pull request.

> **Sending a change upstream instead?** If your change is broadly useful and
> you'd rather contribute it to the original project, open it against
> `googleanalytics/google-analytics-mcp`. Upstream requires a
> [Google Contributor License Agreement](https://cla.developers.google.com/) and
> follows [Google's Open Source Community Guidelines](https://opensource.google.com/conduct/).
> **Those requirements apply to upstream contributions only — not to this fork.**

## Code reviews

All submissions require review. We use GitHub pull requests for this purpose.
Consult [GitHub Help](https://help.github.com/articles/about-pull-requests/) for
more information on using pull requests.

## Code Style

This library conforms to [PEP 8](https://www.python.org/dev/peps/pep-0008/)
style guidelines and enforces an 80 character line width. It's recommended that
any contributor run the auto-formatter [`black`](https://github.com/psf/black).
To get started, first install the dev tools:

```
pip install -e ".[dev]"
```

Then run the formatter on all Python files:

```
nox -s format
```

## Test changes

1.  Add or update unit tests in the `tests` directory.

1.  Run the unit tests for the supported Python versions that are available in
    your environment:

    ```
    nox -s tests*
    ```

### Run the local server while developing

Point your MCP client at your working copy so it runs the server from your local
source files. With [`uv`](https://docs.astral.sh/uv/) (recommended), set the
`command`/`args` of your `mcpServers` entry to:

```json
      "command": "uv",
      "args": ["--directory", "PATH_TO_REPO", "run", "python", "-m", "analytics_mcp.server"],
```

Replace `PATH_TO_REPO` with the path where you cloned the repo. When running
Gemini from a terminal, add `--debug` to see how it processes prompts.

### Run a branch straight from GitHub

`pipx` can run a branch of the fork without cloning. Use `--no-cache` so `pipx`
gets the latest changes. Here's an `mcpServers` entry that runs the latest code
from a branch named `awesome-feature-42`:

```json
{
  "mcpServers": {
    "analytics-mcp": {
      "command": "pipx",
      "args": [
        "run",
        "--no-cache",
        "--spec",
        "git+https://github.com/adtechnacity/ga-mcp.git@awesome-feature-42",
        "analytics-mcp"
      ],
      "env": {
        "GOOGLE_APPLICATION_CREDENTIALS": "PATH_TO_CREDENTIALS_JSON",
        "GOOGLE_PROJECT_ID": "YOUR_PROJECT_ID"
      }
    }
  }
}
```
