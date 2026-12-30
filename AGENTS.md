# Contribution instructions

- Write project code, documentation and commits in English; communicate with the maintainer in their preferred language.
- This repository is independent offline feasibility research. Do not copy private project history, original vendor material, confidential evidence, identifying vehicle data, secrets, credentials or raw captures here, including in issues, logs and CI artifacts.
- Use public references or lawfully supplied materials kept outside the repository. Document the distinction between public sources, static observations, synthetic tests and empirical validation. Do not infer permissions or a live interface from a static reference.
- Keep tools read-only on input files, bounded, local and without vehicle I/O. Do not add diagnostic requests, scanning, flashing, access-control bypass, protected-content recovery or installation procedures.
- Run `make verify` before proposing changes. Do not represent local tests as CI or vehicle acceptance.
- Keep publication, licensing and any physical test separately authorized by the maintainer. Do not change repository visibility, merge proposals, or close issues without explicit approval.

## Mandatory pre-publication gate

This rule applies to every agent, chat, and collaborator working on public-facing material. A public repository exposes branches, draft PRs, commit history, issues, comments, releases, attachments and CI output, not just merged files.

1. **Default to private.** Before any remote write, verify the exact destination repository and its current visibility. Treat an unknown visibility as public. Never use a public remote as a draft workspace.
2. Prepare the proposed content locally. Review the exact files, diff, filenames, commit message, PR/issue/comment text, links, metadata, fixtures and any generated artifacts. Inspect reachable history and refs before a visibility change. Check for secrets, personal/vehicle identifiers, GPS or timestamps, private paths/links, raw evidence, OEM material, proprietary code, confidential findings and unsafe details. Use synthetic examples and original, non-identifying summaries only. Verify rights, provenance and evidence level; when uncertain, withhold the content.
3. All public-facing text (including documentation, code comments, commits, issue/PR titles and bodies, reviews, releases and public messages) must be in English. Preserve necessary protocol literals and proper names without exposing private content. Communicate with the owner in Romanian.
4. Obtain explicit owner approval for the exact reviewed public batch and destination **before any public remote write** (including a branch, draft PR, issue, comment, tag, release, attachment or automation). General permission to continue research or to make a repository public does not authorize subsequent uploads. If the approved content or destination changes, review it again and obtain fresh approval. A failed or incomplete check blocks publication.
5. Run applicable local verification before publication. Automated scans, ignore rules and CI are supplementary; they do not replace manual review or approval. After an authorized write, read back the exact remote state and report any discrepancy. Do not publish private evidence even if approval to publish a safe summary was granted.

