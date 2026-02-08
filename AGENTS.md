# AGENTS.md - Context & Guidelines for AI Agents

## Project Overview
This repository contains a **production-ready deployment of Apache Superset** using Podman Compose and Valkey (Redis alternative). It also includes a custom TypeScript visualization plugin in `extentions/learn-ext01`.

## Repository Structure
- `.` : Root deployment configuration (Podman, Python).
  - `superset_config.py` : Main Superset configuration file. Overrides default settings.
  - `docker-compose.yml` : Orchestration for Superset, Worker, Beat, DB, Valkey.
  - `Dockerfile`: Custom image definition, installing additional Python dependencies.
  - `requirements.txt`: Python dependencies installed via `uv pip` in Dockerfile.
- `extentions/learn-ext01/` : Custom Superset Chart Plugin (TypeScript/React).
  - `src/`: Source code for the plugin.
  - `test/`: Unit tests (Jest).
  - `package.json`: NPM scripts and dependencies.
  - `tsconfig.json`: TypeScript configuration.

## Technology Stack
- **Backend:** Python 3.9+, Flask (Superset Core).
- **Frontend:** TypeScript, React (Custom Plugin).
- **Infrastructure:** Podman, Podman Compose, PostgreSQL, Valkey.
- **Package Managers:** `pip` / `uv` (Python), `npm` (Node.js).

## Development Guidelines

### 1. Build & Run Commands

#### Deployment (Root)
- **Start Services:**
  ```bash
  podman-compose up --build -d
  ```
- **Stop Services:**
  ```bash
  podman-compose down
  ```
- **View Logs:**
  ```bash
  podman-compose logs -f [service_name]
  # Example: podman-compose logs -f superset
  # Example: podman-compose logs -f superset-worker
  ```
- **Shell Access:**
  ```bash
  podman-compose exec superset /bin/bash
  ```
- **Initialize DB:**
  ```bash
  # Upgrade DB schema
  podman-compose exec superset superset db upgrade
  # Initialize roles/permissions
  podman-compose exec superset superset init
  ```
- **Create Admin User:**
  ```bash
  podman-compose exec superset superset fab create-admin --username admin --firstname Superset --lastname Admin --email admin@superset.com --password admin
  ```

#### Plugin Development (`extentions/learn-ext01`)
- **Install Dependencies:**
  ```bash
  cd extentions/learn-ext01
  npm ci
  ```
- **Build Plugin:**
  ```bash
  npm run build
  # Builds CJS (lib/), ESM (esm/), and types
  ```
- **Watch Mode (Dev):**
  ```bash
  npm run dev
  # Watches for changes and rebuilds ESM output
  ```
- **Run Tests:**
  ```bash
  npm run test
  # Run all tests using Jest
  ```
- **Run Specific Test:**
  ```bash
  # Run a specific test file
  npm test -- path/to/test.ts
  # Run tests matching a name pattern
  npm test -- -t "test name pattern"
  ```
- **Type Check:**
  ```bash
  npm run ts-types
  # Generates .d.ts files
  ```

### 2. Code Style & Conventions

#### General
- **License Headers:** All new source files MUST include the Apache 2.0 license header. Use existing files (e.g., `src/index.ts`) as a template.
- **Formatting:** Ensure consistent indentation (2 spaces for JS/TS/JSON, 4 spaces for Python).

#### TypeScript / React (Plugin)
- **Style:** Follow Airbnb-like strict linting.
  - Prefer **named exports** over default exports.
  - Use functional components with React Hooks.
  - Strong typing: Avoid `any`. Define interfaces/types in `src/types.ts` or co-located with components.
  - Use `const` for variables, `let` only when necessary.
- **Testing:**
  - Use `jest` for unit testing.
  - Tests should be co-located or in `test/` directory mirroring source structure.
  - Mock external dependencies using `jest.mock`.
  - Mocks should be placed in `__mocks__` or adjacent to tests.

#### Python (Configuration)
- **Style:** Follow **PEP 8**.
- **Naming:** `snake_case` for variables and functions, `UpperCamelCase` for classes.
- **Environment Variables:**
  - Use `os.getenv` with default fallbacks for sensitive configuration.
  - Do not hardcode secrets. Use the `SUPERSET_SECRET_KEY` env var.

### 3. Docker & Infrastructure
- **Base Image:** `apache/superset:6.0.0rc4`.
- **Package Installation:** Uses `uv pip install` for faster builds. Modify `requirements.txt` to add packages.
- **Valkey:** Used as a drop-in replacement for Redis. Connection strings use `redis://valkey:6379/...`.
- **Ports:**
  - Superset: 8088
  - PgAdmin: 8081
  - Postgres: 5432 (internal)
  - Valkey: 6379 (internal)

## Common Tasks for Agents

### Adding Python Dependencies
1. Add the package to `requirements.txt` in the root directory.
2. Rebuild the Podman image:
   ```bash
   podman-compose up --build -d superset superset-worker superset-beat
   ```

### Updating Superset Configuration
1. Modify `superset_config.py`.
2. Restart the Superset service to apply changes:
   ```bash
   podman-compose restart superset
   ```

### Creating Visualization Plugins
1. Use `extentions/learn-ext01` as a reference.
2. Structure:
   - `src/plugin/index.ts`: Entry point for the plugin definition.
   - `src/plugin/transformProps.ts`: Transforms query response to chart props.
   - `src/plugin/controlPanel.ts`: Defines the controls in Explore view.
   - `src/LearnExt01.tsx`: The React component rendering the chart.
3. Ensure `package.json`, `tsconfig.json`, and `jest.config.js` are properly configured.

### Troubleshooting
- **Database Connection Issues:** Check `podman-compose logs db`. Ensure `superset` service waits for `db` (configured in `depends_on`).
- **Worker/Celery Issues:** Check `podman-compose logs superset-worker`. Ensure it can connect to Valkey (`redis://valkey:6379/1`).
- **Plugin Build Errors:** Run `npm ci` to ensure clean install. Check `tsconfig.json` for path aliases or reference issues.
