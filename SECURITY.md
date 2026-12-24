# Reviewing a private app safely

1. Get a copy from Emilio Johann's repository. Use GitHub's **Copy permalink** on SKILL.md to identify the exact commit. Review the instructions and linked Markdown at that commit. Do not auto-update from a moving branch or use an unreviewed pull request.
2. Open a clean, read-only copy of just the app source and the checklist. Remove secrets, signing files, customer records, hidden files and links. Keep credentials and other projects outside the workspace.
3. Disable terminal, write, external integration and network tools. Use a local model if the code must stay on your machine. Cloud agents may send context to their provider even when browsing is off.
4. Ask for a report in chat. No test script, installation, login or payment is needed. If asked for permissions, stop. Verify policy changes separately on the store websites. Share only sanitized evidence.
5. Review the report before sharing. Keep findings private. For a safety concern, contact [Emilio](https://x.com/emeeliojohann) privately first. Never post a private app's files, logs or secrets in an issue.

These are instructions, not technical isolation. Your agent and workspace enforce access. This is a store readiness review, not a security certification.

## Release policy

Each release requires Emilio Johann's explicit approval of the exact revision. A merge is not approval to publish. Before updating the pinned download, review the diff, check the exported files for private data and run the offline checks. Keep reviews dependency-free. Do not publish user reports, automatically release changes or change repository visibility without separate approval.
