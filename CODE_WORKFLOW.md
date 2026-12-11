# Contributor workflow

1. Fetch upstream and branch from `main`. Link one issue to the project board and describe the behavior and failure cases in OpenSpec before implementation.
2. Install Git, uv, OpenSpec 2.2.0 and Gitleaks 8.30.1. Run `uvx --from pre-commit==4.7.0 pre-commit install` once per checkout.
3. Run `sh scripts/verify.sh` before feature work and before delivery. Use uv to check PNG structure and checksums. This asset repository has no application dependencies or build step.
4. Commit one verified change with its tests and documentation. Follow [AGENTS.md](AGENTS.md) for publication and rollback. When publishing, verify the remote commit, link the issue and check results in a focused PR, then confirm CI after merge.

If setup fails, fix the named files first. Stage new setup files before verification. Keep credentials, local data and build outputs out of Git.
