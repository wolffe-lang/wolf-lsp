# Compatibility — which `wolf` each client works with

> **NO CLIENT HERE HAS BEEN PUBLISHED.** The VS Code publisher identity is
> unregistered and the nvim mirror does not exist, so every distribution
> channel in this repository is built, dry-run proven and switched off. The
> steps that would cross a network are human-gated and listed in
> [`DISTRIBUTION.md`](DISTRIBUTION.md). The table below describes what a client
> *would* declare at its first release, and nobody has installed any of it from
> anywhere.
>
> `wolf-lang` is no longer the missing half. That sentence read "and
> `wolf-lang` has no tagged release" through le04; the claim was retired in
> le05 and the consequence measured in le06. Measured 2026-09-14: `v0.2.14` is
> Latest with four tier-1 archives, and this repository's CI acquires one — the
> `server-lane` job resolved a binary and reported `doctor` READY for the first
> time on 2026-09-02. This repository pins `v0.2.14` (`vendor/upstream/PIN`,
> tl07); Latest and the pin are allowed to differ and today they coincide.

Editor tooling drifts out of compatibility with its server. This file,
`clients/*/compat.json` and the runtime check in the two clients that can carry
one are what reports the drift.

## The claim, and its exact width

Client versions are the client's own; they do not track wolf's (ls07
non-target: no version-lockstep). Each client declares a range of `wolf` it
works with, and one sentence governs the range:

> `max_tested` may only name a wolf version this repository has actually run
> the conformance suite against.

The rule is enforced. `cargo xtask compat-check` derives the *earned set* from
`vendor/upstream/PIN` and fails if any client declares a `max_tested` outside
it. It runs in `cargo xtask ci`, on every push, so a range that outruns its
evidence turns the build red as soon as somebody edits the file.

Today the earned set has one member. wolf-lang does publish releases:
measured 2026-09-08, `v0.2.6` is Latest with four tier-1 archives. (This
paragraph read "as of 2026-09-02 `v0.2.2` is Latest with three tier-1
archives", which was true for the ten hours v0.2.2 held Latest that day and
false by 17:09Z, when v0.2.3 took it with four.) The set is one member
because this repository pins one commit, `wolf --version` at that commit prints
one string, and every transcript under `transcripts/` was recorded against it.
The schema supports ranges; the data claims a point. Widening `max_tested` to a
version nobody has run turns the build red, and that was tested (see *The red
test*, below).

### The pin clause is as wide as the builder's clone (wolf-lang#199)

The declared range is compared against the *number* in `wolf --version`, so
this does not move a range. It does decide whether `lspconf doctor` accepts
your binary, and this is where a reader will look for it.

`vendor/upstream/PIN` records the string the pinned commit prints and `doctor`
refuses anything else. At `v0.2.1` that string ended `pin 75fd2d0b`, eight hex
digits. At `v0.2.2` it ends `pin 8cda3aa`, seven. The commits did not change
shape; the clause is `git rev-parse --short`'s AUTO abbreviation, and git sizes
that to the object count of the repository it runs in. The width therefore
comes from the builder's clone, suspected in le04 and measured in le05 on
the macOS development machine, where a clone of wolf-lang abbreviates `8cda3aa41…` to `8cda3aa` and
the binary built there prints `pin 8cda3aa` to match. The "2086-object clone"
this paragraph used to cite is not the number that decides it: le08 measured
the mechanism to a threshold — `git`'s AUTO abbreviation counts **packed**
objects only and steps from seven to eight hex digits at **16,384 (2^14)**
(three scratch repositories at 16,383 / 16,384 / 16,385 answer 7 / 8 / 8 under
git 2.50.1). Re-measured 2026-09-08, that clone holds **12,257 packed** objects
(plus 3,634 loose, which do not count) and still answers seven, while this
repository's own `upstream/` submodule holds 23,626 packed and answers
`6ade878c`, eight. The packed count, not the clone's total, is the test; see
`vendor/upstream/PIN`, which carries the full le08 derivation.

If you *acquire* the published artifact for the pin, this never bites: one
build, one string, and `doctor` is green. If you BUILD your own `wolf` from a
full clone of wolf-lang, the same commit will stamp `pin 8cda3aa4` and `doctor`
will refuse it, by its own rule, against a binary that is in fact the right
one. Loosening `doctor` is the wrong remedy: a pin that accepts a prefix
accepts a stale binary too, and a stale binary is what the mechanism exists to
catch. The remedy is upstream, filed as wolf-lang#199. D57's version clause
should not depend on how much of the history the builder happened to fetch.

## Pre-1.0 posture, stated plainly

