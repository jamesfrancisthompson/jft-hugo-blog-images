# Project instructions

## Commit, push, and rollback

- Work in a Git checkout of this repository. Fetch the upstream branch before editing and follow the project's branch and pull request workflow.
- Verify each change with the project's checks. Commit one logical change at a time with its tests and documentation. Keep credentials, private data, and local build outputs out of commits.
- Push the working branch and verify that its remote head matches the tested commit before reporting completion. If the command line cannot authenticate, use the authenticated GitHub connection and fetch the result into the checkout.
- To undo a published change, use `git revert <commit>`, run the relevant checks, and push the revert through the same workflow. Revert dependent changes newest first. Rebuild or redeploy from the reverted source when needed.
