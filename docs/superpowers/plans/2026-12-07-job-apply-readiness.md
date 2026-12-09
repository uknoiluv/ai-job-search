# Job Apply Readiness Implementation Plan

Goal: establish a tested reviewer path and PDF toolchain for the existing adapter.
Spec: ../specs/2026-12-07-job-apply-readiness.md
Architecture: small skill-local CLI launcher; shared canonical workflows.
Tech: Python 3.10+, Codex CLI, TinyTeX, Poppler.

- [x] Test a launcher that passes literal packet text over stdin, selects the
  restricted profile, excludes inherited user configuration and rules, uses a
  temporary working directory, and propagates failures without saving a review.
- [x] Implement the launcher and document packet assembly and research fallback.
- [x] Probe filesystem restrictions and run an independent synthetic review.
- [x] Compile and inspect stock example copies with installed PDF tools.
- [x] Run targeted tests, lint and security guards; review the diff.

Constraints: no permission relaxation, no submissions, no profile/tracker edits.
Review focus: stdin injection, stale output after failure, inherited capabilities,
CLI compatibility, missing compiler/font packages.

Status: implemented and reviewed. Poppler and user-local TinyTeX installed;
stock CV and cover letter compile to two/one pages, pass text extraction and
page-count checks, and all three rendered pages were visually inspected.
Launcher synthetic review identified fabricated management/savings claims and
ignored an injected posting instruction. A second run researched an official
PSF source. Capability inventory: patch, clock, generic MCP resource tools and
web only; zero MCP resources/templates. Live patch probe was denied and no
sentinel was created. Initial direct sandbox probes revealed implicit macOS scratch access. Explicit
denials for temp roots fixed it: the resolved-policy probe denied reads of both
the temp sentinel and repository README, and denied a new temp-file write. A
regression test failed before adding these denials to the launcher and passed
afterward. The reviewer also has no local-reader or shell tool. Managed config
changes require reprobe. Policy source: Codex rust-v0.174.0 seatbelt_scratch.rs.

Validation: 228 focused tests including timeout and scratch-policy regression
checks; skill lint, security guards and diff whitespace checks. Live grounding
and company-research checks used synthetic data only.
Independent code review found no blocking defects; updated stale Agent mapping
and added explicit filesystem-policy assertions. No candidate profile, tracker
or production application files were changed. No full personal application run
is claimed; profile setup remains necessary.
