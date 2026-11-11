# Copilot instructions for `viikko3/login`

## Build, run, and test

- Use `uv` from this directory. Dependencies and the Python version are declared in `pyproject.toml` and locked in `uv.lock`.
- Install/sync the environment with `uv sync`.
- Start the Flask application with `uv run python src/index.py`. It listens on `http://localhost:5001`.
- Run the complete browser acceptance suite from another terminal with:
  `uv run robot src/tests`
- Run one suite with:
  `uv run robot src/tests/login.robot`
- Run one test case with:
  `uv run robot --test "Login With Correct Credentials" src/tests/login.robot`
- Run the browser tests headlessly with:
  `uv run robot -v HEADLESS:true src/tests`
- Robot Framework writes `output.xml`, `log.html`, and `report.html` in the working directory. These are generated test artifacts, not application source.
- No build script, Python unit-test suite, or lint/format command is configured in `pyproject.toml`. Do not invent a replacement command; validate behavior through the Robot suites unless adding a new tool is part of the task.

## Architecture

- `src/index.py` is the development entry point. It imports the Flask `app` from `src/app.py` and starts it on port 5001.
- `src/app.py` owns the HTTP boundary: page routes render Jinja templates, POST routes read form fields, call the service, and redirect while exposing failures through Flask flash messages.
- `src/services/user_service.py` contains credential checks and registration validation. `UserService` receives a repository dependency, while the module-level `user_service` uses the default repository.
- `src/repositories/user_repository.py` is an in-memory repository. The module-level `user_repository` is shared by the Flask app and is reset through `POST /tests/reset`; application state therefore disappears when the process stops.
- `src/entities/user.py` contains the user data object. Templates under `src/templates/` provide the page UI and inherit the common HTML shell from `layout.html`.
- `src/AppLibrary.py` is a small Robot Framework library that calls the reset and registration HTTP endpoints. `src/tests/resource.robot` centralizes Browser setup, URLs, selectors, and reusable keywords; the suite files describe home, registration, and login flows.
- The browser tests expect the application to already be running at `localhost:5001`. They use Robot Framework Browser with Chromium and a visible browser by default; pass `-v HEADLESS:true` for headless execution.

## Repository-specific conventions

- Preserve the separation between Flask route handling, service validation/authentication, and repository storage. New business rules belong in `UserService`, not in route functions or templates.
- Reuse the module-level repository/service wiring used by the application unless a change explicitly introduces a different lifecycle or persistence strategy.
- Keep user-facing validation/authentication failures as exceptions from the service layer. Routes catch them, flash the exception message, and redirect back to the relevant form.
- Add or update end-to-end behavior in the matching `.robot` suite. Reuse keywords from `src/tests/resource.robot` and reset state in each test setup so tests do not depend on execution order.
- Keep browser selectors compatible with the existing template IDs and visible button/link text (`username`, `password`, `password_confirmation`, and the current page titles).
- When changing routes or form behavior, update both the corresponding Jinja template and its Robot coverage. The `/tests/reset` endpoint is test infrastructure and should remain usable by `AppLibrary`.
- Keep generated Robot output and browser logs out of source changes; `.gitignore` already excludes the standard artifacts.
