# More than pip

uv is a package manager that goes way beyond the features pip provides.
In fact, the pip-mode is primarily for backward compatibility such as existing CI pipelines.
It provides theses main features:

* Management of multiple Python versions
* Running simple scripts with specified Python versions and dependencies
* Creating isolated Python environments for projects such applications and libraries
* Building Python packages (`uv_build` and other backends)
* Management of global Python tools (`uvx` and `uv tool`)
* A pip interface for backward compatibility
* Fast workflows based on smart caching and implementation in Rust
* Project, user-level, and system-level configuration via `uv.toml` files,
  including support for `pyproject.toml` on the project-level