Until wolf v1 the range below is a pin range. It is not a stability promise.
Breakage between compiler campaigns is *expected*: `wolf lsp` is being built at
the same time as these clients, and a campaign that changes a diagnostic code, a
capability, or a position-encoding preference can move the wire under a client
that did nothing wrong.

That is also why no client refuses to run out of range. An out-of-range server
usually mostly works, and blocking a user's editor is worse than warning them.

## The table

<!-- compat-table-begin — GENERATED by `cargo xtask compat-generate` -->

| client | version | artifact | wolf min | wolf max_tested | pin | verified | warning surface |
|---|---|---|---|---|---|---|---|
| [wolf-mode.el](../clients/emacs/README.md) | 0.0.1 | elisp file — clients/emacs/wolf-mode.el, also quoted verbatim in its README | 0.2.42 | 0.2.42 | `95e4053` | 2026-12-01 (the macOS development machine (darwin arm64), acquired v0.2.42 archive and bundled std; replay and onetruth evidence in docs/PIN-0242.md; no new editor capture) | none — the mode is a copy-pasteable snippet, and a snippet that phones a version check is a snippet nobody pastes |
| [helix config fragment](../clients/helix/README.md) | 0.0.1 | TOML fragment — clients/helix/languages.toml, copied into the user's config | 0.2.42 | 0.2.42 | `95e4053` | 2026-12-01 (the macOS development machine (darwin arm64), acquired v0.2.42 archive and bundled std; replay and onetruth evidence in docs/PIN-0242.md; no new editor capture) | none — a TOML fragment cannot run code; docs/COMPAT.md is the whole statement |
| [wolf.nvim](../clients/nvim/README.md) | 0.0.1 | plugin tree — clients/nvim/, published as the generated wolf.nvim mirror | 0.2.42 | 0.2.42 | `95e4053` | 2026-12-01 (the macOS development machine (darwin arm64), acquired v0.2.42 archive and bundled std; replay and onetruth evidence in docs/PIN-0242.md; no new editor capture) | :checkhealth wolf |
| [wolf (VS Code extension)](../clients/vscode/README.md) | 0.0.1 | vsix — clients/vscode/, packaged by @vscode/vsce | 0.2.42 | 0.2.42 | `95e4053` | 2026-12-01 (the macOS development machine (darwin arm64), acquired v0.2.42 archive and bundled std; replay and onetruth evidence in docs/PIN-0242.md; no new editor capture) | one notification at activation, plus `Wolf: Show Version` |
| [zed_wolf](../clients/zed/README.md) | 0.0.1 | wasm32-wasip2 component + manifest — clients/zed/ | 0.2.42 | 0.2.42 | `95e4053` | 2026-12-01 (the macOS development machine (darwin arm64), acquired v0.2.42 archive and bundled std; replay and onetruth evidence in docs/PIN-0242.md; no new editor capture) | none — the extension's wasm entry point is `language_server_command`, which Zed calls before any place a notification could be raised |

**`wolf-mode.el` caveat.** At 0.2.42, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0242.md). At 0.2.41, the smoke was re-captured on the macOS development machine (GNU Emacs 31.1, eglot 1.24.31): one of its records moved, errors.lu's open publish, which 0.2.41 diagnoses (docs/PIN-0241.md); every other record is as captured before. At 0.2.36, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0236.md). At 0.2.35, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0235.md). Prior-pin evidence at 0.2.34: THE CAPTURED SMOKE WAS DRIVEN ON LINUX AT 72de141 AND REPLAYS AT THIS PIN. transcripts/emacs/smoke.jsonl was captured at 72de141 on the CachyOS host (linux x86-64) by tl26 and restamped at 85dab5d by tl27 and at 9da7bdc by tl31, each time after its captured traffic replayed record for record against that release; it was not re-captured at 0.2.33 or 0.2.34, so this client's own traffic is a 0.2.32-era capture answered by the 0.2.34 server. Every earlier capture was darwin arm64, and this client's real traffic on macOS is not measured. A real session's traffic is one host's measurement; the server answering it on three OSes is CI's replay.

**`helix config fragment` caveat.** At 0.2.42, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0242.md). At 0.2.41, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0241.md). At 0.2.36, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0236.md). At 0.2.35, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0235.md). Prior-pin evidence at 0.2.34: THE CAPTURED SMOKE WAS DRIVEN ON LINUX AT 72de141 AND REPLAYS AT THIS PIN. transcripts/helix/smoke.jsonl was captured at 72de141 on the CachyOS host (linux x86-64) by tl26 and restamped at 85dab5d by tl27 and at 9da7bdc by tl31, each time after its captured traffic replayed record for record against that release; it was not re-captured at 0.2.33 or 0.2.34, so this client's own traffic is a 0.2.32-era capture answered by the 0.2.34 server. Every earlier capture was darwin arm64, and this client's real traffic on macOS is not measured. A real session's traffic is one host's measurement; the server answering it on three OSes is CI's replay.

