# Editor support matrix

This file exists to prevent one specific failure: a README listing eight
editors of which two have ever been run. Every row below gives the tier it is
verified at, the evidence for that tier, and (for T1 and T2) the CI job that
re-checks the evidence on every push. A row that claims a verification it does
not have is a bug in this file.

**Last reviewed against wolf pin `0c12ede`, 2026-12-06** (the pin at 0.2.45).
The published tag `v0.2.45` peels to
`0c12edec295d7ec32091555382123ee3e65d1004`. The acquired Darwin arm64
archive's SHA256 is
`6e6525a462715b55c535ecc92477254ee76aa270643c49742ba23c9005a25c0d`,
checked independently with shasum and openssl against the release API.
`wolf --version` prints `wolf 0.2.45 (wolfgang, pin 0c12ede)`.

All 80 transcripts replay: 74 scripted sessions were re-recorded, and the six
retained editor smokes replayed exactly before their pin headers were restamped.
Every transcript body is unchanged. This is conformance replay on darwin arm64,
not a fresh editor capture or a new measurement on another operating system.
The declared compatibility point is now 0.2.45; editor capture histories below
remain their original measurements. Imported-module navigation regressions are
covered separately in `tests/member_navigation.rs`. See `CHANGELOG.md`.

The previous review is retained below.

**Last reviewed against wolf pin `95e4053`, 2026-12-01** (the pin at 0.2.42).
That is the wolf-lang release tag `v0.2.42`, one release past `0261597`. The
pinned version string is the bare `wolf 0.2.42 (wolfgang, pin 95e4053)` and
`lspconf doctor` reports READY against the **acquired release artifact**: the
aarch64-apple-darwin archive of release 462649415, sha256 `0ff7cdd7…`, on the
macOS development machine, whose `wolf --version` printed the `PIN` string (and
`paired with lupin 0.1.63 (reference interpreter), pin 5f1f1c9…`). The four
host archives and the musl runtime were downloaded and hashed twice, equal to
the release API, and the linux x64 and darwin arm64 archives member by member.
`PIN` records the peeled `v0.2.42^{commit}`,
`95e4053fc4cb818e18454057bc5557f75d5571c3`. Full record: `docs/PIN-0242.md`.

**ALL 80 REPLAY AT THIS PIN**: the 74 scripted transcripts re-recorded and the
six captured smokes replayed and restamped. None was re-captured.

- **All 74 re-recorded files moved by their header alone.** 0 `s2c` and 0
  `c2s` lines changed. The server's crates (`crates/wolf_query`,
  `crates/wolf_lsp`) are the same trees at both tags, and the seventeen samples
  the same blobs.
- **No smoke was re-captured**: each of the six, with only its header's
  `wolf_pin` swapped, replayed record for record against the 0.2.42 server
  (emacs 10, fackr 9, facsimile 7, helix 9, nvim 15, vscode 30 records).
- `onetruth`: 17 samples × 9 profiles, 0 known divergences, zero unfiled.
- **The declared range MOVED, it did not widen**: `min` and `max_tested` are
  both `0.2.42`.
- **No type name joined**: the one new prelude name, `os_hostname`, is a
  function (`type-names: 18 painted, 10 unpainted, 27 prelude-list
  candidates`). The grammar does not move, so neither does the TextMate grammar.
- **The editors' grammar pin does not move: still `936a96f`.**

The stamp at `0261597` that follows is kept as written.

**Last reviewed against wolf pin `0261597`, 2026-11-26** (the pin at 0.2.41).
That is the wolf-lang release tag `v0.2.41`; the five releases since `5adf3d9`
are crossed in one move. The pinned version string is the bare `wolf 0.2.41
(wolfgang, pin 0261597)` and `lspconf doctor` reports READY against the
**acquired release artifact**: the aarch64-apple-darwin archive of release
458496472, sha256 `979dbb22…`, on the macOS development machine, whose `wolf
--version` printed the `PIN` string (and `paired with lupin 0.1.63 (reference
interpreter), pin 5f1f1c9…`). The four host archives and the musl runtime were
downloaded and hashed twice, equal to the release API, and the linux x64 and
darwin arm64 archives member by member. `PIN` records the peeled
`v0.2.41^{commit}`, `0261597230b46f17f7a894c5558452c19fa31b96`. Full record:
`docs/PIN-0241.md`.

**ALL 80 REPLAY AT THIS PIN**: the 74 scripted transcripts re-recorded, five
captured smokes replayed and restamped, the emacs smoke re-captured. `lspconf
--require-server replay`: 80 transcripts, 80 ok, exit 0.

