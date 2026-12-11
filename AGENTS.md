# Project instructions

## Commit, push, and rollback

- Work in a Git checkout of this repository. Fetch the upstream branch before editing and follow the project's branch and pull request workflow.
- Verify each change with the project's checks. Commit each logical change as soon as it is verified, together with its tests and documentation. Keep credentials, private data, and local build outputs out of commits.
- Group related commits into a pull request with one outcome that can be reviewed and tested on its own. Open separate pull requests for independent outcomes.
- Push the working branch and verify that its remote head matches the tested commit before reporting completion. For this public repository, use a signed-in Git client to publish the exact commits checked locally. Use GitHub no-reply author and committer addresses and check outgoing history for private data before pushing.
- To undo a published change, use `git revert <commit>`, run the relevant checks, and push the revert through the same workflow. Revert dependent changes newest first. Rebuild or redeploy from the reverted source when needed.

Follow [CODE_WORKFLOW.md](CODE_WORKFLOW.md) for setup. Run `sh scripts/verify.sh` before implementation and delivery.