**`wolf.nvim` caveat.** At 0.2.42, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0242.md). At 0.2.41, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0241.md). At 0.2.36, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0236.md). At 0.2.35, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0235.md). Prior-pin evidence at 0.2.34: THE CAPTURED SMOKE WAS DRIVEN ON LINUX AT 72de141 AND REPLAYS AT THIS PIN. transcripts/nvim/smoke.jsonl was captured at 72de141 on the CachyOS host (linux x86-64) by tl26 and restamped at 85dab5d by tl27 and at 9da7bdc by tl31, each time after its captured traffic replayed record for record against that release; it was not re-captured at 0.2.33 or 0.2.34, so this client's own traffic is a 0.2.32-era capture answered by the 0.2.34 server. Every earlier capture was darwin arm64, and this client's real traffic on macOS is not measured. A real session's traffic is one host's measurement; the server answering it on three OSes is CI's replay.

**`wolf (VS Code extension)` caveat.** At 0.2.42, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0242.md). At 0.2.41, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0241.md). At 0.2.36, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0236.md). At 0.2.35, the existing captured smoke was replayed and header-restamped, not re-captured (docs/PIN-0235.md). Prior-pin evidence at 0.2.34: THE CAPTURED SMOKE WAS DRIVEN ON LINUX AT 72de141 AND REPLAYS AT THIS PIN. transcripts/vscode/smoke.jsonl was captured at 72de141 on the CachyOS host (linux x86-64) by tl26 and restamped at 85dab5d by tl27 and at 9da7bdc by tl31, each time after its captured traffic replayed record for record against that release; it was not re-captured at 0.2.33 or 0.2.34, so this client's own traffic is a 0.2.32-era capture answered by the 0.2.34 server. Every earlier capture was darwin arm64, and this client's real traffic on macOS is not measured. A real session's traffic is one host's measurement; the server answering it on three OSes is CI's replay.

**`zed_wolf` caveat.** NO SESSION HAS EVER BEEN RECORDED. Zed has never been run against this extension by CI or by hand (docs/MATRIX.md). Its row inherits the range from the pin the other clients' scripted suites were verified at; a Zed session did not earn it — profiles/zed.json and transcripts/zed/smoke.jsonl are still owed. Read the row as 'the wasm builds and the config is statically consistent at this pin', which is the whole T2 claim. (tl11 briefly wrote the six-smokes caveat here by bulk edit and caught it: there is no transcripts/zed/smoke.jsonl to be stale, and a row claiming a capture that does not exist is worse than the gap it papers over.)
<!-- compat-table-end -->

Regenerate with `cargo xtask compat-generate`; `cargo xtask compat-check` fails
on a hand edit, for the same reason `pin.lua` and `pin.ts` are generated.

## The schema

`clients/<client>/compat.json`, validated by `cargo xtask compat-check`:

| key | meaning |
|---|---|
| `client` | the artifact's own name, as a user would see it |
| `client_version` | this client's version — cross-checked against `package.json` / `extension.toml` / `Cargo.toml` where one exists |
| `artifact` | what actually ships, and from where |
| `wolf.min` | the oldest wolf this client claims to work with |
| `wolf.max_tested` | the newest wolf the suite has been run against. **Earned only** |
| `wolf.pin` | the commit `vendor/upstream/PIN` names; must agree |
| `wolf.pin_version_string` | the exact `wolf --version` output at that commit |
| `verified.date` | ISO date of the run that earned `max_tested` |
| `verified.host` | where it ran — a single-host run is not a D35 three-OS claim |
| `verified.evidence` | transcripts, profiles and suites; repo-relative paths are checked for existence |
| `verified.caveat` | optional, and used where the row is weaker than it looks (Zed) |
| `warning_surface` | where the runtime mismatch message appears, or why there is none |

### Which clients have one, and which deliberately do not

`fackr`, `facsimile` and `jetbrains` carry no `compat.json`, and
`compat-check` fails if one appears. The reason is structural: a compatibility
range describes a *release*, and none of the three is a release this repository
cuts. fackr's and facsimile's deliverable is a patch series applied to somebody
else's editor, so the range statement travels with the patch, into their
repository, under their version scheme. `jetbrains/` is a page of prose with no
artefact at all.