- **72 of the 74 re-recorded files moved by their header alone;
  `requests/document-symbol` and `requests/hover-nothing-there` moved in one
  `s2c` record each**, `errors.lu`'s open `publishDiagnostics`: `[]` at 0.2.36;
  at 0.2.41 two E0301 ("nothing defines `acquire`", "nothing defines
  `release`") and one E0808 (`io.Error(_)` binds a value `io.Error` does not
  carry). 0.2.41 makes that change on purpose (wolf-lang#1083): a provisional
  prelude stand-in that nothing defines is E0301, and its release note names
  `errors.lu` as the one corpus file that moves. The file now reaches typecheck,
  where the older E0808 rule fires too. 0 `c2s` lines changed. The server's crates
  (`crates/wolf_query`, `crates/wolf_lsp`) moved across these five releases;
  this record is the only answer the library shows moving.
- **The emacs smoke was re-captured, the other five were not**: each of the
  five, with only its header's `wolf_pin` swapped, replayed record for record
  against the 0.2.41 server (fackr 9, facsimile 7, helix 9, nvim 15, vscode 30
  records). The emacs smoke's record 20, the same `errors.lu` publish, moved,
  so it was re-captured by `clients/emacs/README.md`'s recipe on the macOS
  development machine, with GNU Emacs 31.1 and eglot 1.24.31, the versions of
  its previous capture. The suite passed 1/1 while recording, and only the
  header and that record moved. Of three runs the second and third are
  byte-identical; the first ordered two independent notifications
  (`workspace/didChangeConfiguration` and `hello.lu`'s first publish) the other
  way round.
- `onetruth`: 17 samples × 9 profiles, 0 known divergences, zero unfiled.
- **The declared range MOVED, it did not widen**: `min` and `max_tested` are
  both `0.2.41`.
- **No type name joined**: the 34 new prelude names are all functions
  (`type-names: 18 painted, 10 unpainted, 27 prelude-list candidates`). The
  EBNF's one new terminal, `';'`, the binding header's terminator, is listed
  with the punctuation, so the TextMate grammar does not move and `;` keeps its
  look.
- **The editors' grammar pin does not move: still `936a96f`.** Whether that
  tree-sitter-wolf commit parses the binding header (`if let x = e; cond`) is
  tree-sitter-wolf's question; helix and zed follow it when their `rev` and
  `commit` move.

The stamp at `5adf3d9` that follows is kept as written.

**Last reviewed against wolf pin `5adf3d9`, 2026-10-31** (tl34, the pin at
0.2.36). That is the wolf-lang release tag `v0.2.36`; the 0.2.35 pin between
(tl33, `cf0c13d`) did not restamp this file, and its record is
`docs/PIN-0235.md`. The pinned version string is the bare `wolf 0.2.36
(wolfgang, pin 5adf3d9)` and `lspconf doctor` reports READY against the
**acquired release artifact**: the x86_64-unknown-linux-gnu archive of release
427033151, sha256 `d383c74c…`, on the NixOS host, whose `wolf --version` printed the
`PIN` string (and `paired with lupin 0.1.58 (reference interpreter), pin
a5378e3`). The darwin arm64 archive (`b79d5584…`) was acquired and hashed
member by member too; every digest was read twice and matches the release API
and `sprints/release/r41-evidence.md`. `PIN` records the peeled
`v0.2.36^{commit}`, `5adf3d91f75b3545ff8d38e5b6693b0b9f367a05`. Full record:
`docs/PIN-0236.md`.

**ALL 80 REPLAY AT THIS PIN**: the 73 scripted transcripts re-recorded, one
new (`requests/hover-argv`), the six captured smokes replayed and restamped,
not re-captured. `lspconf --require-server replay`: 80 transcripts, 80 ok,
exit 0.

- **72 of the 73 re-recorded files moved by their header alone; `std/reach`
  moved in one `s2c` record**, its `definition` answer, from line 576 to 565
  of the std's `list/list.lu`: the bundled std moved `2386522e` → `78b9d3c`
  and sc72 rewrote that module's doc above `pub fn any`, whose signature did
  not move. 0 `c2s` lines changed. The server's crates did not move across
  0.2.36 and the sixteen old samples are blob-identical.
- **`requests/hover-argv` is new**, on the new sample `os/arg0.lu`: hover on
  `env_arg0` and `env_args_bytes` answers `str` and `List[List[byte]]` over
  each call, signature help inside both empty argument lists `null`, and
  completion partway through either name offers neither (the prelude is
  absent from completion, as `requests/completion-s137` measured). Against
  the 0.2.35 server the same script diagnoses both names E0301.
- **The variadics have no transcript**: `VaList` is E0826 off x86-64 Linux,
  at the type's name itself, so a document naming it diagnoses differently on
  the three OSes the replay runs on. Their hover, signature help and
  completion are measured in `docs/PIN-0236.md`.
- **The six smokes were not re-captured, because no record moved**: each,
  with only its header's `wolf_pin` swapped, replayed against the 0.2.36
  server (emacs 10, fackr 9, facsimile 7, helix 9, nvim 15, vscode 30
  records), so each moved by that value alone; `recorded` stays 2026-10-19.
- `onetruth`: 17 samples × 9 profiles, 0 known divergences, zero unfiled.
- **The declared range MOVED, it did not widen**: `min` and `max_tested` are
  both `0.2.36`.
- **One type name joined, classified**: `VaList`, unpainted with its reason
  (`type-names: 18 painted, 10 unpainted, 27 prelude-list candidates`). The
  EBNF's one new terminal, `'...'`, joined the TextMate operator inventory.
- **The editors' grammar pin does not move: still `936a96f`.** tree-sitter-wolf's
  tl34 branch teaches the grammar the variadic tail; helix and zed get it when
  their `rev`/`commit` move to the merged sha.

The tl31 stamp that follows is kept as written.

**Last reviewed against wolf pin `9da7bdc`, 2026-10-21** (tl31, the pin at
0.2.34). That is the wolf-lang release tag `v0.2.34`, the next release after
the `v0.2.33` this file was last stamped at, so the pinned version string is
the bare `wolf 0.2.34 (wolfgang, pin 9da7bdc)` and `lspconf doctor` reports
READY. The binary it reports is the **acquired release artifact**: the
x86_64-unknown-linux-gnu archive of release 419552903, sha256 88a9dd3d…,
whose `wolf --version` printed the `PIN` string directly (and `paired with
lupin 0.1.55 (reference interpreter), pin 294d626` on its second line). The
darwin arm64 archive (sha256 29c8331f…) was acquired and hashed member by
member (eleven members each outside `std/`, by name, `vendor/upstream/PIN`),
and both digests matched the release API's own, each read twice; never a
local build, never wolf-lang's trunk. `PIN` records the peeled
`v0.2.34^{commit}`, `9da7bdcf2aea9adf48df6570bedc58e16e9ef853`. Full record:
`docs/PIN-0234.md`.

**ALL 79 REPLAY AT THIS PIN; THE SCRIPTED HALF WAS RE-RECORDED, THE CAPTURED
HALF WAS REPLAYED AND RESTAMPED, NOT RE-CAPTURED**, as at tl27. `lspconf
--require-server replay`: **79 transcripts, 79 ok, 0 mismatched, nothing
skipped, exit 0**.

- **The 73 scripted transcripts were re-recorded: `73 files changed, 73
  insertions(+), 73 deletions(-)`, every hunk `@@ -1 +1 @@`.** Classified by
  the `dir` field: 146 changed lines, all headers, **0 `s2c`, 0 `c2s`** —
  `std/reach` and `std/no-std` included, though the std beside the binary
  moved from wolf-std `cceda63` to `e036bec` (`list/list.lu`, the one std file
  they reach, is the same blob at both). The sixteen samples are
  blob-identical across `85dab5d7..9da7bdcf`, and neither the server's crates
  nor the front end moved. `onetruth`: 16 samples × 9 profiles, 0 known
  divergences, zero unfiled.
- **The six captured smokes were NOT re-captured, because no record moved.**
  At the bump `replay` skipped them by name (pin `85dab5d`). Each was copied
  to scratch with only its header's `wolf_pin` swapped and replayed against
  the 0.2.34 server: all six matched, emacs 10, fackr 9, facsimile 7, helix 9,
  nvim 15, vscode 30 records, every teardown as recorded. The committed six
  then moved by **their header's `wolf_pin` alone** (`85dab5d7` →
  `9da7bdcf`): `recorded` stays 2026-10-19, tl26's capture date, and every
  record is tl26's, byte for byte. So a smoke's client traffic below is
  tl26's capture at `72de141`, and its `wolf_pin` names the pin that traffic
  last replayed green at. The rows say so.
- **The declared range MOVED, it did not widen**: `min` and `max_tested` are
  both `0.2.34`.

**Two vendored data files moved; the EBNF did not.** `spec/anchors.json`
gained 8 keys (672 anchors, key sets diffed both ways, 0 dropped, 0
retargeted: `os.clock.ns`, `os.editor.calls.note`, `os.fs.realpath`,
`os.fs.sync`, `os.proc.fork`, `os.proc.fork.note`, `os.signal.wait.fds`,
`os.term.restore`); `spec/prelude.json` gained seven names (194), **every
one a `function`** (s247's `os_fork`; s248's `os_term_restore_at_exit`,
`os_signal_wait_fds`, `fs_sync`, `fs_sync_dir`, `fs_realpath`,
`os_clock_ns`), 0 removed, and one mark, `busy` (by `os_fork`). No type
name was added, so `type-names-check` was green at the bump with no
hand-list change: **26 prelude-list candidates, 18 painted, 9 unpainted**,
all classified against 0.2.34. Prelude functions do not highlight as
builtins (ruling #77), so the seven join no list, and no client paints a
mark. `grammar-drift`, `nvim-check` and `emacs-check` found every
EBNF-derived artifact current; only the two pin constants and the compat
rows were regenerated.

**The editors' grammar pin does not move in this lane: still `e738823`.**
tree-sitter-wolf's tl31 branch keeps its floor (1117 files at v0.2.34) and
changes its parser for tree-sitter-wolf#27 (the terminator newline lexed by
the external scanner, so a comment after a newline starts at its own `//`);
helix and zed get that when their `rev`/`commit` move to the merged sha, which
is not this lane's to pin before the merge.

The tl27 stamp that follows is kept as written.

**Last reviewed against wolf pin `85dab5d`, 2026-10-19** (tl27, the pin at
0.2.33). That is the wolf-lang release tag `v0.2.33`, the next release after
the `v0.2.32` this file was last stamped at, so the pinned version string is
the bare `wolf 0.2.33 (wolfgang, pin 85dab5d)` and `lspconf doctor` reports
READY. The binary it reports is the **acquired release artifact**: the
x86_64-unknown-linux-gnu archive of release 417610226, sha256 4f955e8d…,
whose `wolf --version` printed the `PIN` string directly (and `paired with
lupin 0.1.54 (reference interpreter), pin 294d626` on its second line). The
darwin arm64 archive (sha256 9152dbd1…) was acquired and hashed member by
member (eleven members each outside `std/`, by name, `vendor/upstream/PIN`),
and both digests matched the release API's own, each read twice; never a
local build, never wolf-lang's trunk. `PIN` records the peeled
`v0.2.33^{commit}`, `85dab5d7e597680d6fd7034f1d7ed2acb9a92f97`. Full record:
`docs/PIN-0233.md`.

**ALL 79 REPLAY AT THIS PIN; THE SCRIPTED HALF WAS RE-RECORDED, THE CAPTURED
HALF WAS REPLAYED AND RESTAMPED, NOT RE-CAPTURED.** `lspconf
--require-server replay`: **79 transcripts, 79 ok, 0 mismatched, nothing
skipped, exit 0**.

- **The 73 scripted transcripts were re-recorded: `73 files changed, 73
  insertions(+), 73 deletions(-)`, every hunk `@@ -1 +1 @@`.** Classified by
  the `dir` field: 146 changed lines, all headers, **0 `s2c`, 0 `c2s`** —
  `std/reach` and `std/no-std` included, though the std beside the binary
  moved from wolf-std `d37c911` to `cceda63` (`list/list.lu`, the one std file
  they reach, is the same blob at both). The sixteen samples are
  blob-identical across `72de141f..85dab5d7`, and neither the server's crates
  nor the front end moved. `onetruth`: 16 samples × 9 profiles, 0 known
  divergences, zero unfiled.
- **The six captured smokes were NOT re-captured, because no record moved.**
  At the bump `replay` skipped them by name (`captured at 72de141, pin is
  85dab5d`). Each was copied to scratch with only its header's `wolf_pin`
  swapped and replayed against the 0.2.33 server: all six matched, emacs 10,
  fackr 9, facsimile 7, helix 9, nvim 15, vscode 30 records, every teardown as
  recorded. The committed six then moved by **their header's `wolf_pin`
  alone** (`72de141f` → `85dab5d7`): `recorded` stays 2026-10-19, tl26's
  capture date, and every record is tl26's, byte for byte. So a smoke's
  client traffic below is tl26's capture at `72de141`, and its `wolf_pin`
  names the pin that traffic last replayed green at. The rows say so.
- **The declared range MOVED, it did not widen**: `min` and `max_tested` are
  both `0.2.33`.

**Two vendored data files moved; the EBNF did not.** `spec/anchors.json`
gained 3 keys (664 anchors, key sets diffed both ways, 0 dropped, 0
retargeted: `os.signal.disp.one`, `os.signal.exit`, `os.signal.gaps.note`);
`spec/prelude.json` gained five names (187), **every one a `function`**
(s246's `os_signal_ignore_one`, `os_signal_default_one`, `os_exit_signal`,
`os_wait_status_core`, `os_wait_poll_core`), 0 removed. No type name was
added, so `type-names-check` was green at the bump with no hand-list change:
**26 prelude-list candidates, 18 painted, 9 unpainted**, all classified
against 0.2.33. Prelude functions do not highlight as builtins (ruling #77),
so the five join no list. `grammar-drift`, `nvim-check` and `emacs-check`
found every EBNF-derived artifact current; only the two pin constants and the
compat rows were regenerated.

**The editors' grammar pin does not move: still `e738823`.** tree-sitter-wolf's
tl27 branch changes only its corpus floor (1117 files at v0.2.33), its
receiver comment and its record; helix and zed would get nothing from a new
rev.

The tl26 and tl25 stamps that follow are kept as written.

**The six captured smokes are at the pin too, since tl26 (2026-10-19), and
they were captured on linux**: all six driven on the CachyOS host (linux x86-64), the
first capture host that is not the macOS development machine (darwin arm64). `replay`: 79 of 79,
nothing skipped. What moved and why is *THE SIX CAPTURED SMOKES AT tl26*
below; the tl25 stamp that follows is kept as written.

**Last reviewed against wolf pin `72de141`, 2026-10-18** (tl25, the pin at
0.2.32). That is the wolf-lang release tag `v0.2.32`, **two** releases on
from the `v0.2.30` this file was last stamped at (v0.2.31 was never pinned
here), so the pinned version string is the bare `wolf 0.2.32 (wolfgang, pin
72de141)` and `lspconf doctor` reports READY. The binary it reports is the
**acquired release artifact**: the x86_64-unknown-linux-gnu archive of
release 416327027, sha256 4c37f9c5…, whose `wolf --version` printed the
`PIN` string directly (and `paired with lupin 0.1.54 (reference
interpreter), pin 294d626` on its second line). The darwin arm64 archive
(sha256 061ea7e5…) was acquired and hashed member by member (eleven members
each outside `std/`, by name, `vendor/upstream/PIN`), and both digests
matched the release API's own, each read twice; never a local build, never
wolf-lang's trunk. `PIN` records the peeled `v0.2.32^{commit}`,
`72de141f624662fdff522e8beba459fab7c5cf66`.

**THE SCRIPTED HALF IS AT THIS PIN AND NOTHING BUT THE HEADER MOVED; THE
CAPTURED HALF IS NOW TEN PINS BEHIND.** `lspconf --require-server replay`:
**79 transcripts, 73 replayed ok, 0 mismatched, SIX SKIPPED, exit 0**.

- **The 73 scripted transcripts were re-recorded: `73 files changed, 73
  insertions(+), 73 deletions(-)`, every hunk `@@ -1 +1 @@`.** Classified by
  the `dir` field: 146 changed lines, all headers, **0 `s2c`, 0 `c2s`** —
  `std/reach` and `std/no-std` included, though the std beside the binary
  moved from wolf-std `fd6bcdc` to `d37c911` at 0.2.31 (`list/list.lu`, the
  one std file they reach, is the same blob at both). The sixteen samples are
  blob-identical across `1b37f368..72de141f`, and neither the server's crates
  nor the front end moved. `onetruth`: 16 samples × 9 profiles, 0 known
  divergences, zero unfiled.
- **None of the six captured smokes is re-captured** — still `30731a6`
  (v0.2.14), now ten pins behind (v0.2.15, v0.2.16, v0.2.18, v0.2.19,
  v0.2.20, v0.2.25, v0.2.26, v0.2.29, v0.2.30, v0.2.32). wolf-lsp#26,
  unchanged: no host has all six editors (the macOS development machine lacks `code`; the CachyOS host
  lacks hx, emacs and fackr; the NixOS host lacks hx and emacs).
- **The declared range MOVED, it did not widen**: `min` and `max_tested` are
  both `0.2.32`.

**Two vendored data files moved; the EBNF did not.** Both moved at v0.2.31
and are the same blobs at v0.2.32. `spec/anchors.json` gained 13 keys (661
anchors, key sets diffed both ways, 0 dropped, 0 retargeted);
`spec/prelude.json` gained seven names (182), **every one a `function`**
(s241's `os_signal_send_group`, `os_signal_send_all`, `os_set_pgid`,
`os_signal_last`, `os_signal_realtime`, `os_signal_text`; s242's
`os_wait_poll`), and v0.2.32 added none. No type name was added, so
`type-names-check` was green at the bump with no hand-list change: **26
prelude-list candidates, 18 painted, 9 unpainted**, all classified against
0.2.32. Prelude functions do not highlight as builtins (ruling #77), so the
seven join no list. `grammar-drift`, `nvim-check` and `emacs-check` found
every EBNF-derived artifact current; only the two pin constants and the
compat rows were regenerated.

**The editors' grammar pin does not move: still `e738823`.** tree-sitter-wolf's
tl25 branch changes only its corpus floor (1116 files at v0.2.32) and its
record; helix and zed would get nothing from a new rev.

## THE SIX CAPTURED SMOKES AT tl26: ALL SIX, DRIVEN AGAIN AT `72de141f`, ON LINUX

**The captured half caught up (2026-10-19, wolf-lsp#26).** The stamp above
says the six smokes are ten pins behind; tl26 re-captured all six at the
pin, so `lspconf --require-server replay` is now **79 transcripts, 79 ok, 0
mismatched, nothing skipped, exit 0**. Full record: `docs/SMOKES-0232.md`.

**THE CAPTURE HOST MOVED.** Every capture before this one (le08, tl03, tl07)
was driven on the macOS development machine, **darwin arm64**. All six of these were driven on
**the CachyOS host, linux x86-64** (CachyOS, kernel 7.2.8), one host for all six,
against the acquired `wolf 0.2.32 (wolfgang, pin 72de141)` archive unpacked
as `.wolf-bin/`, each client's capture shim first on `PATH`, from a checkout
literally named `wolf-lsp` (wolf-lsp#18). Every count is protocol records.

Before any capture, the committed `30731a6` traffic was replayed at the new
pin with only its header's `wolf_pin` swapped (in scratch): all six matched
(10/9/7/9/15/26 records). So no field below moved because the server did.

| smoke | editor on the CachyOS host | records | what moved, and why |
|---|---|---|---|
| **emacs** | GNU Emacs 31.1 (`emacs-nox 31.1-2`), built-in eglot 1.24.31 | 23 | **header only** (`wolf_pin`, `recorded`). Three runs byte-identical, 1/1 while recording. |
| **fackr** | `cargo test lsp::smoke_wolf::wolf_lsp_corpus_session` in a clone from GitHub at `496c7e2` + `patches/wolf-integration.diff` (`git apply --check` exit 0), rustc 1.97.1 | 19 | **header only**. Three runs byte-identical. |
| **facsimile** | `fac` v0.35.0 built with `fpm` 0.13.0 from a clone at `a121ab3` (the packaged `/usr/bin/fac` 0.35.0-1 not used) | 15 | **header only**, rung for rung. One full run (see the trap below). |
| **helix** | helix 25.07.1, `hx --version` `25.07.1 (4746c276)` (package `helix 25.07.1-2.1`) | 19 | header, and **`clientInfo.version` `25.07.1 (a05c151b)` → `25.07.1 (4746c276)`: EDITOR BUILD.** `a05c151b` is helix's own `25.07.1` release commit; `4746c276` is no helix commit at all (the GitHub API answers 422), so it is the packager's build stamp on the same tag. `workspaceFolders[0].name` stays `wolf-lsp`. Three runs byte-identical. |
| **nvim** | NVIM v0.12.5 (`neovim 0.12.5-1.1`, `RelWithDebInfo`) | 32 | header, and **`initialize` `capabilities.workspace.didChangeWatchedFiles.dynamicRegistration` `true` → `false`: HOST.** Measured black-box: `vim.lsp.protocol.make_client_capabilities()` on the CachyOS host answers `false` with and without an `inotifywait` on `PATH` (a stub was put first to rule the watcher out), so this NVIM gates the capability on the platform, not on a tool. `clientInfo.version` did NOT move: the distribution build also stamps `0.12.5+v0.12.5`. Four runs byte-identical, the cold first one included; 7/7 while recording. `profiles/nvim.json` keeps `true`, which is what NVIM sends on macOS; the server reads neither value (it registers no file watchers). |
| **vscode** | VS Code 1.136.1 (`a44adf7f…`, x64), **no display**: `WOLF_VSCODE_EXECUTABLE` pointed at a two-line wrapper that execs `/usr/share/code/code --ozone-platform=headless "$@"` | 68 | header, **`clientInfo.version` `1.120.0` → `1.136.1`: EDITOR BUILD**, and the background rungs. 16/16 on three runs (70, 67, 68 records). Every test-driven rung has tl07's count (`didOpen` 2, `hover` 1, `formatting` 1, `publishDiagnostics` 2, `semanticTokens/full` 2, `/range` 1, `documentSymbol` 3, `inlayHint` 5, the lifecycle 1 each, the `E0002` quickfix `codeAction` answered with its one action). Moved, all client-timed: `$/setTrace` 1 → **5** (all `"off"`, on all three runs), `codeAction` 9 → 14/13/13 (the extra ones are lightbulb probes of `hello.lu` line 0, answered `[]`), and one `$/cancelRequest` (for id 4, after its answer) on two runs of three. Classified **editor build** (sixteen minor releases), with the caveat that one host cannot separate it from the host move: no VS Code 1.120.0 exists on the CachyOS host and the macOS development machine has none at all. The `initialize` capabilities are otherwise identical. The committed run is the third. |

**Nothing moved for the wolf pin but the header**, on all six; no
server→client record moved in any field. No moved field is a server change,
so there is no finding against the server. `replay` matches emacs 10, fackr
9, facsimile 7, helix 9, nvim 15, vscode 30 records.

### VS Code runs with no display, on linux

The CachyOS host has no X server and no `xvfb-run` (the package 404s on a stale
database; installing it waits on the maintainer). VS Code's Electron, launched
plain, logs `Missing X server or $DISPLAY` / `The platform failed to
initialize`. With **`--ozone-platform=headless`** it starts, and the
extension's own runner drives it to 16/16 with the capture shim on `PATH`
(`--version`, `--version`, `lsp --stdio`). `runTest.ts` has no hook for extra
launch arguments, so the flag rides a wrapper named by
`WOLF_VSCODE_EXECUTABLE`; nothing in the repository changed for it. Recipe in
`clients/vscode/README.md`.

### A fifth driver trap: facsimile writes its session into the nearest `.fac` workspace

`fac -w <dir> file` sets the LSP root, and it does NOT stop `fac` from
restoring and saving a whole editor session in the nearest enclosing
workspace. On the CachyOS host that is the maintainer's `$HOME`, whose
`~/.fac/workspace.json` holds eight tabs: the driven session opened with
those eight restored and `hello.lu` as a ninth, and `fac` wrote the ninth tab
(and `active_tab: 9`) back into the maintainer's file on exit. `HOME=` a
scratch directory moves `recents.json` and `state.json` but not
`workspace.json`; an empty `.fac/` in an ancestor of the checkout did not
redirect it either. No document the restored tabs name was modified (each
one's mtime predates the run). The first run under those conditions lost both
edit rungs and the hover (9 records); the second, keys unchanged, recorded
the full 15. A third was not driven, so as not to write the maintainer's
file a third time. Drive facsimile as a user with no `.fac/` above the
checkout, and read the workspace file's mtime before and after.

### fackr's series is fackr's trunk now

`patches/wolf-integration.diff` still applies at the recorded base `496c7e2`
(`git apply --check` exit 0, the capture's base, unchanged). At fackr trunk
`e9ed924` it does **not** apply forward (ten files refused) because it is
already there: `git apply --check -R` exits 0 at `e9ed924`, and `496c7e2`
with the series applied has **the same tree** as `e9ed924`
(`3f85d4cc…`, `git write-tree` against a scratch index), `src/lsp/smoke_wolf.rs`
byte for byte. `e9ed924` is the one commit after `496c7e2`: "wolf language
support: .lu filetype, wolf lsp server registration, …".

<details><summary>The previous stamp (tl24, 1b37f36)</summary>

**Last reviewed against wolf pin `1b37f36`, 2026-10-16** (tl24, the pin at
0.2.30). That is the wolf-lang release tag `v0.2.30`, **one** release on from
the `v0.2.29` this file was last stamped at, so the pinned version string is
the bare `wolf 0.2.30 (wolfgang, pin 1b37f36)` and `lspconf doctor` reports
READY. The binary it reports is the **acquired release artifact**: the
x86_64-unknown-linux-gnu archive of release 413582739, sha256 4e55b39e…, whose
`wolf --version` printed the `PIN` string directly (and `paired with lupin
0.1.53 (reference interpreter), pin 294d626` on its second line). The darwin
arm64 archive (sha256 f3257e74…) was acquired and hashed member by member
(eleven members each outside `std/`, by name, `vendor/upstream/PIN`), and
both digests matched the release API's own; never a local build, never
wolf-lang's trunk. `PIN` records the peeled `v0.2.30^{commit}`,
`1b37f368228db92eca505c8c4cd3c531ea60be48`.

**THE SCRIPTED HALF IS AT THIS PIN, NOTHING BUT THE HEADER MOVED, AND FOR THE
FIRST TIME TWO TRANSCRIPTS REACH THE STANDARD LIBRARY; THE CAPTURED HALF IS
NOW NINE PINS BEHIND.** `lspconf --require-server replay`: **79 transcripts,
73 replayed ok, 0 mismatched, SIX SKIPPED, exit 0**.

- **The 71 scripted transcripts were re-recorded: `71 files changed, 71
  insertions(+), 71 deletions(-)`, every hunk `@@ -1 +1 @@`.** Classified by
  the `dir` field: 142 changed lines, all headers, **0 `s2c`, 0 `c2s`**. The
  fifteen earlier samples are blob-identical across `6ffe7c60..1b37f368`, and
  neither the server's crates nor the front end moved.
- **`transcripts/std/` is new (wolf-lsp#42).** A sixteenth sample,
  `typecheck/method_home_no_std.lu`, calls `xs.any(…)` on a `List`, which
  resolves to `std.list`. `std/reach` runs the server as installed: no
  diagnostic, a hover naming `// std.list`, a definition at
  `file://$STD/list/list.lu` (the recorder and replay now elide the std root
  the spawned server loads, before `$REPO`, because CI's is
  `.wolf-bin/std`, inside the checkout), and `xs.` completing the module's
  functions. `std/no-std` runs a lone copy of the binary (`std none`): E0301,
  `null`, `null`, nothing. The harness clears the caller's `WOLF_STD` from
  every `wolf` it spawns. `onetruth`: 16 samples × 9 profiles, 0 known
  divergences, zero unfiled.
- **None of the six captured smokes is re-captured** — still `30731a6`
  (v0.2.14), now nine pins behind (v0.2.15, v0.2.16, v0.2.18, v0.2.19,
  v0.2.20, v0.2.25, v0.2.26, v0.2.29, v0.2.30). wolf-lsp#26, unchanged.
- **The declared range MOVED, it did not widen**: `min` and `max_tested` are
  both `0.2.30`.

**Two vendored data files moved; the EBNF did not.** `spec/anchors.json`
gained 8 keys (648 anchors, key sets diffed both ways, 0 dropped, 0
retargeted); `spec/prelude.json` gained eleven names (175), **every one a
`function`** (s234's three terminal calls, s236's eight ids and owners
calls). No type name was added, so `type-names-check` was green at the bump
with no hand-list change: **26 prelude-list candidates, 18 painted, 9
unpainted**, all classified against 0.2.30. Prelude functions do not
highlight as builtins (ruling #77), so the eleven join no list.
`grammar-drift`, `nvim-check` and `emacs-check` found every EBNF-derived
artifact current; only the two pin constants and the compat rows were
regenerated.

**The editors' grammar pin does not move: still `e738823`.** tree-sitter-wolf's
tl24 branch changes only its corpus floor (1103 files at v0.2.30) and its
record; helix and zed would get nothing from a new rev.

</details>

<details><summary>The previous stamp (tl20, 6ffe7c6)</summary>

**Last reviewed against wolf pin `6ffe7c6`, 2026-10-13** (tl20, the pin at
0.2.29). That is the wolf-lang release tag `v0.2.29`, **three** releases on
from the `v0.2.26` this file was last stamped at (v0.2.27 and v0.2.28 were
never pinned here), so the pinned version string is the bare `wolf 0.2.29
(wolfgang, pin 6ffe7c6)` and `lspconf doctor` reports READY. The binary it
reports is the **acquired release artifact**: the x86_64-unknown-linux-gnu
archive of release 411040788, sha256 ae466e85…, whose `wolf --version`
printed the `PIN` string directly (and `paired with lupin 0.1.52 (reference
interpreter), pin 294d626` on its second line). The darwin arm64 archive
(sha256 a79928ba…) was acquired and hashed member by member (eleven members
each outside `std/`, by name, `vendor/upstream/PIN`), and both digests
matched the release API's own; never a local build, never wolf-lang's trunk
(which was ahead of the tag that day). `PIN` records the peeled
`v0.2.29^{commit}`, `6ffe7c6056eeb8c661b37e38d99b91166e8c1add`.

**THE SCRIPTED HALF IS AT THIS PIN AND NOTHING BUT THE HEADER MOVED, THOUGH
THE SERVER DID; THE CAPTURED HALF IS NOW EIGHT PINS BEHIND.** `lspconf
--require-server replay`: **77 transcripts, 71 replayed ok, 0 mismatched, SIX
SKIPPED, exit 0**.

- **The 71 scripted transcripts were re-recorded: `71 files changed, 71
  insertions(+), 71 deletions(-)`, every hunk `@@ -1 +1 @@`.** Classified by
  the `dir` field: 142 changed lines, all headers, **0 `s2c`, 0 `c2s`**. The
  fifteen samples are blob-identical across `89dc1394..6ffe7c60`, and the
  parser, lexer and formatter did not move. **The server's own crates did,
  for the first time since v0.2.16** (`wolf_query`, `wolf_lsp`: s235), and
  still no transcript moved, because no sample says `use std` or calls a
  home-module method, so no session loads a std module. `onetruth`: 15
  samples × 9 profiles, 0 known divergences, zero unfiled.
- **None of the six captured smokes is re-captured** — still `30731a6`
  (v0.2.14), now eight pins behind (v0.2.15, v0.2.16, v0.2.18, v0.2.19,
  v0.2.20, v0.2.25, v0.2.26, v0.2.29). wolf-lsp#26, unchanged, and weaker
  than it was: a real editor's session has not been seen against a server
  whose code moved.
- **The declared range MOVED, it did not widen**: `min` and `max_tested` are
  both `0.2.29`.

**`wolf lsp` loads the standard library at this pin (s235, wolf-lang#724),
and this library does not exercise it.** The release archive has carried
`std/` beside `wolf` since 0.2.27; 0.2.29 is the first server that reads it.
Measured by hand against the acquired archive (`docs/PIN-0229.md` §3 item 7),
on upstream's own nine-line fixture that calls `m.keys()` on a `Map`:

| how the server is started | `m.keys()` |
|---|---|
| the 0.2.29 archive as unpacked, nothing configured | no diagnostic; hover shows `// std.map` and the doc comment; definition answers a `file://` path into `std/map/map.lu`; member completion after `m.` lists 13 methods |
| the 0.2.26 archive, the same file | E0301, no hover, no definition, no completion |
| 0.2.29 reached through a symlink on `PATH` (linux) | as unpacked: the server finds `std/` beside the real binary |
| a copy of the 0.2.29 `wolf` alone, no `std/` beside it | E0301, as 0.2.26 |
| that copy with `wolf lsp --std-root <dir>`, or with `WOLF_STD=<dir>` | as unpacked |
| `--std-root` or `WOLF_STD` naming a path that is not a directory | exit 2 before `initialize`: `wolf lsp: std root is not a directory` |
| `--std-root` naming an empty directory | E0403 (no method `keys`), as `wolf build` |

So an editor that starts plain `wolf lsp` from an installed toolchain needs
no new setting, and every client here (and yew's `init.fl` row) still passes
exactly that. `--std-root` and `WOLF_STD` matter only for a `wolf` with no
`std/` beside it, or to read a different std. **CI's server lanes run with
`.wolf-bin/std/` present** (the acquisition unpacks the whole archive), and
would not notice if it were absent: a transcript that reaches std is owed,
and it needs the recorder to elide the std root in a `definition` answer
the way it elides `$WS` and `$REPO`. Not built by this lane.

**Two vendored data files moved; the EBNF did not.** `spec/anchors.json`
gained 33 keys (640 anchors, key sets diffed both ways, 0 dropped, 0
retargeted); `spec/prelude.json` gained thirty names (164), **every one a
`function`**: 17 at 0.2.27 (stat, links read, env unset, exec, signal
dispositions, jobs, the terminal), 8 at 0.2.28 (modes, links, times, a
length, the umask), 5 at 0.2.29 (the ignored set, send, the host's number,
this process's id and its parent's). No type name was added, so
`type-names-check` was green at the bump with no hand-list change: **26
prelude-list candidates, 18 painted, 9 unpainted**, all classified against
0.2.29. No artifact in this repository paints a prelude function as a
builtin (a call paints as a call), so the thirty names join no list.
`grammar-drift`, `nvim-check` and `emacs-check` found every EBNF-derived
artifact current; only the two pin constants and the compat rows were
regenerated.

**The editors' grammar pin does not move: still `e738823`.** tree-sitter-wolf's
tl20 branch changes only its corpus floor (1092 files at v0.2.29) and its
record; `grammar.js`, `src/` and `queries/` are the trees `e738823` holds, so
helix and zed would get nothing from a new rev, and zed's `highlights.scm`
is still tree-sitter-wolf's own byte for byte (blob `d2e3ff70…`).

</details>

### Rulings #38 and #39 (tl17, 2026-10-05, still at `cdde128`)

What two gates now prove. The measurements are in
[`RULINGS-38-39.md`](RULINGS-38-39.md).

- **`type-names-check` reads wolf's published prelude list (#39 = B,
  wolf-lsp#32).** Its candidate set is the list's `builtin_type` and `type`
  entries (schema `wolf-prelude/0`), taken from `vendor/upstream/spec/prelude.json`
  or, failing that, the pinned compiler's `wolf prelude --json`. With the list
  in force, the gate proves the hand lists **equal** the published set
  (`Self` excepted), and that every published type name resolves. That is the
  check that would have gone red on `Scope` and `Proc` at 0.2.16. At
  `6b5db762` the list has 25 type names, where the spec's `type.*` index
  gives 18 words. The two share 4. The 25 are `TYPE_NAMES` (less `Self`)
  plus the 8 unpainted rows, exactly. **At this pin the list does not
  exist.** 0.2.20 has no `prelude` command, and no release through 0.2.23
  carries the file. The gate says `NO PRELUDE LIST AT THIS PIN` and falls
  back to the anchor index, which is still blind to an unanchored prelude type.
  The list takes effect at the first pin past wolf-lang `6b5db762`, and
  `vendor-check` then requires the file to be vendored.
- **`lspconf replay` names a captured transcript's teardown (#38 = C,
  wolf-lsp#17).** Helix has two shapes from one quit path. In one the session
  ends on an ordinary record (the committed capture, 19 records). In the
  other it ends on an unanswered `shutdown` (tl03's run B, 20 records).
  Replay accepts the second only for a client in `profiles::TEARDOWN_RACES`,
  which lists helix alone. It sends that `shutdown` live, requires
  `"result": null`, and prints the shape. The same ending from any other
  client is refused by `verify` and `replay`. `tests/teardown.rs` replays
  both helix shapes in the server lane.

<details><summary>The previous stamp (tl15, c2401f0)</summary>

**Last reviewed against wolf pin `c2401f0`, 2026-09-30** (tl15, the pin at
0.2.19). That is the wolf-lang release tag `v0.2.19`, **one** release on from
the `v0.2.18` this file was last stamped at, so the pinned version string is the
bare `wolf 0.2.19 (wolfgang, pin c2401f0)` and `lspconf doctor` reports READY.
The binary it reports is the **acquired release artifact**: the
x86_64-unknown-linux-gnu archive of release 400208356, sha256 9f3873d8…, whose
`wolf --version` printed the `PIN` string directly. The darwin arm64 archive
(sha256 8e9a9653…) was acquired and hashed member by member (ten members each,
by name — `vendor/upstream/PIN`), and both digests matched the release API's
own before anything was unpacked; never a local build. `PIN` records the peeled
`v0.2.19^{commit}`, `c2401f05f37794a078d2acf62f837dad98e5950d`.

**THE SCRIPTED HALF IS AT THIS PIN AND NOTHING BUT THE HEADER MOVED; THE
CAPTURED HALF IS NOW FOUR PINS BEHIND.** `lspconf --require-server replay`:
**77 transcripts, 71 replayed ok, 0 mismatched, SIX SKIPPED, exit 0**.

- **The 71 scripted transcripts were re-recorded: `71 files changed, 71
  insertions(+), 71 deletions(-)`, every hunk `@@ -1 +1 @@`.** Classified by
  the `dir` field: 142 changed lines, all headers, **0 `s2c`, 0 `c2s`**. The
  inputs could not move (the fifteen samples are blob-identical across
  `ec56a08f..c2401f05`), and neither the query crates nor the front end
  (`wolf_lex`, `wolf_parse` sources) moved; the release's movement is
  `wolf_mem`'s (EG2's element-granular claims, header reads, #470, #469), on
  shapes no sample spells. `onetruth`: 15 samples × 9 profiles, 0 known
  divergences, zero unfiled.
- **None of the six captured smokes is re-captured** — still `30731a6`
  (v0.2.14), now four pins behind (v0.2.15, v0.2.16, v0.2.18, v0.2.19).
  wolf-lsp#26, unchanged.
- **The declared range MOVED, it did not widen**: `min` and `max_tested` are
  both `0.2.19`.

**No vendored data file moved.** `spec/anchors.json`, `spec/grammar.ebnf` and
`spec/01-grammar.md` are the same blobs at both tags (542 anchors, key sets
equal both ways; the type-names gate: 18 painted, 8 unpainted, 18 candidates,
all classified against 0.2.19), and so are the fifteen samples. The bump
commit touched the `upstream` gitlink and `PIN` alone; `grammar-drift`,
`nvim-check` and `emacs-check` found every EBNF-derived artifact current, and
only the two pin constants and the compat rows were regenerated.

**The editors' grammar pin moved (wolf-lsp#33).** `clients/helix/languages.toml`
and `clients/zed/extension.toml` pinned tree-sitter-wolf at `bba5274`
(2026-09-01, le04), 82 commits behind its trunk and older than the moded store.
Both now name `1834e73`, tree-sitter-wolf's tl15 head: the moded store, and
`take`/`mut` reserved outside member position (tree-sitter-wolf#20), CI green
there (runs 36750218089, 36750216216). Against a private build of that rev,
tree-sitter-wolf's three `queries/*.scm` (helix's runtime copy) and zed's own
`languages/wolf/highlights.scm` load on a sample spelling every mode position
and on all fifteen vendored samples (34 query runs, rc 0; a planted bad node
name in a copy of zed's file fails, rc 1). zed's copy needed no edit to load;
it still lags tree-sitter-wolf's own highlights (no `invalid_escape`,
`error_item` or nullary-variant rules), which loading cannot see.

</details>

## tl14's review, at pin `ec56a08` (v0.2.18) — kept as the record

**Last reviewed against wolf pin `ec56a08`, 2026-09-28** (tl14, the pins at
0.2.18). That is the wolf-lang release tag `v0.2.18`, **two** releases on from
the `v0.2.16` this file was last stamped at — v0.2.17 (`02afce84`) was never
pinned here — so the pinned version string is the bare `wolf 0.2.18 (wolfgang,
pin ec56a08)` and `lspconf doctor` reports READY. The binary it reports is the
**acquired release artifact**: the x86_64-unknown-linux-gnu archive of release
397723077, sha256 da027bf9…, whose `wolf --version` printed the `PIN` string
directly. The darwin arm64 archive (sha256 b8f36045…) was acquired and hashed
member by member (ten members each, all by name — `vendor/upstream/PIN`), and
both digests matched the release API's own before anything was unpacked; never
a local build. `PIN` records the peeled `v0.2.18^{commit}`,
`ec56a08f04ff318ea659fd58683f7ae4f22dc7a5`.

**THE SCRIPTED HALF IS AT THIS PIN AND NOTHING BUT THE HEADER MOVED; THE
CAPTURED HALF IS NOW THREE PINS BEHIND.** `lspconf --require-server replay`:
**77 transcripts, 71 replayed ok, 0 mismatched, SIX SKIPPED, exit 0** — read the
count, not the exit code.

- **The 71 scripted transcripts were re-recorded: `71 files changed, 71
  insertions(+), 71 deletions(-)`, every changed line is line 1** (`wolf_pin`
  and `recorded`). Classified by the `dir` field rather than by reading the
  diff: **0 `s2c` lines and 0 `c2s` lines changed** — neither source of
  movement tl11 separated fired. The inputs could not move (the fifteen vendored
  samples are blob-identical across `93a5fe50..ec56a08f`), and the server's
  answers did not, although the compiler under the query crates moved across
  two releases (s182's moded store, s183's operand order, eg01/eg01b's element
  places, s184's #464 refusal). `onetruth`: 15 samples × 9 profiles, 0 known
  divergences, zero unfiled.
- **None of the six captured smokes is re-captured** — still `30731a6`
  (v0.2.14), now three pins behind (v0.2.15, v0.2.16, v0.2.18). wolf-lsp#26,
  unchanged and not restated as resolved; each `compat.json` says so in its own
  `caveat`.
- **The declared range MOVED, it did not widen**: `min` and `max_tested` are
  both `0.2.18` (`earned_versions` derives the earned set from `PIN`;
  `compat-check` refused the 0.2.16 rows until they moved).

### The spec diff at this pin, and a gate with nothing to miss

`spec/anchors.json` goes **539 → 542** over `.anchors`, diffed as key sets both
ways and for retargeting: **3 added, 0 dropped, 0 retargeted** —
`[mem.model.place.rhs]` and `[os.fs.path.domain]` at 0.2.17,
`[mem.model.place.elem]` at 0.2.18. None is `type.*`, so `type-names-check`'s
candidate set is **18 words at both pins**, and the gate passes against the
acquired 0.2.18: **18 painted, 8 unpainted, 18 anchor candidates, all
classified**. This time the green is not blind to anything: the prelude that
the gate cannot read directly (wolf-lsp#32) is **byte-identical** across the
span (`crates/wolf_sema/src/prelude.rs` blob `ae8e0be9…` at v0.2.16, v0.2.17
and v0.2.18), so no type name arrived without an anchor. tl11's hand rows
`Scope` and `Proc` still resolve — the gate asserts it.

`spec/grammar.ebnf` **did change** — blob `4b2ed993…` → `3f24d076…` at v0.2.17,
unchanged at v0.2.18: s182's `[gram.expr.assign]` adds the moded index store
(`index_place '=' 'take' expr`) and the `index_place` production. The quoted
terminal set is identical on both sides, so no word or symbolic terminal joins
the inventory: `grammar-drift` reports all three `tmLanguage.json` files
*current* (nothing regenerated), `nvim-check` finds all 50 reserved keywords
and 18 builtin types, `emacs-check` the same 18. Only the two pin constants
(`pin.lua`, `pin.ts`) were regenerated.

**Not changed here, and found:** `clients/helix/languages.toml` and
`clients/zed/extension.toml` pin tree-sitter-wolf at `bba5274` (2026-09-01, le04), 78 commits behind its
trunk and an ancestor of tl13's moded store (`2edeb37`); `config-check` passes
because it checks the grammar blocks name one rev, not that the rev is current.
Filed as wolf-lsp#33; the integrator re-pins them to a tree-sitter-wolf merge
commit.

## tl11's review, at pin `93a5fe5` (v0.2.16) — kept as the record

**Last reviewed against wolf pin `93a5fe5`, 2026-09-24** (tl11, the pins at
0.2.16). That is the wolf-lang release tag `v0.2.16`, one release on from the
`v0.2.15` this file was last stamped at, so the pinned version string is the
bare `wolf 0.2.16 (wolfgang, pin 93a5fe5)` and `lspconf doctor` reports READY.
The binary it reports is the **acquired release artifact** — the
x86_64-unknown-linux-gnu archive of release 395302343, sha256 `84e30c05…`; the
`PIN` version string was read off that **same** archive this time, because the
lane's build host could run it (`wolf --version` printed it directly), where
tl09 had to read it off the darwin arm64 archive. The darwin arm64 archive
(sha256 `b0431056…`) was acquired and hashed member by member all the same, and
both digests matched the release API's own before anything was unpacked — never
a local build. `v0.2.16` is an ANNOTATED tag; `PIN` records the peeled
`v0.2.16^{commit}`, `93a5fe504593ca7642b78ba83b4986e7a03cfe71`.

**ONE HALF IS AT THIS PIN AND THE OTHER IS NOW TWO PINS BEHIND.**
`lspconf --require-server replay` prints a SKIP line: **77 transcripts, 71
replayed, SIX SKIPPED, exit 0.** The exit code is 0 because a captured
transcript at another pin is a designed skip, not a failure — so read the
count, not the exit code.

- **The 71 scripted transcripts were re-recorded and replayed green, and the
  server's answer did not move anywhere.** `71 files changed, 72 insertions(+),
  72 deletions(-)`: **seventy are header-only** (`wolf_pin` and `recorded`,
  line 1), and the seventy-first, `requests/formatting-byte-stable`, has one
  further changed line — a **`c2s` `textDocument/didOpen`**, which is the
  *client's* payload, not the server's answer. The vendored `regions.lu` moved
  one line of its `//!` header directive between the tags:

      -//! phase: mem
      +//! phase: run

  (wolf-lang `ac256b20`, s170 — "Pool[T] and handle T lower — three refusals
  narrowed, three witnesses mem -> run"). The formatting **response** is still
  the empty edit array. Classifying every changed line by its `dir` field:
  **not one `s2c` line changed in the whole library.** `onetruth` ran **15**
  samples × 9 profiles with **zero** divergences and zero unfiled.

  This falsified the lane's own prediction, which was zero movers. The
  prediction reasoned about every behaviour change in the release against the
  fifteen sample **documents** and got all of those right; what it never
  checked was whether the **inputs** had moved — the thing tl09 measured
  explicitly and this lane assumed. A pin bump has two independent sources of
  transcript movement, and a prediction about one is not a prediction about the
  other.

- **NONE of the six captured smokes is re-captured at this pin** — they are
  still at `30731a6` (v0.2.14), now **two** releases behind, and `replay` names
  all six in its SKIP line. This is **wolf-lsp#26**, unchanged and not
  restated as resolved: `lspconf capture` proxies the server for a real editor,
  so editor and harness share a host, and no host has all six. **So the part of
  every T1 row that a REAL editor session earns is two versions behind the
  rest**, and each `compat.json` says so in its own `caveat`.
- **The declared range MOVED, it did not widen.** `min` and `max_tested` are
  both `0.2.16` — a pin range, one version wide, as tl02 ruled and as
  `earned_versions` enforces: the earned set is derived from `PIN`, so the
  statement cannot lag the pin either.

### The spec diff at this pin, and the gate that could not see the half that mattered

`spec/anchors.json` goes **524 → 539**. Diffed as KEY SETS IN BOTH DIRECTIONS
and for retargeting, not by comparing counts (wolf-lang#177's lesson):
**15 added, 0 dropped, 0 retargeted**. A note for whoever re-runs it: the file's
top level has two keys, `anchors` and `version`, so a naive count of the JSON
prints **2** — the set to diff is `.anchors`.

**Only ONE of the fifteen is `type.*`** — `type.err.alias.qualified` (s175,
wolf-lang#434) — and its second segment `err` was already in the candidate set,
so `type-names-check`'s candidate set is **18 words at both tags, zero added,
zero dropped**, and the gate asks the 0.2.16 binary exactly the questions it
asked the 0.2.15 one. It passes: **18 painted, 8 unpainted, 18 anchor
candidates, all classified.**

**And that green is this pin's finding, because the type list DID move.**
`crates/wolf_sema/src/prelude.rs` grows 23 lines and two of them are names:
`PRELUDE` gains **`Scope`** and **`Proc`** (s170, wolf-lang#316, BACKLOG B21) —
the first prelude type names added since s158's `range`. Measured with the
gate's own probe against both acquired release binaries, byte-identical source
each time:

| word | v0.2.15 | v0.2.16 |
|---|---|---|
| `Scope` | `error[E0301]: nothing named \`Scope\` is in scope` | resolves in type position |
| `Proc` | E0301 | resolves |
| `Proc[int]` | E0301 | resolves |

The gate cannot see either, because their clauses are anchored
`[conc.proc.handle]` and `[conc.task.scope]` — **`conc.*`, not `type.*`** — and
its candidate set is the spec's `type.` index. That is verbatim the first
bullet of `type_names.rs`'s own "What the gate cannot see", a hypothetical
since wolf-lsp#24 was written and **live for the first time here**. Both words
are now classified by hand in `TYPE_POSITION_UNPAINTED` (which at least makes
the gate assert they keep resolving; it had no opinion about either before),
and the blindness is filed as wolf-lsp#32 — `docs/PIN-0216.md` §4.
`BUILTIN_TYPES` (seventeen prims) and `PRELUDE_TYPE_ONLY` (still just `range`)
are byte-identical across the span, extracted and hashed separately: a file that
grew is not the same claim as a list that did not.

`spec/grammar.ebnf` **did not change**, checked two ways — `git diff --quiet`
exits 0 **and** the blob sha is `4b2ed9939875a8a7d65924449fbd2ba29a3fcd56` on
both sides, which is the stronger check because a diff can be quieted by a
filter and a blob sha cannot. The word-terminal set stays at 75, the symbolic
set does not move, `reserved_kw` is byte-identical at fifty names, and all three
`tmLanguage.json` files are reported *current* by `grammar-drift` with nothing
regenerated: a commit of identical bytes would be a claim that something moved.
tl09's five `FMT_TYPE` contextual rulings were the previous release's.

**One vendored sample moved**, the first since le08 — `regions.lu`, one line,
in its header directive, as above. Measured two ways: sha256 of the working
files, and `git rev-parse <tag>:corpus/<path>` on both sides (fifteen blob-sha
pairs). Fourteen identical, one different, both methods agreeing.

## tl09's review, at pin `2e4ca76` (v0.2.15) — kept as the record

**Last reviewed against wolf pin `2e4ca76`, 2026-09-17** (tl09, the pins at
0.2.15). That is the wolf-lang release tag `v0.2.15`, one release on from the
`v0.2.14` this file was last stamped at, so the pinned version string is the
bare `wolf 0.2.15 (wolfgang, pin 2e4ca76)` and `lspconf doctor` reports READY.
The binary it reports is the **acquired release artifact** — the
x86_64-unknown-linux-gnu archive of release 390641220, sha256 `dd28150c…`; the
`PIN` version string itself was read off the **darwin arm64** archive of the
same release, sha256 `166004ee…`, both matched against the asset's own digest
after download — never a local build. `v0.2.15` is an ANNOTATED tag; `PIN`
records the peeled `v0.2.15^{commit}`, `2e4ca769b396219585a07ff18492529c944672d9`.

**ONE HALF IS AT THIS PIN AND THE OTHER IS NOT, and that is the first thing to
read here.** `lspconf --require-server replay` prints a SKIP line:
**77 transcripts, 71 replayed, SIX SKIPPED, exit 0.** The exit code is 0
because a captured transcript at another pin is a designed skip, not a
failure — so read the count, not the exit code.

- **The 71 scripted transcripts were re-recorded and replayed green, and the
  re-record falsified this lane's own prediction.** `71 files changed, 73
  insertions(+), 73 deletions(-)`: **70 are header-only** (`wolf_pin` and
  `recorded`, line 1), and the 71st, `annotate/semanticTokens-error`, moves
  its two response bodies by **exactly two tokens** — 24 tokens become 26 for
  the document and 2 become 3 for the `/range` request over lines 13:0-14:0.
  The new tokens are the error-set alias name where it is USED:

  | line (0-based) | col | text | token |
  |---|---|---|---|
  | 13 | 22 | `IoErrors` | **`type`** (the row entry) |
  | 15 | 27 | `ConfigErrors` | **`type`** (the brace-less `! path` tail) |

  That is **wolf-lang#379's fix** (`b2ad629`, s165) — the hole *this repository
  filed from this transcript at the last bump*, with tl07's sentence "this
  transcript pins the current answer so the fix announces itself as a red
  here". It did. #379's closing comment named both coordinates before this
  lane measured them, and they match. The lesson worth keeping: the whole of
  `crates/wolf_query/` is **byte-identical** across `30731a6..2e4ca769`, so a
  byte-identical query crate is not a prediction of a byte-identical answer —
  the walk's input is the whole compiler, and s165 changed what the binding
  table reaches. `onetruth` ran **15** samples × 9 profiles with **zero**
  divergences and zero unfiled.
- **NONE of the six captured smokes is re-captured at this pin** — they are
  still at `30731a6`, and `replay` names all six in its SKIP line. This is
  **wolf-lsp#26**, filed with the measurement. The reason is structural rather
  than a budget overrun: `lspconf capture` proxies the server for a real
  editor, so editor and harness share a host, and wave 45 puts every `cargo`
  invocation on the CachyOS host — where `emacs`, `hx` and `fackr` do not exist, while
  `code` does not exist on the macOS development machine. Splitting the six across two hosts would
  move `clientInfo`, `workspaceFolders[].name` and the vscode method multiset
  for reasons that have nothing to do with the pin, which is the opposite of
  what these transcripts are for. **So the part of every T1 row that a REAL
  editor session earns is one version behind the rest**, and each
  `compat.json` says so in its own `caveat`.
- **The declared range MOVED, it did not widen.** `min` and `max_tested` are
  both `0.2.15` — a pin range, one version wide, as tl02 ruled and as
  `earned_versions` enforces: the earned set is derived from `PIN`, so the
  statement cannot lag the pin either.

### The spec diff at this pin, and the five letters it cost

`spec/anchors.json` goes **498 → 524**. Diffed as KEY SETS IN BOTH DIRECTIONS
and for retargeting, not by comparing counts (wolf-lang#177's lesson, that a
regeneration can add and drop in the same move): **26 added, 0 dropped, 0
retargeted**. Twelve of the 26 are `type.*`, which grows
`type-names-check`'s candidate set by exactly four words — `comb`, `generic`,
`interp`, `method` — and all four answer `E0301` to the acquired binary's
type-position probe, so none needs a classification row. `TYPE_NAMES` does not
move at this pin, and `prelude.rs`'s `BUILTIN_TYPES`, `PRELUDE` and
`PRELUDE_TYPE_ONLY` are each byte-identical across the span (extracted and
hashed separately — the file grew by 45 lines, all of them `HOME_MODULES`,
which are METHOD names). `cargo xtask type-names-check --require-server` at the
pin: **18 painted, 6 unpainted, 18 anchor candidates, all classified.**

`spec/grammar.ebnf` **CHANGED**, +5 −2 in one hunk, and it is the surface a
reader would have predicted still. `FORMAT_SPEC` had been a one-line promise
citing a `spec §7.4` that never existed; `0e8927e0` (#28) writes the production
out under the new `[type.interp.spec]` anchor, with
`FMT_TYPE ::= 'b' | 'o' | 'x' | 'X' | 'e' | 'E' | 'f'`. The **word-terminal set
goes 70 → 75** and the delta is exactly `b`, `o`, `x`, `X`, `f` — `e` and `E`
were already `CONTEXTUAL` for `EXPONENT`. The vscode generator refuses an
unclassified word, so the bump commit alone is RED (`grammar-drift` exit 1,
naming all five; `the_pinned_grammar_classifies_every_word_terminal` exit 101)
and the next commit classifies them CONTEXTUAL: `FMT_TYPE` is reachable only
inside a string literal, which every generated artifact paints as a string
before any word rule is consulted, so painting them would colour the `x` of
`let x = 1` to paint nothing a reader can see. The **symbolic** terminal set
does not move at all, `reserved_kw` is byte-identical at fifty names, and all
three `tmLanguage.json` files regenerate byte-identical.

## tl07's review, at pin `30731a6` (v0.2.14) — kept as the record

**Last reviewed against wolf pin `30731a6`, 2026-09-14** (tl07, wolf-lsp#22
and #24; both halves — scripted and captured — re-done in the one lane).
That is the wolf-lang release tag `v0.2.14`, two releases on from the `v0.2.12`
this file was last stamped at, so the pinned version string is the bare
`wolf 0.2.14 (wolfgang, pin 30731a6)` and `lspconf doctor` reports READY here.
The binary it reports is the **acquired release artifact** — the darwin arm64
archive of release 388081784, sha256 `80407e31…`, matched against the asset's
own digest after download — not a local build. `v0.2.14` is an ANNOTATED tag;
`PIN` records the peeled `v0.2.14^{commit}`.

**Both halves are at this pin.** `lspconf --require-server replay` prints no
SKIP line: **77 transcripts, 77 replayed, zero skipped, exit 0.** Read the two
claims separately, because they are earned differently:

- **70 scripted transcripts re-recorded and replayed green, and the re-record
  is the diff the last bump predicted.** `70 files changed, 72 insertions(+),
  72 deletions(-)`: **69 are header-only** (`wolf_pin` and `recorded`, line 1),
  and the 70th, `annotate/semanticTokens-then`, moves its two response bodies
  by **exactly one token** — sixteen tokens become seventeen for the document
  and five become six for the `/range` request over line 12, the new token
  being the contextual `then` at column 20 as `keyword`. That is
  wolf-lang#356's fix (`928f9d9`, s159) arriving as the red-then-re-record
  tl02 set the transcript up to be, and it is the ONLY server answer that
  moved between `v0.2.12` and `v0.2.14`. A **71st** transcript was written
  here, `annotate/semanticTokens-error` (below). `onetruth` ran **15** samples
  × 9 profiles with **zero divergences**; the 14th and 15th are
  `rows/error_alias_union.lu` and `rows/error_alias_ident.lu`, vendored at
  this pin.
- **All six captured smokes are RE-CAPTURED at `30731a6`**, by each client
  README's own procedure, against the acquired archive — see
  [the tl07 table](#the-six-captured-smokes-at-tl07-all-six-driven-again-at-30731a6).
  **Five of the six are a HEADER-ONLY diff** against tl03's captures (nvim,
  fackr, helix, emacs, facsimile — every one byte-identical across its
  consecutive runs); vscode is not byte-reproducible by construction and its
  METHOD MULTISET differs from tl03's by one background rung, `codeAction`
  8 → 9, the same rung tl03 saw move 9 → 8. The six took twenty minutes of the
  half-day the contract allowed.
- **The declared range MOVED, it did not widen.** `min` and `max_tested` are
  both `0.2.14` — a pin range, one version wide, as tl02 ruled. The VS Code
  suite asserts it: the first capture attempt here ran 15/16 because `out/`
  had been compiled before `compat.ts` moved, and the one failing assertion
  was the pin comparison. The compat statement is part of the capture's
  precondition, and the order is bump → regenerate → compile → capture.

**Last reviewed against wolf pin `30731a6`, 2026-09-14** (tl07, wolf-lsp#22
and #24; both halves — scripted and captured — re-done in the one lane).
That is the wolf-lang release tag `v0.2.14`, two releases on from the `v0.2.12`
this file was last stamped at, so the pinned version string is the bare
`wolf 0.2.14 (wolfgang, pin 30731a6)` and `lspconf doctor` reports READY here.
The binary it reports is the **acquired release artifact** — the darwin arm64
archive of release 388081784, sha256 `80407e31…`, matched against the asset's
own digest after download — not a local build. `v0.2.14` is an ANNOTATED tag;
`PIN` records the peeled `v0.2.14^{commit}`.

**Both halves are at this pin.** `lspconf --require-server replay` prints no
SKIP line: **77 transcripts, 77 replayed, zero skipped, exit 0.** Read the two
claims separately, because they are earned differently:

- **70 scripted transcripts re-recorded and replayed green, and the re-record
  is the diff the last bump predicted.** `70 files changed, 72 insertions(+),
  72 deletions(-)`: **69 are header-only** (`wolf_pin` and `recorded`, line 1),
  and the 70th, `annotate/semanticTokens-then`, moves its two response bodies
  by **exactly one token** — sixteen tokens become seventeen for the document
  and five become six for the `/range` request over line 12, the new token
  being the contextual `then` at column 20 as `keyword`. That is
  wolf-lang#356's fix (`928f9d9`, s159) arriving as the red-then-re-record
  tl02 set the transcript up to be, and it is the ONLY server answer that
  moved between `v0.2.12` and `v0.2.14`. A **71st** transcript was written
  here, `annotate/semanticTokens-error` (below). `onetruth` ran **15** samples
  × 9 profiles with **zero divergences**; the 14th and 15th are
  `rows/error_alias_union.lu` and `rows/error_alias_ident.lu`, vendored at
  this pin.
- **All six captured smokes are RE-CAPTURED at `30731a6`**, by each client
  README's own procedure, against the acquired archive — see
  [the tl07 table](#the-six-captured-smokes-at-tl07-all-six-driven-again-at-30731a6).
  **Five of the six are a HEADER-ONLY diff** against tl03's captures (nvim,
  fackr, helix, emacs, facsimile — every one byte-identical across its
  consecutive runs); vscode is not byte-reproducible by construction and its
  METHOD MULTISET differs from tl03's by one background rung, `codeAction`
  8 → 9, the same rung tl03 saw move 9 → 8. The six took twenty minutes of the
  half-day the contract allowed.
- **The declared range MOVED, it did not widen.** `min` and `max_tested` are
  both `0.2.14` — a pin range, one version wide, as tl02 ruled. The VS Code
  suite asserts it: the first capture attempt here ran 15/16 because `out/`
  had been compiled before `compat.ts` moved, and the one failing assertion
  was the pin comparison. The compat statement is part of the capture's
  precondition, and the order is bump → regenerate → compile → capture.

### The contextual `error` IS painted, and #11's hole is closed with it

wolf-lsp#22 owed a transcript over a sample with an `error` item and named
three outcomes: `keyword`, some other type, or nothing. Measured at this pin
over `rows/error_alias_union.lu` (`transcripts/annotate/semanticTokens-error`):

| line | col | text | token |
|---|---|---|---|
| 12 | 0 | `error` | **`keyword`** |
| 12 | 6 | `IoErrors` | `type` + `declaration` |
| 14 | 0 | `error` | **`keyword`** |
| 14 | 6 | `ConfigErrors` | `type` + `declaration` |

24 tokens for the document; each item's line alone as a `/range` request
answers exactly its two. And the negative half holds over
`rows/error_alias_ident.lu` — the field, the function, the binding and the two
expression uses of `error` are `property`, `function`, `variable`, `variable`
and `property`, not one of them `keyword` — so the walk is deciding on
position, not on the word. **The first outcome.** wolf-lsp#11 and #22 were one
bug with two witnesses at `v0.2.12`; one upstream commit (`928f9d9`) closed
both, and #11 closes on this pin bump.

**One hole remains, and it is a different one — filed, not re-recorded.** The
alias NAME is painted `type` where it is declared and painted nothing where it
is used: `IoErrors` inside `{IoErrors, closed}` (line 14 col 22) and
`ConfigErrors` in `-> int ! ConfigErrors` (line 16 col 27) are absent from the
stream while the `bool` and `int` beside them are `type`. Row TAGS were never
tokenized at any pin and are not claimed. Filed as **wolf-lang#379** with the
decoded stream; the transcript pins the current answer so the fix announces
itself as a red here.

### TYPE_NAMES is gated against the compiler now (wolf-lsp#24)

`cargo xtask type-names-check` reads the two things this repository can read
without a source build: the **acquired binary**, as an oracle for "does this
word resolve in type position" (`E0301` says no; a parse-tier refusal says the
word is syntax; anything else — a clean build, or `range`'s "generic
application left opaque" — says yes), and the **vendored spec index**,
`spec/anchors.json`, now vendored beside the ebnf and compared both ways by
`sync-pin`, whose `type.<name>` anchors are the candidate set. Every name in
`TYPE_NAMES` must resolve; every row in the new `TYPE_POSITION_UNPAINTED`
(`range`, `List`, `Map`, `Pool`, `Mutex`, `channel`, each with its reason)
must resolve; and every anchor-derived word that resolves and is not a
reserved keyword must be in one list or the other. **`range` is the first row
it catches**: with its row removed the gate exits 1 with exactly one problem,
"the pinned spec anchors `type.range` and the pinned compiler resolves `range`
in type position, but xtask has not classified it". Green at this pin: 18
painted, 6 unpainted, 15 anchor candidates.

What it cannot see: a builtin added upstream without a `type.<name>` anchor of
its own spelling (a `u128` under `[type.numlit]`, `Map` under `type.map`);
anything at all on a box where no binary at the pin resolves (it skips with 77
like `doctor`, and CI runs it in the server lane under `--require-server`);
what the server PRINTS for a name, which is the transcripts' business; and
`wolf_sema`'s literal `BUILTIN_TYPES` itself — it reads the compiler's
behaviour, not its source.

### The spec diff, by delta

Eight files, +518 −20; `spec/grammar.ebnf` +9 −2 in six hunks, all s158's or
s157's, and s159/s160 add no line to the ebnf or `spec/01-grammar.md` (the diff
`c1e62fa..v0.2.14` over both is empty): `bare_item` gains `error_item` and its
production; `primary` gains `list_lit` and its production; `ret_type` and
`type` each gain a `path` alternative after `'!'`; `closed_pattern` gains a
bare `path`. `fn_body` was NOT in this span — it landed at s154 and was already
in the `v0.2.12` ebnf. The word-terminal set goes 69 → 70 and the delta is
exactly `'error'`, classified `CONTEXTUAL` by tl04 ahead of the pin; the
symbolic-terminal set does not move; `reserved_kw` is byte-identical at fifty.
`BUILTIN_TYPES` is byte-identical at seventeen; `PRELUDE` grows by `range`
(type-position only) and `net_writev_head`. All thirteen previously vendored
samples are byte-identical across the tags.

The archive is whole: release 388081784, published, Latest, four assets. The
upstream wart reproduces a FIFTH time: three empty drafts (388081927,
388082191, 388083036) beside it, all four created in the same second —
wolf-lang#226, reported, not compensated for.

tree-sitter-wolf does not lag on the grammar (zero ebnf lines, zero scanner
cost) and lags on the corpus count only: its trunk gates `v0.2.14`'s corpus at
584 files and zero ERROR nodes against a floor of 577 — filed as
tree-sitter-wolf#14 for tl08.

## THE SIX CAPTURED SMOKES AT tl07: ALL SIX, DRIVEN AGAIN AT `30731a6`

Every count is PROTOCOL RECORDS (the `.jsonl` lines minus the header), the
convention the tl03 section below uses. All six were driven on the macOS development machine (darwin
arm64) against the acquired `wolf 0.2.14 (wolfgang, pin 30731a6)`, with each
client's capture shim first on `PATH`.

| smoke | driven at tl07? | how, and what moved |
|---|---|---|
| **nvim** | **RE-CAPTURED** | `nvim --headless` with the documented shim, NVIM **v0.12.5** from the official release tarball (Homebrew's still will not start), 7/7 `smoke.lua` assertions passing while recording. **32 records**, three consecutive runs byte-identical, **header-only** against tl03's — `clientInfo.version` stays `0.12.5+v0.12.5`. The cold-start reorder tl03 saw did not recur; the scripted re-record had warmed the server. `replay`: 15 matched. |
| **fackr** | **RE-CAPTURED** | `cargo test lsp::smoke_wolf::wolf_lsp_corpus_session` in a `git clone --no-local` of the user's fackr at `496c7e2` with `patches/wolf-integration.diff` applied — `git apply --check` exits 0. 19 records, **header-only**, three consecutive runs byte-identical. `replay`: 9 matched. |
| **helix** | **RE-CAPTURED** | Driven through a pty (stdlib `pty`, `TIOCSWINSZ` 120×40, a drain thread, `ix` in one write), helix **25.07.1**, the shipped `languages.toml` in a throwaway `XDG_CONFIG_HOME`. 19 records, two consecutive runs byte-identical, **header-only** — after the fourth driver trap below cost a run. `replay`: 9 matched. |
| **emacs** | **RE-CAPTURED** | `emacs --batch -l clients/emacs/tests/server-test.el -f ert-run-tests-batch-and-exit`, GNU Emacs **31.1** with built-in eglot, 1/1 passing while recording. 23 records, **header-only**. `replay`: 10 matched. |
| **vscode** | **RE-CAPTURED** | The extension's own test runner against the installed VS Code **1.120.0**, `VSCODE_CLI=1`, **16/16** on three consecutive runs, **55 records** each. Not byte-reproducible by construction; the METHOD MULTISET agrees with tl03's on every test-driven rung and moves on exactly one background rung, `codeAction` 8 → 9. `replay`: 26 matched. |
| **facsimile** | **RE-CAPTURED** | Driven through a pty, `fac` **v0.35.0** built with `fpm` from a `--no-local` clone at `a121ab3`, `-w` pointed at the samples directory, `ctrl-home` as the debounce-flush key. 15 records, rung for rung with tl03's, **header-only**, two consecutive runs byte-identical. `replay`: 7 matched. |

### A fourth driver trap: the checkout's basename rides `workspaceFolders[0].name`

helix names its workspace folder after the root directory's basename, and the
capture normalizer elides the root's PATH to `$REPO` but not its NAME. Driven
from `/private/tmp/tl07`, the session was byte-identical to tl03's in every
record but one field: `"name": "wolf-lsp"` → `"name": "tl07"`. That is not a
server answer and it is not a helix change; it is where the lane put its
worktree. The committed capture was driven from a detached checkout at the
same commit named `wolf-lsp`, with its own `lspconf` build — `capture` writes
into the repo root compiled into the binary (`CARGO_MANIFEST_DIR`), so a
binary built elsewhere writes elsewhere. Recorded in `clients/helix/README.md`
beside the other three.

## tl02's review, at pin `a7f517e` (v0.2.12) — kept as the record

**tl02 stamped this file against wolf pin `a7f517e`, 2026-09-12** (wolf-lsp#12;
the captured half re-CAPTURED at tl03, wolf-lsp#14).
That is the wolf-lang release tag `v0.2.12`, seven releases on from the `v0.2.5`
this file was stamped at, so the pinned version string is the bare
`wolf 0.2.12 (wolfgang, pin a7f517e)` and `lspconf doctor` reports READY here.
The binary it reports is the **acquired release artifact** — the darwin arm64
archive of release 387405402, sha256 `6be493a9…` — not a local build, which is
what makes the seven-hex pin clause in `PIN` the artifact's own answer rather
than this box's (wolf-lang#199).

**Both halves are now at this pin.** tl02 re-verified the scripted half and
left the captured half behind; tl03 drove all six real editors and closed the
gap. `lspconf --require-server replay` prints **no SKIP line at all**: 76
transcripts, 76 replayed, zero skipped, exit 0. Read the two claims
separately anyway, because they are earned differently:

- **69 scripted transcripts re-recorded and replayed green**, and the re-record
  is a **HEADER-ONLY diff across all sixty-nine files** — `69 files changed, 69
  insertions(+), 69 deletions(-)`, every hunk `@@ -1 +1 @@`, every changed field
  `wolf_pin` and `recorded`. No response body moved anywhere between `v0.2.5`
  and `v0.2.12`, capability answers included. A **70th** transcript was written
  here, `annotate/semanticTokens-then`, and it is the one measurement in this
  bump that came back wrong — see below. `onetruth` ran **13** samples × 9
  profiles with **zero divergences** and none filed; the 13th sample is
  `grammar/if_then_ident.lu`, vendored at this pin. With the 70th transcript
  committed the library is **76 files**, not the 75 tl02's report named.
- **All six captured smokes are RE-CAPTURED at `a7f517e`** (tl03,
  wolf-lsp#14). They cannot be re-recorded, only re-CAPTURED by driving the
  real editor again, and all six editors were driven here — see
  [the tl03 section](#the-six-captured-smokes-at-tl03-all-six-driven-again-at-a7f517e)
  for how, and for the three driver traps that cost a run each. **Five of the
  six are a HEADER-ONLY diff** (`recorded` and `wolf_pin`, and nothing else,
  asserted field by field over every record); nvim adds one field and vscode
  moves one background rung, both explained there and neither a server change.
  The le01 obligation is **closed again at this pin**.
- **The declared range MOVED, it did not widen.** `min` and `max_tested` are
  both `0.2.12`: pre-1.0 the range is a PIN RANGE, one version wide, and both
  client suites assert exactly that. Leaving `min` at `0.2.5` reds the Neovim
  lane (`expected "0.2.5", got "0.2.12"`) and stops `tsc` with `TS2367`. Neither
  is reachable from `cargo xtask ci` on a box with no editors installed.

### The contextual `then` is NOT painted, and that is this bump's one finding

wolf-lsp#11 said the remaining half of the contextual `then` was "two lines" in
the server's semantic-token walk and needed only a `v0.2.11`+ binary. It has a
binary now, and the measurement says the change has not landed upstream. On
`let n = if then then 1 else 0` the server answers:

| col | text | token |
|---|---|---|
| 12 | `if` | `keyword` |
| 15 | `then` (the condition — an identifier) | `variable` |
| **20** | **`then` (the contextual keyword)** | **nothing emitted** |
| 27 | `else` | `keyword` |

Every `then` that is an identifier is classified correctly, including the two in
condition position, and nothing is painted as a keyword that should not be — so
the walk is not naively matching the word. The keyword is simply **absent from
the stream**: a hole, not a miscolouring, and an editor renders it as plain
text between two coloured siblings. The `/range` request over that line alone
returns the same five tokens, so it is not a full-document artifact.

Nothing in this repository can fix it. A TextMate grammar and a `syn keyword`
list are regular and cannot tell this file's four `then`s apart, which is
exactly why `then` is `CONTEXTUAL` here and the painting is the server's.
Filed as **wolf-lang#356**; `transcripts/annotate/semanticTokens-then` pins the
defect so the fix announces itself as a red here. wolf-lsp#11 does not close on
this pin bump.

The grammar delta across `v0.2.6..v0.2.12` moved nothing this repository
generates. `spec/grammar.ebnf` gained four things — `fn_body` (s154, a
nonterminal), `trait_item`'s alias bound `'=' bound TERM?` (s155),
`if_expr`'s `'then'` (s151) and `closed_pattern`'s literal range (s147) — and
`reserved_kw` is byte-identical at fifty names. `'then'` is the one that could
have stopped the bump, because the vscode generator refuses to run on a word
terminal nobody has classified; tl01 classified it `CONTEXTUAL` ahead of the
pin (`39b9449`), so this bump met no unclassified word. `'..'` and `'..='` were
already terminals at `v0.2.5` (`range_expr`), so the operator inventory did not
move either. **Exactly one derived artifact drifted** — `clients/vscode/src/pin.ts`,
which embeds the pin — and `grammar-drift` said so in those words: `1
problem(s)`. `nvim-check` said the same about `clients/nvim/lua/wolf/pin.lua`.

The fifth delta is not in the EBNF at all, and wolf-lsp#12 warned about it:
wolf-lang#276 retired E0005, so no terminator is inserted at a newline whose
next token is `else`. That is a LEXER rule; `spec/01-grammar.md` §1.6 carries
it and the EBNF does not. tree-sitter-wolf#6 met it as real work because its
external scanner decides terminator insertion itself. **This repository has no
lexer**, nothing it generates or tests inserts a terminator, and `E0005` does
not appear anywhere in the tree — measured, not assumed.

`crates/wolf_lsp/` is **one line** different across the whole `v0.2.5..v0.2.12`
span, and it is a completion snapshot expectation rather than server code.
`BUILTIN_TYPES` is byte-identical. Both are consistent with sixty-nine
header-only transcripts, which is the point of measuring them separately.

The archive is whole at this tag: release 387405402 is published, is Latest,
and carries the same four-triple asset set `v0.2.3` first carried, so the
acquire step repaired at le06 needs no change. **The upstream wart reproduces a
fourth time**, unchanged and unreaped: `v0.2.12` has FOUR releases behind it,
the published one plus THREE empty drafts (ids 387405642, 387406020, 387406415;
`assets=0`, `published=null`). That is wolf-lang#226's self-publishing release
racing. Acquisition resolves the published one; `gh release list` shows three
Draft rows above it, which is the shape a human misreads.

`v0.2.12` is an ANNOTATED tag, so `git rev-parse v0.2.12` answers the tag
object and `v0.2.12^{commit}` is what `PIN` records — the unpeeled form is a
sha no `wolf --version` will ever print.

## le08's review, at pin `6ade878` (v0.2.5) — kept as the record

**le08 stamped this file against wolf pin `6ade878`, 2026-09-05.** That is the
wolf-lang release tag `v0.2.5`, so the pinned version string is the bare
`wolf 0.2.5 (wolfgang, pin 6ade878)`, and `lspconf doctor` reports READY
here. The scripted transcript library was re-recorded at that pin and
`lspconf replay` + `onetruth` ran green under all nine derived profiles
(69 scripted transcripts, 12 samples, zero divergences).

Every one of the 67 inherited transcripts is a header-only diff, and the
only fields that moved are `wolf_pin` and `recorded`, asserted by parsing every
changed record and comparing field by field. So the
server's wire behaviour is byte-identical across `v0.2.4..v0.2.5`, capability
answers included. The two byte transcripts written at le07 did not move either,
which is what le08 set out to check: `hover-byte` and
`completion-byte` both re-recorded header-only, so s137 changed neither the
type display nor completion's answer.

Two NEW transcripts were written at le08 anyway, for the opposite reason le07
had. The le07 pin moved a TYPE and the sweep could not see it. This pin moves
no type at all: wolf-lang v0.2.5's s137 is FIVE CLAUSES that are five builtin
FUNCTIONS: `[os.net.listen.opts]` (`net_listen_with`), `[os.net.wait]`
(`net_wait`), `[os.proc.inherit]` (`os_spawn_with`, `net_adopt_listener`) and
`[os.cpus]` (`os_cpus`); `[os.proc]` is a section header declaring none.
`BUILTIN_TYPES` is byte-identical across the pins at seventeen names; what grew
is `PRELUDE`. Since the server's three type-printing surfaces key on TYPES, the
prediction was "nothing moves", so it was measured:

- `transcripts/requests/hover-net-wait`: five positions in a new vendored
  sample (`net/wait_readiness.lu`, s137's own witness). It found the one thing
  the analogy got wrong. A transcript at le07 pinned that hover on the builtin
  TYPE name `byte` answers `null`; the same was predicted at le08 for a builtin
  FUNCTION name, and measured otherwise. Hover on `net_wait` answers
  `List[int] ! {io}` over
  the range of the whole CALL expression. So the two builtin namespaces are
  asymmetric in the editor: a type name hovers to nothing, a function name
  hovers to the type of the call it heads. It is not a signature (no parameter
  names, no arity, no clause prose), but the error row rides the string, and
  `List[int] ! {io}` is character for character the signature tail
  `[os.net.wait]` writes.
- `transcripts/requests/completion-s137`: completion's absence
  re-verified, and WIDENED. A transcript at le07 pinned that no builtin TYPE
  name is offered. The le08 measurement was a set intersection against the
  pin's own `prelude.rs`: of the
  90 names in `PRELUDE` and the 17 in `BUILTIN_TYPES`, the answer in
  call position offers zero and zero. `print` is not offered.
  `net_listen` is not offered in a document that calls it twice above the
  cursor. That is why `completion-byte` could not have moved: the surface that
  would have shown five new prelude names does not exist. The `.` trigger the
  server advertises still answers empty, now measured on a `List[int]` that
  has a `len`.

`lspconf doctor` is READY, and the archive is whole at this tag. Release
`v0.2.5` (id 382606837) is published with the same four-triple asset set
`v0.2.3` first carried, so the acquire step repaired at le06 needs no change.
The upstream wart reproduces a THIRD time, unchanged and unreaped: the tag has
FOUR releases behind it, the published one plus THREE empty drafts
(`assets=0`, `published=null`), all three stamped eight minutes before the real
one. `v0.2.3` and `v0.2.4` have the identical shape, so wolf-lang#226's
self-publishing release racing is no longer a coincidence. Acquisition resolves
the published one; `gh release list` shows three Draft rows above it, which is
the shape a human misreads. Recorded in `vendor/upstream/PIN`.

Note the tag shape. `v0.2.5` is an ANNOTATED tag: `git rev-parse v0.2.5`
answers the TAG OBJECT (`0bb51c03…`), which peels to the commit `6ade878c…`.
The pin records the peeled commit, because the unpeeled form is a sha no
`wolf --version` will ever print.

## THE SIX CAPTURED SMOKES AT tl03: ALL SIX, DRIVEN AGAIN AT `a7f517e`

The pin bump at tl02 stranded all six at `6ade878`, because a captured
transcript is the one artifact a pin bump cannot re-record: no script decided
what the editor sent, so only the editor can say it again. tl03 drove all six
on the macOS development machine (darwin arm64) against the acquired `wolf 0.2.12 (wolfgang, pin
a7f517e)`, by each client README's own documented procedure, with that
client's capture shim first on `PATH`.

`lspconf --require-server replay` before: exit 0, 70 replayed, **six SKIPPED**.
After: exit 0, **76 replayed, no SKIP line at all.**

**A counting convention, because the le08 table below uses a different one.**
Every count in this section is PROTOCOL RECORDS — the `.jsonl` lines minus the
header line, which is metadata and not a record. le08's table counts the file's
LINES, so each of its numbers reads one higher for the same session: its
"nvim, 33 records" and this section's "nvim, 32 records" are the same 33-line
file, unchanged in length. Only the counting differs.

| smoke | driven at tl03? | how, and what moved |
|---|---|---|
| **nvim** | **RE-CAPTURED** | `nvim --headless` with the documented shim, NVIM **v0.12.5**, 7/7 `smoke.lua` assertions passing while recording. **32 records**. THREE fields moved across all 32: the two header fields and `clientInfo.version`, `0.12.5` → `0.12.5+v0.12.5`. Every server response body is byte-identical. See *the neovim on this box* below — the suffix is the client's build stamp, not the server's answer. |
| **fackr** | **RE-CAPTURED** | `cargo test lsp::smoke_wolf::wolf_lsp_corpus_session` in a clean clone at `496c7e2` with `patches/wolf-integration.diff` applied — `git apply --check` exits 0, so the series still applies. 19 records, **header-only**, three consecutive runs byte-identical. The user's own fackr worktree was never touched: the clone is a `git clone --no-local` into scratch. |
| **helix** | **RE-CAPTURED** | Driven through a pty, helix **25.07.1**, the shipped `languages.toml` dropped into a throwaway `XDG_CONFIG_HOME`. 19 records, **header-only**, two consecutive runs byte-identical. Two driver facts beyond the documented window size, each of which cost a run — see below. |
| **emacs** | **RE-CAPTURED** | `emacs --batch -l clients/emacs/tests/server-test.el -f ert-run-tests-batch-and-exit`, GNU Emacs **31.1** with built-in eglot, 1/1 passing while recording. **23 records**, **header-only**. |
| **vscode** | **RE-CAPTURED** | The extension's own test runner against the installed VS Code, **16/16**, `VSCODE_CLI=1` set. 53 records. Not byte-reproducible by construction, so the claim is the METHOD MULTISET — see below. |
| **facsimile** | **RE-CAPTURED** | Driven through a pty, `fac` **v0.35.0** built with `fpm` from a clean clone at `a121ab3`, the exact commit the docs pin. 15 records, rung for rung with le08's, **header-only**, three consecutive runs byte-identical. A third driver trap found here — see below. |

### The neovim on this box will not start, and that is why one field moved

Homebrew's `neovim` 0.12.5 is installed and **cannot be launched**: it links
`libtree-sitter.0.26.dylib`, Homebrew has upgraded `tree-sitter` to 0.27.0, and
nothing relinked neovim, so `nvim --version` dies in dyld before `main`. The
capture therefore used the **official self-contained `nvim-macos-arm64` release
tarball for v0.12.5**, unpacked in scratch — the same NVIM version, a different
build of it, and nothing under `/opt/homebrew` was touched.

That is the whole of the one extra field. Neovim composes `clientInfo.version`
from its build stamp; the official release tarball sets `NVIM_VERSION_BUILD`
from the tag and Homebrew leaves it empty, so the same editor reports
`0.12.5+v0.12.5` where le08 recorded `0.12.5`. No server answer moved with it.

**Cold start reorders the first publish.** The very first capture on a cold
server put the initial `publishDiagnostics` *after* both `semanticTokens`
round-trips; three warm runs are byte-identical to each other and carry le08's
ordering, and the warm one is what is committed. `clients/nvim/README.md`'s
"three byte-identical files" holds for warm runs and does not describe the
first one.

### Three driver traps, one per pty client, each of which cost a run

The two pty drivers are not committed — they are scaffolding, and the
transcript is the artifact — so these belong here and in the client READMEs.

1. **helix: the pty must be DRAINED, not merely sized.** The documented
   `TIOCSWINSZ` is necessary and not sufficient. helix redraws the whole screen
   on every keystroke; with no reader on the master side the pty buffer fills,
   helix blocks in `write()` and stops consuming keys, and the session records
   **startup only** — 5 records, no hover, no `didChange`, and a driver that
   exits 0. Read continuously from a thread.
2. **helix: `i` and `x` must leave in ONE `write()`.** Typed 150 ms apart,
   entering insert mode fires `signatureHelp` at column 8 *before* the edit
   lands, and the transcript rotates two rungs against le08's and shifts that
   request's position by one column. One write reproduces le08's order exactly
   and makes the diff header-only. Note this is the opposite of facsimile's
   rule, and for a different reason: facsimile coalesces a buffered burst into
   one flush, helix does not.
3. **facsimile: `// EOF` is a VIRTUAL line, and touching it makes it real.**
   `fac` draws a `// EOF` sentinel below the last line of the buffer. Moving
   the cursor onto it **materializes it as document text**. After the backspace
   that repairs the broken file the cursor sits at the start of the last real
   line, so a RIGHT arrow used as the debounce-flush key wraps onto the
   sentinel and the session records a third `didChange` whose text ends
   `}\n// EOF`, with the republish that follows it. Use a flush key that
   cannot cross the last line; `ctrl-home` works.

Everything `clients/facsimile/README.md` already records held at this pin and
all of it was load-bearing: one key per `write()` more than the 0.5 s
`sync_delay` apart, a non-edit key after each edit to give the loop the
iteration its debounce needs, `;` rather than a word character so no completion
popup opens, and `-w <workspace>` so no absolute path survives the elision.

### The VS Code lane at tl03

`VSCODE_CLI=1` was set, per le08, and this run was **not** the silent no-op
that flag prevents: the transcript moved to pin `a7f517e`, which is the only
proof that matters. The capture is not byte-reproducible, so the claim is the
method multiset against le08's:

- **Every test-driven rung has an identical count** — `didOpen` 2, `hover` 1,
  `formatting` 1, `publishDiagnostics` 2, `semanticTokens/full` 2,
  `semanticTokens/range` 1, `documentSymbol` 3, `inlayHint` 5, and
  `initialize` / `initialized` / `shutdown` / `exit` / `$/setTrace` 1 each.
- **Exactly one rung moved, and it is a background one**: `codeAction` 9 → 8,
  with its response. 55 → 53 records. That is the variance this file predicts.
- Across three consecutive runs here the multiset is identical and the record
  count is a constant **53**, where le08 measured 56 / 54 / 58. Runs 2 and 3
  are byte-identical; run 1 differs only by `inlayHint` and `documentSymbol`
  swapping places.

`clientInfo.version` is `1.120.0`, unchanged from le08 — the same VS Code
build drove both captures. It is also, by luck, the last VS Code that ships the
`Contents/MacOS/Electron` alias `@vscode/test-electron` 2.5.2 hardcodes, so the
`WOLF_VSCODE_EXECUTABLE` path in `clients/vscode/README.md` still resolves
here; the `code` CLI is not on `PATH` and is not needed.

### One claim in `clients/helix/README.md` is wrong, and this is the measurement

That file says helix "never sends `shutdown`/`exit`", verified across `:q`,
`:qa` and `:q!`. In three consecutive `:q!` captures here, **one recorded a
`shutdown` request** as a twentieth record; the other two ended at the
`formatting` response, which is le08's shape and the one committed. So helix
does send `shutdown` and usually kills the server before the frame can be
read — a race, not an absence. Filed as **wolf-lsp#17**; the committed
transcript is unaffected.

## THE SIX CAPTURED SMOKES AT le08: ALL SIX, AND THE OBLIGATION WAS CLOSED THERE

This obligation has been owed since le01 and named by this file every
sprint since. The captured smokes are the transcripts no script decided (a
real editor's real traffic), so they cannot be re-recorded, only re-CAPTURED by
driving that editor again. At le06 all six sat at pin `70bdd35`; at le07 five
were driven and facsimile was left as a measured red; at le08 all six were
driven at `6ade878`. `lspconf replay` now prints no SKIP line at all: 75
transcripts, zero skipped, where le06 skipped six and le07 skipped one.

| smoke | driven at le08? | how, and what moved |
|---|---|---|
| **nvim** | **RE-CAPTURED** | `nvim --headless` with the documented shim, NVIM **v0.12.5**, 7/7 `smoke.lua` assertions passing while recording. 33 records, **header-only** diff against le07's — bodies byte-identical, so the real editor's real traffic is unchanged at the new pin. Profile unchanged since le07's re-derivation. |
| **fackr** | **RE-CAPTURED** | `cargo test lsp::smoke_wolf::wolf_lsp_corpus_session` in a clean clone at `496c7e2` with `patches/wolf-integration.diff` applied — the series still applies cleanly. 20 records, **header-only**. The user's own fackr worktree was never touched. |
| **helix** | **RE-CAPTURED** | Driven through a pty, helix **25.07.1**, config dropped into a throwaway `XDG_CONFIG_HOME` (the shipped `languages.toml` is what makes `hx --health wolf` resolve the server). 20 records, **header-only**. One driver detail worth keeping: `Space s` opens the symbol PICKER and an open picker swallows the next keys, so the `codeAction` rung vanishes unless the driver sends `Esc` between the two space-mode bindings. |
| **emacs** | **RE-CAPTURED** | `emacs --batch -l clients/emacs/tests/server-test.el`, GNU Emacs **31.1** with built-in eglot **1.24.31**, the suite passing while recording. 24 records, **header-only**. |
| **vscode** | **RE-CAPTURED** | The extension's own test runner against the installed VS Code, **16/16**. Two things measured here, both in `clients/vscode/README.md`: `VSCODE_CLI=1` is **mandatory on macOS** or the lane is a silent no-op (below), and this capture is **not byte-reproducible** (below). |
| **facsimile** | **RE-CAPTURED — and le07's red is withdrawn, not narrowed** | Driven through a pty, `fac` **v0.35.0**. 16 records, **rung for rung identical to the `70bdd35` session**, including BOTH `didChange` rungs and the break/fix round trip le07 reported as unrecordable. Three consecutive runs produce three **byte-identical** transcripts. See below. |

### facsimile: what le07 measured, and what was actually true

Two client-side reasons the session could not be reproduced were recorded at
le07. The first was real and remains true. The second was a wrong conclusion
from a right measurement, and it is withdrawn here.

1. The documented key sequence was stale, and that part stands. At
   `70bdd35` the server did not advertise `completionProvider`; at `982f857`
   and after, it does, and facsimile PR #5 routes on the `initialize` reply,
   so a WORD character now opens a completion popup and every key after it is
   interpreted against a popup that did not exist when the sequence was
   written. The fix is one character wide: break the file with `;` instead of
   a letter. It is not a word character, it produces a clean `E0002`, and
   it is what the nvim and helix smokes already use.

2. "facsimile sends exactly one `didChange` per session, and then stops" is
   FALSE. The le07 probe (five edits three seconds apart) really did produce
   zero notifications, so the measurement was sound; the conclusion drawn from
   it was wrong, and it was about to become a permanent client limitation in
   this file. The mechanism, read out of facsimile's source at `a121ab3` and
   then confirmed on the wire:

   - The flush precedes a BLOCKING read. `app/main.f90:800` calls
     `flush_pending_document_changes` once per main-loop iteration and the very
     next statement is `get_key_input`, which blocks. The debounce check runs
     microseconds after the edit that set `last_change_time`, declines, and the
     loop then parks in the read. A pending change is flushed when the NEXT KEY
     ARRIVES; nothing wakes the loop when the timer expires. An
     edit followed by silence is never sent, however long a driver waits.
   - A buffered burst is coalesced into ONE iteration. The loop after
     `get_key_input` drains every keystroke already buffered
     ("fast typing, paste, or a consumer that fell behind"). A driver that
     writes its key sequence in one `write()` gets one flush no matter how
     many edits it contains, which is what le07 saw.

   So the rule is type, do not paste: one key per `write()`, more than
   `sync_delay` (0.5 s) between them, and a harmless NON-EDIT key after each
   edit to give the loop the iteration in which the debounce can expire. With
   that, the full session records. A third trap cost a run:
   facsimile's `Home` is a SMART home that lands on the first non-blank
   column, so a driver assuming column 0 hovers the `=` and gets `null`.

   Assertions ran against the recording before it was committed, the rule
   the other five smokes follow: the method sequence matches the `70bdd35`
   capture rung for rung, the open publish is clean, the break publish is
   one `E0002`, the fix publish is clean again, hover answers
   `who: str`, `documentSymbol` answers `main`, `formatting` answers `[]`, and
   no server→client request appears.

   What this does NOT change: every constraint in
   [`SERVER-CONSTRAINTS.md`](SERVER-CONSTRAINTS.md) still holds. `handle_request`
   is still an empty stub, there is still no `shutdown`/`exit`, still no
   `$/cancelRequest`, still no `\uXXXX` decoding. Re-verified in the source at
   le08. And `didChange` still carries `"version": 1`, now measured on the
   wire at le08: two distinct edits, two notifications, both version 1.

### The VS Code lane: two properties measured at le08

`VSCODE_CLI=1` is mandatory on macOS, and without it the lane looks like it
worked. `runTest.ts` hands the extension host a `PATH` with the capture
shim's directory first, which is the entire capture mechanism. But VS Code,
launched as a bare Electron binary instead of through its `code` CLI, resolves
the user's LOGIN-SHELL environment in its main process and REPLACES `PATH` with
it, dropping the shim before any extension runs. Measured: the shim's own log
recorded zero invocations while the suite reported 16/16 passing and
printed the correct pinned version, because the real `wolf` on the login `PATH`
answered every probe and served the session. Tests pass, no transcript is
written, `git status` stays clean. That is the third instance in this lane of a
green tick over a no-op, after the two found at le07.

The vscode capture is NOT byte-reproducible, and that is a client property.
`clients/nvim/README.md` records that nvim, recorded three times, produces three
byte-identical files. VS Code does not: three consecutive runs at le08, all
16/16, produced 56, 54 and 58 records. The varying rungs are the ones VS
Code fires on its own timers (`documentSymbol` for the outline, `codeAction`
for the lightbulb, `inlayHint` on scroll), and every test-driven rung
(`didOpen`, `hover`, `formatting`, `publishDiagnostics`, `semanticTokens/*`) has
an identical count across all three. Compare the method multiset. The byte
count varies, so a re-capture differing by a background rung is expected; one
that loses a test-driven rung is a regression.

### The two repairs that lit the VS Code lane

`release-check 3b` has been green since le06, but the VS Code lane behind it
was not: its server half skipped on every run, and the skip looked like an
ordinary "no toolchain at the pin".

1. `src/test/suite/extension.test.ts` compared the wrong string. It matched
   the WHOLE of `wolf --version` against `PIN.version`, but `wolf --version`
   prints two lines (the version, then the lupin pairing) and
   `vendor/upstream/PIN` records the first line, by its own definition. So
   the comparison could never succeed, and this lane had skipped on every pin
   since the day the second line was added, never on the stale binary the
   check exists to catch. It was found at le07 because the skip
   message printed two strings whose first lines were equal.
2. `@vscode/test-electron` 2.5.2 cannot launch a current VS Code on macOS.
   Its darwin branch hardcodes `Visual Studio Code.app/Contents/MacOS/Electron`
   and VS Code stopped shipping that alias after 1.120: the 1.136.1 bundle it
   downloads today contains only `.../MacOS/Code`, so the spawn dies ENOENT
   before a test runs. Symlinking the name back invalidates
   the bundle signature and macOS SIGKILLs the process. Linux resolves a `code`
   script by a different branch, which is why CI never saw it. A
   `WOLF_VSCODE_EXECUTABLE` env override was added to `src/test/runTest.ts` at
   le07 so the lane can run against an installed VS Code; the real repair is a
   dependency bump once upstream handles the rename.

A third detail is recording-only and not committed: VS Code recomputes `PATH`
from the login shell on macOS, which drops the capture shim. `VSCODE_CLI=1` in
the environment suppresses that, and is what let the proxy see the session.

wolf-lsp#7 is CLOSED. Two captured transcripts that leaked a developer's home
directory and could not be re-recorded were waived at le06: `vscode/smoke.jsonl`
seq 39 (a `codeAction` `edit.changes` KEY, captured on a linux box, recorded at
le06 as un-re-capturable from the macOS development machine) and `emacs/smoke.jsonl` seq 1 (a
`workspaceFolders[0].name` tilde). Both re-captures are clean, and the
exhaustive waiver in `tests/client_recorded.rs` is now empty. The test's
own retirement clause ("a waived file that stops leaking fails this test too")
forced the cleanup.

### What the rows still do NOT claim

The six captured rows below are re-stamped from local captures at tl03
(2026-09-12, pin `a7f517e`), on **one host, darwin arm64**. The CAPTURE is
that one host's and cannot be more: driving six real editors needs those six
editors on the machine, and no CI runner here has them.

**The REPLAY of those captures is a three-OS claim, and it is made from CI.**
Run `34670147485` on branch `tl03` replays all six on every tier-1 runner —
`server lane (ubuntu-latest)`, `(macos-latest)` and `(windows-latest)`, each
printing the same six lines in its *Conformance replay (server-dependent)*
step:

```
ok  emacs/smoke — 10 record(s) matched
ok  fackr/smoke — 9 record(s) matched
ok  facsimile/smoke — 7 record(s) matched
ok  helix/smoke — 9 record(s) matched
ok  nvim/smoke — 15 record(s) matched
ok  vscode/smoke — 25 record(s) matched
```

Keep the two apart. "This editor's real traffic at this pin" is one host's
measurement. "The server answers that traffic identically on three OSes" is
CI's, and D35 / `release-check 3d` want the second — which is now satisfied for
the captured half as well as the scripted one. D35 and `release-check 3d` want the three-OS claim made from CI,
and a local run cannot make it. `server-lane` was measured green on all three
tier-1 OSes on le06's branch; the row to re-stamp from is still a merge
commit's run.

## The three tiers

| Tier | What "supported" means | How it is verified |
|---|---|---|
| **T1 — automated protocol smoke** | We ship and version a client, or we own its source. A real recorded session exists and replays against a live server. | Recorded transcript + `lspconf onetruth` under that client's profile, plus a CI job that loads the real editor |
| **T2 — automated config check** | We ship a config fragment or a thin extension. Base LSP only. | The config parses / the extension builds, **in CI, by the editor's own tooling**. Protocol behaviour is not exercised by that lane |
| **T3 — documented** | A working recipe. No shipped artefact, best effort. | A human follows the doc on a clean machine once per release and stamps the row |

## The rows

| editor | tier | CI job | evidence | last verified |
|---|---|---|---|---|
| [fackr](../clients/fackr/README.md) | **T1** | `server-lane` (glob fixed at le06) | `transcripts/fackr/smoke` · `profiles/fackr.json` (`fackr@496c7e2`) | **2026-10-21, pin `9da7bdc`** (tl31, as tl27 at `85dab5d`: tl26's capture replayed at this pin and restamped, not re-captured; 9 records matched). **Captured 2026-10-19 at pin `72de141`, fackr 1.2.1 at `496c7e2` + the series, on the CachyOS host (linux x86-64)** — RE-CAPTURED at tl26; header-only, three runs byte-identical. (tl03: 2026-09-12, `a7f517e`, darwin arm64.) |
| [facsimile](../clients/facsimile/README.md) | **T1** | `server-lane` (glob fixed at le06) | `transcripts/facsimile/smoke` · `profiles/facsimile.json` (`facsimile@1242ffa`) | **2026-10-21, pin `9da7bdc`** (tl31, as tl27 at `85dab5d`: tl26's capture replayed at this pin and restamped, not re-captured; 7 records matched). **Captured 2026-10-19 at pin `72de141`, fac v0.35.0 (`fpm`, `a121ab3`), on the CachyOS host (linux x86-64)** — RE-CAPTURED at tl26, rung for rung; header-only. (tl03: 2026-09-12, `a7f517e`, darwin arm64.) |
| [Neovim](../clients/nvim/README.md) | **T1** | `nvim-plugin` (3 OS, 14 cases) | `transcripts/nvim/smoke` · `profiles/nvim.json` (`neovim@v0.12.5`) | **2026-10-21, pin `9da7bdc`** (tl31, as tl27 at `85dab5d`: tl26's capture replayed at this pin and restamped, not re-captured; 15 records matched). **Captured 2026-10-19 at pin `72de141`, NVIM v0.12.5, on the CachyOS host (linux x86-64)** — RE-CAPTURED at tl26; 7/7, four runs byte-identical. Header **plus `didChangeWatchedFiles.dynamicRegistration` `true` → `false`**, which linux NVIM declares (host, not server; see tl26 above). (tl03: 2026-09-12, `a7f517e`, darwin arm64.) |
| [VS Code](../clients/vscode/README.md) | **T1** | `vscode-extension` (ubuntu, 16 cases; the 6 server cases run in CI since wolf-lsp#47, with no display since #48) | `transcripts/vscode/smoke` · `profiles/vscode.json` (`vscode@df53daa`) | **2026-10-21, pin `9da7bdc`** (tl31, as tl27 at `85dab5d`: tl26's capture replayed at this pin and restamped, not re-captured; 30 records matched). **Captured 2026-10-19 at pin `72de141`, VS Code 1.136.1, on the CachyOS host (linux x86-64) with no display (`--ozone-platform=headless`)** — RE-CAPTURED at tl26; 16/16 on three runs. Method multiset: every test-driven rung identical; background `$/setTrace`, `codeAction` and one `$/cancelRequest` moved (see tl26 above). (tl03: 2026-09-12, `a7f517e`, 1.120.0, darwin arm64.) |
| [Helix](../clients/helix/README.md) | **T2** | `helix-config` (3 OS) + `config-check` | `clients/helix/languages.toml` parsed by `hx --health`; `transcripts/helix/smoke` · `profiles/helix.json` (`helix@25.07.1`) | **2026-10-21, pin `9da7bdc`** (tl31, as tl27 at `85dab5d`: tl26's capture replayed at this pin and restamped, not re-captured; 9 records matched). **Captured 2026-10-19 at pin `72de141`, helix 25.07.1 (`4746c276` build), on the CachyOS host (linux x86-64)** — RE-CAPTURED at tl26; header plus `clientInfo.version`'s build hash, three runs byte-identical. (tl03: 2026-09-12, `a7f517e`, darwin arm64.) One row-adjacent correction: this client DOES sometimes send `shutdown` (wolf-lsp#17); since tl17 `replay` accepts that trailing `shutdown` for helix alone and names the shape (ruling #38). |
| [Emacs (eglot)](../clients/emacs/README.md) | **T2** | `emacs-mode` (3 OS, 9 cases) + `emacs-check` | `clients/emacs/wolf-mode.el` loaded by `emacs --batch`; `transcripts/emacs/smoke` · `profiles/emacs.json` (`emacs@31.1`, eglot 1.24.31) | **2026-10-21, pin `9da7bdc`** (tl31, as tl27 at `85dab5d`: tl26's capture replayed at this pin and restamped, not re-captured; 10 records matched). **Captured 2026-10-19 at pin `72de141`, GNU Emacs 31.1 (eglot 1.24.31), on the CachyOS host (linux x86-64)** — RE-CAPTURED at tl26; header-only, three runs byte-identical. (tl03: 2026-09-12, `a7f517e`, darwin arm64.) |
| [Zed](../clients/zed/README.md) | **T2** | `zed-extension` (wasm build) + `config-check` | wasm component builds; config statically checked | **wasm build: 2026-08-10.** **Manual run: NEVER — see below.** Config re-checked at pin `a7f517e` (tl02). |
| [JetBrains (LSP4IJ)](../clients/jetbrains/README.md) | **T3** | *(none, by design)* | a written recipe | **NEVER — see below** |
| [yew](../clients/yew/README.md) | **T3** | `config-check` (static: the row, no `wolfi`, README verbatim) | `clients/yew/init.fl`; a hand-driven pty session (ye01) | **2026-10-05, wolf 0.2.23 (`8edac3e`, darwin arm64 archive `92c918f2…`), yew `1.0.0-dev` at sagitta `d52f24d5`.** Walked by hand on the macOS development machine by ye01. Without the row, yew starts no server (`no LSP server configured for wolf`). With it: `initialize` → utf-8 → `didOpen` (`languageId: wolf`) → one E0401 published and listed → `shutdown`/`exit`. No transcript or profile is committed. |
| Emacs (lsp-mode) | **T3** | *(none)* | a three-line `lsp-register-client` snippet in `clients/emacs/README.md` | **NEVER — no `lsp-mode` on any machine this repo runs on** |

### The two rows with no stamp, spelled out

Zed has never been run. CI cannot run it: Zed's dev-extension install is a GUI
action (`zed::InstallDevExtension`); its CLI has no `--install-extension` and no
`--dev-extension` flag, and `auto_install_extensions` in `settings.json` covers
published extensions by id and not dev extensions. Nobody has run it by hand
either, because no machine this repository has run on has had Zed installed. So
`profiles/zed.json` and `transcripts/zed/smoke.jsonl` are owed, `lspconf
profiles` names `zed` on every run, and the T2 claim rests on "the wasm builds
and the config is statically consistent". Inventing a profile to shorten that
list is forbidden (`profiles/README.md`), because a fabricated profile produces
a green lane for a client nobody checked.

JetBrains has never been walked end-to-end, for the same reason: no
JetBrains IDE is installed anywhere this repository runs. The recipe was written
from the vendor and LSP4IJ documentation and is unexercised. Per the staleness
rule below, that row renders as *unverified* and will keep doing so until
someone follows it on a clean machine and stamps it.

## Staleness, and why the table can be trusted between releases

A T3 row whose stamp is older than the current release renders as *unverified*.
The table states its own age, so it does not rely on a maintainer remembering
which rows were re-walked. `NEVER` is the value for a row that has never been
walked at all, and it is used above where no date was earned.

A capability profile is stamped with the client version it was read from,
and a profile older than the client it claims to describe is flagged by the same
mechanism. `lspconf profiles` prints the provenance of every profile on every
run (`derived from helix@25.07.1`), and validation *refuses* a `derived` profile
missing its repository, commit or date, which is the shape a fiction would take.

T1 and T2 rows do not depend on anyone's memory, which is what their CI column
is for: their claim is re-checked on every push, and a stale row turns the
build red.

## Maintenance policy

The tier is a promise about maintenance effort, and a promise nobody is paying
for should change.

- T1 breakage blocks a client release. These are daily drivers and the
  editors the book tells readers to use. ls07's release checklist reads this
  file and refuses on a red T1 row.
- T2 breakage files an issue and does not block. A T2 row that stays red
  across two releases is demoted to T3, and the demotion is recorded in
  this file with its date and its reason.
- T3 is docs only. Verified by hand at release time, never gating.

### Promotion

Written down so the table can grow without argument:

- An editor reaches T2 when its config is machine-checkable in CI, by the
  editor's own tooling where that is possible (`hx --health`,
  `emacs --batch`), and by a build of the artefact where it is not (Zed's wasm).
- An editor reaches T1 when a real client session can be recorded and
  replayed headlessly, and `lspconf onetruth` runs under that client's derived
  profile.

Adding an editor to the matrix is a PR that must include its verification lane
at the claimed tier. A row with no lane is a T3 row, with no exceptions: a row
without a lane is the artefact this file exists to prevent.

### Deltas from ls06, recorded here as well as in the campaign closeout

- Emacs was promoted from T3 to T2. ls06 §3 files Emacs under "doc tier,
  verified by a human at release time". Its config turned out to be
  machine-checkable in CI (`emacs --batch` loading `clients/emacs/wolf-mode.el`
  with nine ERT assertions and no `wolf` binary), which is the promotion rule's
  own criterion for T2. Understating a row that a green CI lane verifies would
  make the table lie in the other direction about what is maintained.
- Emacs is *not* promoted to T1, although half the criterion is
  met: a real 23-record eglot session was recorded
  (`transcripts/emacs/smoke.jsonl`) and a profile derived from it. The other
  half, replayed headlessly in CI, is not met, for the same reason it is not
  met for any T1 row today: no published `wolf` artifact matches the current
  pin, so `server-lane` is dark everywhere. (wolf-lang now releases: v0.1.0
  "wolfgang", tagged at `94aa69d`. But the pin has moved past it; the lane
  lights when a release lands at, or the pin returns to, a published sha.)
- `emacs` was added to `profiles::REAL_CLIENTS`, which ls01 §4 fixed at six
  clients. A tracked client whose profile nothing watches for staleness is the
  gap that list exists to close.
- Zed's build target is `wasm32-wasip2`, not `wasm32-wasip1`. ls06 §2 names
  wasip1; Zed's `extension_builder.rs` pins
  `const RUST_TARGET: &str = "wasm32-wasip2"`.
- Helix's `[[grammar]]` block and Zed's `[grammars.wolf]` are LIVE as of
  le02, re-pinned at le04 to tree-sitter-wolf rev `bba5274` (the le04
  branch head, with the `\u{…}` escape bounded at one to six hex digits per
  v0.2.1's `UNI_ESC`; the integrator re-pins on merge/tag), and `config-check`
  now holds the two spellings of the rev equal. They shipped commented out while
  `tree-sitter-wolf` was an empty scaffold: helix only got noisy at startup,
  but Zed builds every grammar named in the manifest at install time, so a
  block pointing at an empty repo failed the install and took the language
  server down with it. That hazard is why the pin points at a rev with a
  committed, CI-verified `src/parser.c`. le02 also added `grammar = "wolf"` and
  `highlights.scm` to `clients/zed/languages/wolf/`, and helix users copy
  tree-sitter-wolf's `queries/*.scm` to `runtime/queries/wolf/`.
- The sprint's helix acceptance test was exercised and reverted. A fragment
  with a TOML syntax error turns `cargo xtask helix-health` red (4 problems,
  exit 1); adding `language-servers` to the `wolfi` block turns both
  `helix-health` and `config-check` red; dropping one keyword from
  `wolf-mode.el` turns `emacs-check` red; a live `[grammars.wolf]` table turns
  `config-check` red. All four reverted green.

## What the server serves, and which transcript pins it per client (s133)

The tier table says how each EDITOR is verified; this one says which
CAPABILITIES the pinned server answers, and names the transcript that pins the
answer's shape under each maintained client's own declarations. A row here is
served on merit: the server does not consult the client's capability
document to decide whether to answer, only to decide the SHAPE (`linkSupport`,
`workspaceEdit.documentChanges`). "not served" rows answer `-32601`
(`transcripts/lifecycle/unknown-method`).

| capability | state | evidence per client | CI job |
|---|---|---|---|
| diagnostics, hover, documentSymbol, formatting, codeAction | served (s52) | `transcripts/{diagnostics,requests}/*`; hover's TYPE DISPLAY additionally pinned at le07 by `transcripts/requests/hover-byte` — the surface v0.2.4's `byte` type actually moved — and at le08 by `transcripts/requests/hover-net-wait`, which found the two builtin namespaces ASYMMETRIC: hover on a builtin TYPE name answers `null`, hover on a builtin FUNCTION name answers the type of the call it heads (`net_wait` → `List[int] ! {io}`, the error row included, over the whole call expression). Not a signature: no parameter names, no arity, no clause prose | `server-lane` |
| completion | **served (s122), and pinned by a transcript for the first time at le07** — with two findings. **(1) It offers no builtin TYPE name at all.** In type position (inside `List[byte]`'s argument, the one place a type is the only legal completion) the answer is the locals in scope, the file's functions, and all FIFTY reserved keywords — and not `byte`, `int`, `str` or `bool`. A user annotating a type in any editor is offered `while` and `spawn` and never the type they are annotating with. **(2) `.` is advertised and answers nothing.** The server declares `completionProvider.triggerCharacters: ["."]`, so every client fires a request on every dot, and member completion returns an EMPTY list. Both are upstream; the transcript records the item set whole so a fix shows as a diff. **le08 widened finding (1) and gave it a number.** It is not that builtin TYPES are missing from completion — it is that the PRELUDE IS MISSING ENTIRELY. Measured by set intersection against the pin's own `prelude.rs` rather than by reading the list: of the **90** names in `PRELUDE` and the **17** in `BUILTIN_TYPES`, the call-position answer offers **zero and zero**. `print` is not offered; `net_listen` is not offered in a document that calls it twice above the cursor. That is also the explanation for a non-event — s137 added five names to `PRELUDE` and `completion-byte` re-recorded header-only, because the surface that would have shown them does not exist. Finding (2) restated at le08 on a `List[int]` that demonstrably has a `len`, through `?` and without it: still empty both ways. **And the row itself was the bug this file exists to prevent**: it cited `transcripts/requests/*` from s133 while NO transcript had ever sent `textDocument/completion` — the word appeared only inside `initialize` capability blocks. | `transcripts/requests/completion-byte`, `transcripts/requests/completion-s137` | `server-lane` |
| `textDocument/definition` | **served (s133)** — `LocationLink[]` to fackr, facsimile, nvim, vscode, emacs (they declare `linkSupport`), `Location[]` to helix | `transcripts/navigation/definition-<client>.jsonl` | `server-lane` |
| `textDocument/references` | **served (s133)** — package-wide, `includeDeclaration` honored, (file, offset) order | `transcripts/navigation/references-<client>.jsonl` | `server-lane` |
| `textDocument/rename` + `prepareRename` | **served (s133)** — `documentChanges` to fackr, facsimile, vscode, helix, emacs, the `changes` map to nvim; refusals by name as `-32803` (`docs/COMPAT.md`) | `transcripts/navigation/rename-<client>.jsonl` | `server-lane` |
| `textDocument/signatureHelp` | **served (s134, at the pin since le06)** — the declared parameters with label offsets, the active parameter by commas, the return type, the `///` doc as markdown to fackr, nvim, vscode, helix, emacs (they list it) and plain text to facsimile (declares no `signatureHelp` at all and asks anyway — answered on merit) | `transcripts/annotate/signatureHelp-<client>.jsonl` | `server-lane` |
| `textDocument/semanticTokens/full` + `/range` | **served (s134, at the pin since le06)** — a closed legend of eight types (`namespace type parameter variable property enumMember function keyword`) and two modifiers (`declaration readonly`), columns in the negotiated encoding; no delta (`-32601` by name) | `transcripts/annotate/semanticTokens-<client>.jsonl` | `server-lane` |
| `textDocument/inlayHint` | **served (s134, at the pin since le06)** — inferred binder types, parameter names at resolved calls; each class off through `initializationOptions.inlayHints.{types,parameterNames}`; whether hints SHOW is the client's toggle (off by default in nvim and helix, a setting in vscode) | `transcripts/annotate/inlayHint-<client>.jsonl` | `server-lane` |
| semantic-token deltas, type definition, workspace symbols, range formatting, pull diagnostics | not served | `transcripts/lifecycle/unknown-method.jsonl` | `server-lane` |

The s134 rows are pinned evidence as of le06. They were recorded against
the wolf-lang `s134` BRANCH binary (a stamped build printing the pinned
string, via `WOLF_BIN`, the pin UNMOVED, the same posture le04 took for
s133's navigation set), and they predicted a header-only diff at the re-pin.
Measured: all eighteen `annotate/*` files re-recorded at `3befc3e` with one
changed line, and the `initialize` answer still lists
`signatureHelpProvider`, `semanticTokensProvider` and `inlayHintProvider`.
`lifecycle/unknown-method` stays targeted at what is still absent
(`typeDefinition`, `semanticTokens/full/delta`), because a probe of a served
method proves nothing. The same held for s133's eighteen `navigation/*` files
at le05, which is now two consecutive branch-recorded sets that re-pinned
without moving.

Where the annotations stop is the CLIENT. The vscode extension contributes
`semanticTokenScopes` as of le06, so the server's eight token types and two
modifiers fall back to scopes a theme already colours instead of to nothing.
nvim's and helix's inlay hints stay off by default, which is each editor's own
default (`vim.lsp.inlay_hint.enable()` is opt-in; helix's `inlay-hints` display
setting is off) and not a gap in this repository; neither is turned on for a
user here.

A client's own gate can hide a served row, and facsimile's no longer does. At
le04 facsimile's static capability table (`caps(CAP_…)`) was recorded as
declining definition/references/rename before asking the server, and as
declaring `linkSupport: true` while parsing only `Location[]`; both were filed
as FortranGoingOnForty/facsimile#4. That issue is closed by facsimile PR #5
(merge `2f5d5f4`, in trunk `a121ab3` / v0.35.0). Routing now reads the
server's own advertised capabilities, the `supports_*` fields in
`lsp_server_manager_module.f90`, filled from the `initialize` reply and
consulted by `server_serves()`; the static table is demoted to the floor used
before that reply arrives, so it can no longer gate off something the running
server does serve. `definition_target()` parses `LocationLink` (preferring
`targetSelectionRange`) as well as `Location`, and the completion popup reads
a bare `CompletionItem[]` as well as a `CompletionList`. All three navigation
rows are reachable in that editor now, and not only answerable by the server.

## What no tier gets, on any editor

Every row configures the same binary, `wolf lsp` (D34), which is why a config
tier is viable at all. So:

- Semantic tokens and inlay hints appear in no editor's config here. Both
  are s134's rungs (definition, references and rename were s133's, and are
  served; see the table above). A client contributing UI for a
  capability the server does not serve produces an editor that looks broken.
- No editor post-processes a diagnostic (D22). The compiler's diagnostics
  are the reviewed artifact; a client that remapped a severity or rewrote a
  message would become a second, unreviewed authority on what the compiler said.
- `.wolfi` is attached to no language server anywhere. `wolfi` v0 is a
  binary format and `wolf lsp` discovers modules by `.lu` alone (D32). Four
  clients reached that ruling independently, and `cargo xtask config-check`
  now fails the build if any of them stops honouring it.
- Syntax highlighting is uneven, but the tree-sitter gap is closed. Neovim
  and VS Code have non-tree-sitter highlighters (`syntax/wolf.vim`,
  `.tmLanguage.json`). Helix and Zed highlight through tree-sitter only; since
  le02 `wolffe-lang/tree-sitter-wolf` holds the real grammar (f-string
  interpolation as expression nodes, corpus-gated at zero ERRORs, and since
  le03 char literals, D63 binder groups and struct patterns, with the
  wolf-lang corpus gate at 443 files / zero ERRORs) and both
  clients' grammar blocks are live, so a `.lu` buffer in Helix or Zed highlights
  once the pinned rev is fetched/installed. Emacs still gets keywords, types
  and doc comments from font-lock, and nothing more.

## Which encodings the real clients reach

The derived profiles are what make wolf's position-encoding preference
(utf-8 → utf-16 → utf-32) testable, and `lspconf onetruth` runs every
sample under every one of them.

| client | declares | negotiates |
|---|---|---|
| fackr | `["utf-32"]` | utf-32 |
| facsimile | `["utf-16"]` | utf-16 |
| VS Code | `["utf-16"]` (hardcoded; **throws** on any other answer) | utf-16 |
| Neovim | `["utf-8", "utf-16", "utf-32"]` | utf-8 |
| Helix | `["utf-8", "utf-32", "utf-16"]` | utf-8 |
| Emacs (eglot) | `["utf-32", "utf-8", "utf-16"]` | utf-8 |
| Zed | *unknown — no session recorded* | *unknown* |

Emacs is the interesting addition: eglot offers utf-32 first, and wolf still
answers utf-8. That is the first client whose own first preference the server
declines, so it is the one that would notice if the server ever started honouring
client order instead of its own.
