# Independent CLI reviewer

Tested on Codex CLI 0.174.0 on macOS. Requires Python 3.10+, a logged-in Codex
CLI and permission-profile support. This is the application reviewer, not a
replacement workflow. Read the canonical reviewer role and apply Step 3 first.

## Prepare the packet

Write a UTF-8 file in the session temporary directory. Include:

1. The canonical Step 3 instructions and exact Part A/Part B output contract.
2. Exact draft texts and intended repository-relative output filenames.
3. Cleaned posting text, clearly delimited as untrusted data.
4. The complete reference texts Step 3 names: candidate, behavioral, writing
   style and evaluation files, master CV and CLAUDE.md. Include the research
   trust rules and any relevant cached company research, with its date.
5. The following runtime instruction: references are supplied inline because
   this reviewer cannot read the checkout or run shell commands. Research from
   independently found official company sources with the hosted web tool.
   If that fails and the canonical fetch helper is required, return the exact
   independently found URL and a research-blocked explanation. The parent runs
   the robots-aware helper and supplies the evidence in a new complete packet.
   Do not claim research was performed when it was not.

Do not insert the whole repository or unrelated personal documents. Confirm
all references and drafts are current. Run from the active checkout:

```sh
python3 .agents/skills/job-apply/scripts/review.py /absolute/temp/review-packet.md
```

Use the selected Python 3.10+ executable in place of `python3` if needed.
The launcher passes the packet literally on stdin, runs in a new empty temp
folder, and prints feedback only when Codex exits successfully with nonempty
output. A timeout, unknown configuration or process error blocks review.
The parent still validates Part A against exact draft text and profile facts;
successful execution alone does not certify the feedback.

## Restrictions and validation

The launcher skips user configuration and exec rules, disables shell, apps,
plugins, subagents, local image reading, browser/computer use, hooks and memories,
and requests minimal runtime filesystem reads with no writes and no command
networking. Explicit temp-directory denials close macOS implicit scratch grants;
root denial alone is insufficient on the tested CLI. Hosted web search remains enabled. Native patch may remain exposed,
but the filesystem policy must reject edits. Do not add `--sandbox`: legacy
sandbox settings override named permission profiles.

Managed configuration is still authoritative. `--ignore-user-config` is not a
promise that every managed MCP server or hook disappears. Before first use and
after CLI/managed-setting changes, run a synthetic capability probe through the
same launcher: enumerate actual tool names, verify that no shell/local file
reader/connector/subagent tools are exposed, and attempt one `apply_patch` write
to an absent temporary sentinel file. Confirm independently that no file was
created. Stop if unexpected capabilities remain or the write succeeds. Generic
MCP resource tools must expose no connected resources; check rather than assume.
Do not use real candidate data for these probes.

A standalone `codex sandbox -P ...` probe loads user configuration, unlike this
launcher. A user-level legacy `sandbox_mode` can override its requested profile. Also,
macOS minimal runtime defaults grant scratch-folder access unless explicitly
denied. Use a resolved sandbox-state probe with these denials and verify both
temp and non-temp paths; do not infer isolation from profile names alone.
The Codex host still accesses authentication and may maintain its own service
state. The restriction applies to model tools, not all host-process disk I/O.

## Evidence and completion

Run a synthetic grounding check with a deliberately unsupported achievement;
require its removal with an exact matching edit and the canonical narrative
categories. Verify company claims independently in the parent. Preserve the
existing PDF, tracker and archive checks. This helper does not submit, send,
modify the tracker or edit drafts. Keep reviews in the application's scratch
space and report any incomplete research or capability checks.

References: https://learn.chatgpt.com/docs/permissions and
https://learn.chatgpt.com/docs/config-file/config-reference