## The runtime check

Each client that can run code compares `wolf --version` against its declared
range at startup and, on a mismatch, emits one actionable message naming both
versions and what to do. No modal, no repetition, no auto-update,
no refusal to run.

| client | surface | behaviour |
|---|---|---|
| Neovim | `:checkhealth wolf` | a `warn` naming both versions, the range, and the fix ladder. `plugin_spec.lua` drives it against a stand-in binary written at runtime, so the message is asserted rather than assumed |
| VS Code | one notification at activation + `Wolf: Show Version` | fires at most once per session (module-level latch), non-modal, two buttons: the install page and the output channel. The server starts either way |
| Helix | none | a TOML fragment cannot run code. This file is the whole statement |
| Emacs | none | `wolf-mode.el` is a copy-pasteable snippet, and a snippet that phones a version check is a snippet nobody pastes |
| Zed | none | the extension's only wasm entry point is `language_server_command`, which Zed calls before there is anywhere to raise a notification |
| fackr / facsimile | their own log surfaces | **owed to the patch series, not shipped here.** Both patch sets predate this file and neither carries a version comparison; adding one is a change to somebody else's editor and belongs in a follow-up PR to each. Recorded in [`UPSTREAM.md`](UPSTREAM.md) |

The two implemented checks share one shape: parse the leading
`MAJOR.MINOR.PATCH` out of `wolf --version`, compare numerically against
`[min, max_tested]`, and say which side of the range the binary is on.
Numerically matters, because `0.10.0 < 0.9.0` as strings; a unit test in
`xtask/src/compat.rs` pins the ordering.

## The red test

ls07's acceptance asks for the refusal to be *exercised*. Here is the run:

```
$ # clients/vscode/compat.json, max_tested 0.0.1 -> 0.1.0
$ cargo xtask compat-check
compat-check: clients/vscode/compat.json: `wolf.max_tested` is "0.1.0", which the suite
has never been run against. Earned versions today: 0.0.1. …
compat-check: 1 problem(s)
$ # reverted; green again
```

The same command is red for a `pin` that disagrees with `vendor/upstream/PIN`,
for a `client_version` that disagrees with `package.json`, for an empty range,
for a `verified.evidence` entry naming a file that does not exist, and for a
hand edit to either generated artifact.

## Rename's refusal set (s133)

`textDocument/rename` (and `prepareRename` before it) never produces a partial
edit. It answers the whole edit (every use in every file of the package the
entry reaches, the declaration, the `use`-site path segment) or it refuses,
as a `ResponseError` with code `-32803` (`RequestFailed`) whose message names
the token and the reason. A client shows the message; nothing was changed.
Every `transcripts/navigation/rename-<client>.jsonl` pins the set:

| cursor on | refused as |
|---|---|
| a keyword (`fn`, `let`, …; `self` and `Self` included) | `` `fn` is a keyword and cannot be renamed `` |
| a builtin type (`int`, `str`, `List`, …) | `` `int` is a builtin type `` |
| a prelude name (`print`, `assert`, …; D31) | `` `print` is a prelude name (D31): it has no declaration in this package `` |
| a std stub item or module (`use std.…`) | `` `x` is a std item: it lives outside this package (cross-package rename is refused) `` |
| a C symbol (`import c`; `c.malloc`) | `` `malloc` is a C symbol (`import c`): it lives outside this package `` |
| a module name (`use geometry`, `geometry.area`) | `` `geometry` names the module `geometry` — a directory (D32: directory = module), not a token; rename the directory `` |
| anything else (a literal, punctuation, whitespace) | `null` — nothing to rename, not an error |

And for the new name: a keyword (`` `let` is a keyword and cannot be a name ``)
or anything that does not lex as one identifier (`` `9x` is not an identifier
``). No conflict check is made against names already in scope. The compiler's
next diagnostics (E0302 duplicate definition, W0305 shadowing) are the
authority; the server does not carry a second checker.

The `//!` header is never an edit site. The D59 module-formation marker
(`//! member: true` / `//! member: false`) has no identifier in it, since
`member:` is a boolean, so renaming a `pub` member of a `member: true` file
changes the item's name token and its uses and leaves every `//!` line
untouched. Doc links in `///` prose are not rewritten either (a rename is a
binding-table edit; prose is not in the table).

The reachable set is the package around the entry. wolf's v0 model is
single-entry (D32): asked from `main.lu`, a rename reaches the sibling module
it imports; asked from a `member: true` sibling opened on its own, the set is
that module alone, because the entry that imports it is not in its package. A
workspace-root model is s57's.
