# Changelog

## Unreleased

- **The fuzz oracles no longer read an older publish as the answer to a save**
  (wolf-lsp#72). The server publishes 100 ms after an edit. When an edit storm
  paused that long, the publish it left behind was taken for the next save's,
  and an exact undo looked like leaked state. The harness now waits for one
  answered request before it saves, drops what was published until then, and
  refuses a publish that names an older version. The server was not at fault.

## 2026-12-06 — references from an imported module, pin 0.2.45

**Pinned to published wolf 0.2.45** (`0c12ede`). It includes upstream
`70b69150`, which discovers an imported module's package on disk when its
importer is closed. Previously sibling imports could fail when that module
was treated as its own entry, leaving enum variants and other type-dependent
members without references. There is no client-side lookup or server patch here.

Four new stdio conformance rows cover variant declarations, constructors,
patterns, and seven open module tabs with the root closed. They failed at
0.2.42 before the pin moved; the importer-open control already passed.

The acquired Darwin arm64 archive matches the release API's SHA256, checked
with two hash tools. All seventeen samples and the grammar are unchanged.
The anchor set gains 17 keys, losing and retargeting none; the prelude gains
18 functions, losing no names and adding no type.

**74 scripted transcripts re-recorded**, all header-only. **Six retained
editor captures replayed record for record before header restamping**;
none was recaptured. All 80 replay against the new release. Generated editor
pins and compatibility statements now name 0.2.45. Other hosts and editor
packaging remain separate verification targets, not claims from this replay.

## 2026-12-01 — the pin at 0.2.42

**Pinned to wolf 0.2.42** (`95e4053`, release 462649415), one release. All five
release assets were acquired by digest, each digest read twice against the
release API and each download hashed twice, and the linux x64 and darwin arm64
archives hashed member by member. It is the release, never wolf-lang's trunk.
The bundled std is wolf-std `d58f9e1c`; the pairing is lupin 0.1.63.

Two vendored spec files moved:
- `prelude.json` gains one name (249), `os_hostname`, a function no client
  lists; there is no new type (`type-names: 18 painted, 10 unpainted, 27
  candidates`).
- `anchors.json` gains one key, `os.hostname` (755, 0 dropped, 0 retargeted).

`grammar.ebnf` does not move, and neither do the server crates.

**74 scripted transcripts re-recorded**, every one by its header alone.
**Captured smokes**: all six replayed record for record and restamped.

Replay 80 of 80, onetruth 17 × 9. The compatibility statement moves to
`0.2.42` for every client. Record: `docs/PIN-0242.md`.

## 2026-11-26 — the pin at 0.2.41

**Pinned to wolf 0.2.41** (`0261597`, release 458496472), five releases in one
move. All five release assets were acquired by digest, each digest read twice
against the release API and each download hashed twice, and the linux x64 and
darwin arm64 archives hashed member by member. It is the release, never
wolf-lang's trunk. The bundled std is wolf-std `32a1cd06`; the pairing is
lupin 0.1.63.

Three vendored spec files moved:
- `prelude.json` gains 34 names (248), all functions, none of which any client
  lists; there is no new type (`type-names: 18 painted, 10 unpainted, 27
  candidates`).
- `anchors.json` gains 48 keys (754, 0 dropped, 0 retargeted).
- `grammar.ebnf` gains the binding header (`if let x = e; cond`). Its `';'` is
  the first `;` the EBNF quotes, and it is listed as punctuation, so the
  TextMate grammar does not move.

**74 scripted transcripts re-recorded**:
- 72 moved by their header alone.
- `requests/document-symbol` and `requests/hover-nothing-there` moved in
  `errors.lu`'s open publish: two E0301 for the undefined provisional names
  (wolf-lang#1083) and the E0808 the file now reaches.

**Captured smokes**: five replayed and restamped. The emacs smoke, whose
`errors.lu` publish moved the same way, was re-captured with GNU Emacs 31.1 and
eglot 1.24.31.

Replay 80 of 80, onetruth 17 × 9. The compatibility statement moves to
`0.2.41` for every client. Record: `docs/PIN-0241.md`.

## tl34 — 2026-10-31 — the pin at 0.2.36, the seven prelude names, the argv readers on the wire

**Pinned to wolf 0.2.36** (`5adf3d9`, release 427033151); both archives of
the pair acquired by digest, each digest read twice against the release API
and `sprints/release/r41-evidence.md`, and hashed member by member, the
release and never wolf-lang's trunk; the bundled std is wolf-std `78b9d3c`;
the pairing is lupin 0.1.58. Three vendored spec files moved:
`grammar.ebnf` gains one terminal, `'...'` (s263's C variadic tail), which
joins the TextMate operator inventory; `anchors.json` +13 keys (706, 0
dropped, 0 retargeted); `prelude.json` +7 names (214, 0 removed, 0 changed):
`VaList`, the release's one new type, classified unpainted with its reason
(`type-names: 18 painted, 10 unpainted, 27 candidates`), and six functions
(`va_start`, `va_arg`, `va_copy`, `va_end`, `env_arg0`, `env_args_bytes`)
that no client lists (ruling #77). The server's crates did not move.
**73 scripted transcripts re-recorded**: 72 header-only, and `std/reach`'s
definition answer moved with the std's `list/list.lu` (line 576 to 565).
**The six captured smokes were replayed, not re-captured**, each restamped by
its header's `wolf_pin` alone. **New**: the sample `os/arg0.lu` and the
transcript `requests/hover-argv`, the argv readers' hover, signature help and
completion at 0.2.36 (red against the 0.2.35 server, which diagnoses both
names E0301); replay 80 of 80, onetruth 17 × 9. The variadics get no
transcript: `VaList` is E0826 off x86-64 Linux, at the name itself, so their
answers (hover, and signature help, which signs `va_start()` and `va_arg`) are
measured on linux in the record. `docs/PIN-0236.md` has the contract, the
prediction and the evidence; the grammar's half is tree-sitter-wolf's
`docs/spec-findings-tl34.md`.

## tl31 — 2026-10-21 — the pin at 0.2.34, the seven prelude names, the smokes replayed; #45, #18, #30

**Pinned to wolf 0.2.34** (`9da7bdc`, release 419552903), the next release
after 0.2.33; both archives of the pair acquired by digest, each digest read
twice, and hashed member by member, the release and never wolf-lang's trunk;
the bundled std is wolf-std `e036bec`; the pairing is lupin 0.1.55. Two
vendored spec files moved: `anchors.json` (+8 keys, 0 dropped, 0
retargeted; 672) and `prelude.json` (+7 names, 0 removed, 0 changed; 194),
**every new name a function** (s247's `os_fork`; s248's
`os_term_restore_at_exit`, `os_signal_wait_fds`, `fs_sync`, `fs_sync_dir`,
`fs_realpath`, `os_clock_ns`), and one new mark, `busy` (by `os_fork`); no
type name moved, so `type-names-check` was green at the bump (26 candidates,
18 painted, 9 unpainted) and no client paints the seven or the mark (ruling
#77). The server's crates and the front end did not move across 0.2.34. **The
73 scripted transcripts were re-recorded, header-only** (0 `s2c`, 0 `c2s`).
**The six captured smokes were replayed, not re-captured**: each one's
traffic, with only its header's pin swapped, matched the 0.2.34 server record
for record (emacs 10, fackr 9, facsimile 7, helix 9, nvim 15, vscode 30), so
each moved by its header's `wolf_pin` alone; replay 79 of 79.

**wolf-lsp#45**: `cargo xtask clean-tree` names every file that differs from
`HEAD` or is untracked, reading the tree with `git diff HEAD` and `git
ls-files --others` (the submodule path excluded), never `git status
--porcelain`, which exits 128 beside a symlinked `upstream`; a failing `git`
is a failure, never a clean tree. `cargo xtask ci` runs it last, and the nvim
mirror check reads `clients/nvim`'s dirt through the same helper.
**wolf-lsp#18**: the normalizer writes a workspace folder at the repository
root as `{"name": "$REPO", "uri": "file://$REPO"}`, so a capture records the
same field whatever the checkout is called; no committed transcript moved.
**wolf-lsp#30**: the nightly's drift job compares: it acquires the latest
wolf-lang release by digest and diffs its `wolf prelude --json` against the
vendored list with the new `cargo xtask prelude-drift` (names, entries, marks
and their members, both ways); `only: drift` dispatches it alone. Eight new
test rows (267 tests), each seen red before green and planted red in CI.
`docs/PIN-0234.md` has the contract, the prediction and the evidence; the
grammar's half (nothing moved at 0.2.34; tree-sitter-wolf#27's comment ranges
fixed) is tree-sitter-wolf's `docs/spec-findings-tl31.md`.

## tl27 — 2026-10-19 — the pin at 0.2.33, the five prelude names, the smokes replayed; #47, #48, #49

**Pinned to wolf 0.2.33** (`85dab5d`, release 417610226), the next release
after 0.2.32; both archives of the pair acquired by digest, each digest read
twice, and hashed member by member, the release and never wolf-lang's trunk;
the bundled std is wolf-std `cceda63`. Two vendored spec files moved:
`anchors.json` (+3 keys, 0 dropped, 0 retargeted; 664) and `prelude.json`
(+5 names, 0 removed, 0 changed; 187), **every new name a function**
(s246's `os_signal_ignore_one`, `os_signal_default_one`, `os_exit_signal`,
`os_wait_status_core`, `os_wait_poll_core`); no type name, so
`type-names-check` was green at the bump with no hand-list change (18 / 9 /
26), and no client paints the five (ruling #77). The EBNF, the sixteen
samples and the server's own crates did not move. **The 73 scripted
transcripts re-recorded header-only** (0 `s2c`, 0 `c2s`). **The six captured
smokes were replayed, not re-captured**: their traffic, with only the
header's pin swapped in scratch, matched the 0.2.33 server record for record
(emacs 10, fackr 9, facsimile 7, helix 9, nvim 15, vscode 30), so each moved
by its header's `wolf_pin` alone and `replay` reads 79 of 79. **wolf-lsp#48**:
`runTest.ts` passes `--ozone-platform=headless` on linux, and CI's linux
extension step runs with no display and no `xvfb-run`. **wolf-lsp#47**: the
vscode extension job acquires wolf at the pin and hands it to the suite, and
`WOLF_REQUIRE_SERVER=1` makes the suite's server half fail where it used to
skip, so that half now runs in CI (it had skipped on every run). **wolf-lsp#49**:
fackr's upstream is `tenseleyFlow/fackr` (README, `docs/UPSTREAM.md`,
`profiles/fackr.json`), and `docs/UPSTREAM.md`'s eight written fackr rows are
`MERGED`: its trunk `e9ed924` is `496c7e2` with the series, tree for tree.
`docs/PIN-0233.md` has the contract, the prediction and the evidence.

## tl26 — 2026-10-19 — the six smokes, re-captured at 0.2.32 on linux

**wolf-lsp#26: the six captured editor smokes are at the pin** (`72de141`,
wolf 0.2.32), ten pins after tl07 captured them at `30731a6`, so `lspconf
replay` covers 79 of 79 transcripts with nothing skipped. All six were driven
on **one host, kasumi (linux x86-64)**, the first capture not on nomad-1
(darwin arm64). Before any capture, the old traffic replayed at the new pin
with only its header's pin swapped, and all six matched. **Nothing moved for
the wolf pin but the header; no server→client record moved.** emacs, fackr and
facsimile are header-only; helix's `clientInfo.version` carries a packager's
build hash (editor build); linux NVIM declares
`didChangeWatchedFiles.dynamicRegistration: false` (host); VS Code 1.136.1
moved `clientInfo.version` and its client-timed rungs (`$/setTrace` ×5, more
lightbulb `codeAction`s, a `$/cancelRequest`), with every test-driven rung's
count unchanged (editor build). VS Code was driven with no display at all,
through `--ozone-platform=headless` (`clients/vscode/README.md`). fackr's
patch series is fackr trunk `e9ed924` now, tree for tree. A fifth driver trap:
`fac` saves its session into the nearest enclosing `.fac` workspace whatever
`-w` says. `docs/SMOKES-0232.md` has the contract, the prediction and the
evidence.

## tl25 — 2026-10-18 — the pin at 0.2.32, and 0.2.31's seven prelude names

**Pinned to wolf 0.2.32** (`72de141`, release 416327027), two releases on
from 0.2.30 (0.2.31 was never pinned); both archives of the pair acquired by
digest, each digest read twice, and hashed member by member, the release and
never wolf-lang's trunk. Two vendored spec files moved, both at 0.2.31 —
`anchors.json` (+13 keys, 0 dropped, 0 retargeted) and `prelude.json` (+7
names, 0 removed, **all functions**: `os_signal_send_group`,
`os_signal_send_all`, `os_set_pgid`, `os_signal_last`, `os_signal_realtime`,
`os_signal_text`, `os_wait_poll`; none new at 0.2.32) — and the EBNF did
not; `type-names-check` green at the bump with no hand-list change (26
candidates, 18 painted, 9 unpainted). Prelude functions do not highlight as
builtins (ruling #77). The 73 scripted transcripts re-recorded header-only
(0 `s2c`, 0 `c2s`), `std/reach` and `std/no-std` included though the std
beside the binary moved to wolf-std `d37c911`: the server's crates did not
move, and `list/list.lu` is the same blob. `replay` 73 ok, 0 mismatched, 6
skipped; `onetruth` 16 × 9, zero unfiled. The six captured smokes are ten
pins stale (#26: no host has all six editors). `docs/PIN-0232.md` has the
contract, the prediction and the evidence; the grammar half is
tree-sitter-wolf `docs/spec-findings-tl25.md`.

## tl24 — 2026-10-16 — the pin at 0.2.30, and a transcript that reaches std

**Pinned to wolf 0.2.30** (`1b37f36`, release 413582739), one release on from
0.2.29; both archives of the pair acquired by digest and hashed member by
member, the release and never wolf-lang's trunk. Two vendored spec files
moved — `anchors.json` (+8 keys, 0 dropped, 0 retargeted) and `prelude.json`
(+11 names, 0 removed, **all functions**) — and the EBNF did not;
`type-names-check` green at the bump with no hand-list change (26 candidates,
18 painted, 9 unpainted). Prelude functions do not highlight as builtins
(ruling #77). The 71 scripted transcripts re-recorded header-only (0 `s2c`, 0
`c2s`): the server's crates did not move.

**wolf-lsp#42: the library reaches the standard library.** A sixteenth sample,
`typecheck/method_home_no_std.lu`, and `transcripts/std/`: `reach` (the
server as installed: clean, hover `// std.list`, definition into the std as
`file://$STD/list/list.lu`, 36 completions after `xs.`) and `no-std` (a new
`std none` script directive runs a lone copy of the binary: E0301, `null`,
`null`, nothing). The recorder and replay elide the std root the spawned
server loads as `$STD`, before `$REPO` (CI's std is `.wolf-bin/std`, inside the
checkout). The harness clears the caller's `WOLF_STD` from every `wolf` it
spawns, sessions and onetruth's `conform-run` alike; a script's own `env
WOLF_STD` still applies. `replay` 73 ok, 0 mismatched, 6 skipped; `onetruth`
16 × 9, zero unfiled. The six captured smokes are nine pins stale (#26).
`docs/PIN-0230.md` has the contract, the prediction (ten of ten scored before
CI held) and the evidence; the grammar half is tree-sitter-wolf
`docs/spec-findings-tl24.md`.

## tl20 — 2026-10-13 — the pin at 0.2.29: three releases, thirty functions, and a server that loads std

**Pinned to wolf 0.2.29** (`6ffe7c6`, release 411040788), three releases on
from 0.2.26 (0.2.27 and 0.2.28 were never pinned); both archives of the pair
acquired by digest and hashed member by member, the release and never
wolf-lang's trunk. Two vendored spec files moved — `anchors.json` (+33 keys,
0 dropped, 0 retargeted) and `prelude.json` (+30 names, 0 removed, **all
functions**) — and the EBNF did not. With no new type name,
`type-names-check` was green at the bump and no hand list changed (26
candidates, 18 painted, 9 unpainted); no client paints a prelude function as
a builtin, so the thirty names join no list. **The server's code moved for
the first time since v0.2.16** (s235, wolf-lang#724: `wolf lsp` loads the
standard library; `wolf lsp --std-root` exists) **and the transcripts are
still 71 of 71 header-only** (0 `s2c`, 0 `c2s`): no sample loads a std
module. Replay 71/0/6, onetruth zero unfiled, doctor READY at `6ffe7c6`.
Measured by hand: the archive's server, nothing configured, answers hover,
definition and member completion on a std method where 0.2.26 answered
E0301; it finds `std/` beside the real binary through a `PATH` symlink; a
lone `wolf` needs `--std-root` or `WOLF_STD`, and either naming a
non-directory exits 2. So plain `wolf lsp` remains every client's command
line. The compat statement moves to 0.2.29 (the captured smokes are eight
pins stale, #26). **The editors' grammar pin stays `e738823`**: the grammar
changed nothing but its corpus floor (tree-sitter-wolf#29). `docs/PIN-0229.md`
has the contract, the prediction (nine of nine scored before CI held) and
the evidence.

## tl19 — 2026-10-09 — the pin at 0.2.26, `never` classified, and the editors' grammar paints it

**Pinned to wolf 0.2.26** (`89dc139`, release 408143286), one release on from
0.2.25; both archives of the pair acquired by digest and hashed member by
member. Two vendored spec files moved — `anchors.json` (+12 keys, 0 dropped,
0 retargeted) and `prelude.json` (+10 names, 0 removed) — and the EBNF did
not: `-> never`, `!` on an integer and `copy region { … }` add no production.
**`type-names-check` went red at the bump on `never`** (the list's one new
`builtin_type`) and is green after `never` joined `TYPE_POSITION_UNPAINTED`
beside `range`: written only as a return type, W0304-exempt, and bound as a
value by wolf-std, so no word list can paint it (26 candidates, 18 painted, 9
unpainted). Two xtask tests over the first published list moved with that row
and now claim against the hand lists as they stood; a new test holds the real
lists to the vendored list. **Transcripts: 71 of 71 header-only** (0 `s2c`,
0 `c2s`); replay 71/0/6, onetruth zero unfiled, doctor READY at `89dc139`.
The compat statement moves to 0.2.26 (the captured smokes are seven pins
stale, #26). **helix and zed pin tree-sitter-wolf at `e738823`** (tl19,
tree-sitter-wolf#28), whose highlights paint `never` as a builtin type in
type position; zed's copy follows byte for byte. `docs/PIN-0226.md` has the
contract, the prediction (seven of eight scored before CI held; the miss is a
second test I had not read) and the evidence.

## tl18 — 2026-10-07 — the pin at 0.2.25, the prelude list vendored, and the editors' grammar at `extern "c" let`

**Pinned to wolf 0.2.25** (`6710f9e`, release 406122367), five releases on
from 0.2.20; both archives of the pair acquired by digest and hashed member by
member (eleven members now: `libwolf_rt_none.a` is new, and the `_wolf`
completion is no longer the constant it was through 0.2.20). Three vendored
spec files moved: `anchors.json` (+51 keys, 0 dropped, 0 retargeted),
`grammar.ebnf` (`extern_let_item`) and, new, **`prelude.json`** — so
`type-names-check` reads wolf's published prelude list at the pin for the
first time (ruling #39's editor half): 25 candidates, 18 painted, 8
unpainted, all classified, and the acquired compiler's `wolf prelude --json`
is the same bytes. The 71 scripted transcripts re-recorded **header-only** (0
`s2c`, 0 `c2s`); replay 71/0/6 skipped; onetruth zero unfiled. **helix and
zed pin tree-sitter-wolf `66a677f`** (its tl18 head), which parses `extern
"c" let` and gates the 0.2.25 corpus at 969; zed's `highlights.scm` is
unchanged and still the grammar's byte for byte. The compat range moves to
0.2.25; the six captured smokes are six pins stale (#26). Record, prediction
(seven of seven before CI) and evidence: `docs/PIN-0225.md`.

## tl17 — 2026-10-05 — rulings #38 and #39: helix's trailing shutdown, and the prelude list

**`type-names-check` reads wolf's published prelude list (ruling #39 = B,
#32).** The candidate set is the `builtin_type` and `type` entries of
`wolf-prelude/0`. It is read from `vendor/upstream/spec/prelude.json`, or
else from the pinned compiler's `wolf prelude --json`. If both are present
they must be the same bytes. With the list, the gate proves that the hand
lists equal the published set (`Self` excepted) and that every published
type resolves. Planting a list without `Scope` makes it red. At wolf-lang
`6b5db762` the list has 25 type names, against the 18 anchor words it
replaces, and the two share 4. **The pin (`cdde128`, 0.2.20) has no list**,
because no release through 0.2.23 carries one. The gate therefore says so
and uses the anchor index until the first pin bump past `6b5db762`.
`vendor-check` compares the file both ways once either side has it.

**`lspconf replay` names a captured transcript's teardown (ruling #38 = C,
#17).** The shapes are: shutdown answered, no shutdown, and a trailing
unanswered shutdown. The third is accepted for helix only
(`profiles::TEARDOWN_RACES`); replay sends it live and requires `"result":
null`. The same ending from any other client is refused by `verify` and
`replay`. At trunk, both helix shapes printed the same line, and an nvim
capture cut short replayed green. `tests/teardown.rs` replays both helix
shapes in the server lane. Measurements: `docs/RULINGS-38-39.md`.

## ye01 — 2026-10-05 — why yew shows no LSP for wolf files

**Cause, measured:** yew's compiled-in LSP server table (`default_cfgs`,
`src/mod/lsp/client.c`, sagitta `d52f24d5`) has no `wolf` row. A `.lu` buffer
(language `wolf`, from yew's own `runtime/syntax/wolf.fl`) therefore finds no
config, and yew spawns nothing and logs nothing. `:ed.lsp.info` prints `no LSP
server configured for wolf`. Neither `wolf lsp` nor this repo is at fault.
With a row added, wolf 0.2.23 negotiates utf-8 and publishes diagnostics that
yew lists.

**`clients/yew/`** (T3): an `init.fl` row and a README covering the cause, the
recipe, the replace-not-merge caveat for `lsp.servers`, and the session.
`config-check` now reads it (`wolf lsp` only, `wolf.pkg` before `.git`, no
`wolfi` row, README quoting it verbatim), with five tests that plant breaks. The
real fix is one row in yew's table. It is a proposed patch kept in ye01's
report and is not submitted, because yew belongs to another org.

## tl16 — 2026-10-02 — the pin at 0.2.20, zed's queries become the grammar's, the docs stop calling it a seed

**The pin moves `c2401f0` → `cdde128`** (wolf-lang `v0.2.20`, release
401498582), one release. Both archives were acquired and matched the release
API's digest (24855d5e… linux x86-64, c8a3f1a3… darwin arm64), every member
hashed by name; `wolf.1` and `README.md` are again the only shared members that
moved. **One vendored data file moved**: `anchors.json` gained
`mem.tier0.excl.4` (ruling #17) and `type.row.else` (ruling #18) — 544 keys,
key sets diffed both ways, 0 dropped, 0 retargeted, and the type-names
candidate set is the same 18 words. `grammar.ebnf` and the fifteen samples are
the same blobs at both tags, so the bump commit is the gitlink, `PIN` and
`anchors.json`.

**71 scripted transcripts re-recorded, 71 header-only**: classified by `dir`,
0 `s2c` and 0 `c2s` lines, as predicted before the bump — this time with the
front end moved (`wolf_parse`'s field shorthand, s190) on a shape no sample
spells. `replay` 71 ok / 0 mismatched / 6 skipped; `onetruth` 15 × 9, zero
unfiled; `type-names-check` 18 candidates, all classified; `doctor` READY at
`cdde128`. The compat statement moves to 0.2.20; the six captured smokes are
five pins stale (#26).

**zed's `languages/wolf/highlights.scm` is tree-sitter-wolf's own
`queries/highlights.scm` at the pinned rev `1834e73`, byte for byte.** tl15
found the copy lagging (no `invalid_escape`, `error_item`, nullary-variant,
`range` or `aliased_error_type` rules; no `then`/`error`/`cap` keywords) and
noted that loading cannot see a missing rule. Capture counts can: against a
private build of `1834e73` the new file matches the grammar's own counts on
the mode sample, a probe and all fifteen vendored samples, and beats the old
copy where the old copy was blind (probe 117 → 126, `if_then_ident` 51 → 52,
`error_alias_union` 102 → 107); a planted bad node name fails. The helix/zed
pin stays `1834e73` (tree-sitter-wolf's trunk; tl16's grammar lane changes no
grammar file).

**The client docs stop calling the grammar a seed or a scaffold.** helix
(README, CHANGELOG), zed (README, CHANGELOG, `config.toml`), emacs (README) and
the nvim plugin (README, `queries/README.md`, four query headers,
`treesitter.lua`, `health.lua`, `doc/wolf.txt`) all described
`tree-sitter-wolf` as a seed commit with no `grammar.js` — true at `b1b2c17`,
false since le02 and the live helix/zed pins of le04. Each now names the
pinned grammar. The nvim query files are **still empty** and say why: nobody
has written them against the grammar's node names; that lane is owed and
named in `clients/nvim/queries/README.md`. Contract, prediction (eight of
eight) and evidence: `docs/PIN-0220.md`; the grammar half is tree-sitter-wolf
`docs/spec-findings-tl16.md`.

## tl15 — 2026-09-30 — the pin at 0.2.19, and the editors' grammar moves 82 commits

**The pin moves `ec56a08` → `c2401f0`** (wolf-lang `v0.2.19`, release
400208356), one release. Both archives were acquired and matched the release
API's digest (9f3873d8… linux x86-64, 8e9a9653… darwin arm64), every member
hashed by name; `wolf.1` and `README.md` are again the only shared members that
moved. **No vendored data file moved**: `anchors.json` (542, key sets equal
both ways), `grammar.ebnf`, `01-grammar.md` and the fifteen samples are the same
blobs at both tags, so the bump commit is the gitlink and `PIN` alone.

**71 scripted transcripts re-recorded, 71 header-only**: classified by `dir`,
0 `s2c` and 0 `c2s` lines, as predicted before the bump. `replay` 71 ok / 0
mismatched / 6 skipped; `onetruth` 15 × 9, zero unfiled; `type-names-check`
18 candidates, all classified. The compat statement moves to 0.2.19; the six
captured smokes are four pins stale (#26).

**helix and zed pin tree-sitter-wolf at `1834e73`** (#33), replacing
`bba5274` (2026-09-01), 82 commits behind: the moded store, and `take`/`mut`
reserved outside member position (tree-sitter-wolf#20, PR #23, CI green).
tree-sitter-wolf's three query files and zed's own `highlights.scm` load
against that rev on every mode position and all fifteen samples (34 runs;
a planted bad node name fails). `config-check` green at the one rev. Contract,
prediction (seven of seven) and evidence: `docs/PIN-0219.md`.

## tl14 — 2026-09-28 — the pin at 0.2.18, and nothing but the header moved

**The pin moves `93a5fe5` → `ec56a08`** (wolf-lang `v0.2.18`, release
397723077), spanning two releases — v0.2.17 was never pinned here. Both
archives were acquired and matched the release API's digest (da027bf9… linux
x86-64, b8f36045… darwin arm64), every member hashed by name; `wolf.1` and
`README.md` are the only shared members that moved.

**71 scripted transcripts re-recorded, 71 header-only** (`71 files changed, 71
insertions(+), 71 deletions(-)`): classified by `dir`, **0 `s2c` and 0 `c2s`
lines changed**, as predicted before the bump. The fifteen vendored samples are
blob-identical across the span, and no sample spells a shape the two releases'
memory-tier changes reach. `replay` 71 ok / 0 mismatched / 6 skipped;
`onetruth` 15 × 9, zero unfiled.

**Anchors 539 → 542**, diffed as key sets both ways: 3 added
(`mem.model.place.rhs`, `os.fs.path.domain`, `mem.model.place.elem`), 0
dropped, 0 retargeted. **The type-names gate is green and, this time, blind to
nothing**: the candidate set is 18 at both pins and `prelude.rs` is
byte-identical across the span, so wolf-lsp#32's hole has nothing to miss.
**`grammar.ebnf` moved** (s182's moded store, +2 lines) with an identical
terminal set, so every EBNF-derived artifact stayed current; only `pin.lua`
and `pin.ts` were regenerated. The compat statement moves to 0.2.18; the six
captured smokes are three pins stale (#26). Found and filed: the helix/zed
tree-sitter-wolf pin `bba5274` is 78 commits behind (#33). Contract,
prediction (five of five) and evidence: `docs/PIN-0218.md`.

## tl11 — 2026-09-24 — the pin at 0.2.16, and a gate that is green for a case it cannot see

**The pin moves `2e4ca76` → `93a5fe5`** (wolf-lang `v0.2.16`, release
395302343). Both archives were acquired and matched the release API's own
digest — `84e30c05…` (linux x86-64) and `b0431056…` (darwin arm64) — and every
member of both was hashed BY NAME. `_wolf` is `2d1e4801…` in both, the seventh
reproduction of the trap: it is the zsh completion script, not a binary, and a
check that hashes "the first executable it finds" reads that same constant at
every pin on every platform and can therefore never go red.

**THE SERVER'S ANSWER DID NOT MOVE ANYWHERE, and that is a measurement.** All
71 scripted sessions were re-recorded: `71 files changed, 72 insertions(+), 72
deletions(-)`. Seventy are header-only. The seventy-first,
`requests/formatting-byte-stable`, has one further changed line and it is a
**`c2s` `textDocument/didOpen`** — the *client's* payload — because the
vendored `regions.lu` moved one line of its `//!` header directive between the
tags (`phase: mem` → `phase: run`; wolf-lang `ac256b20`, s170's pool lowering).
The formatting response is still the empty edit array. Classified by `dir`,
**zero `s2c` lines changed in the whole library**. `replay`: 71 ok, 0
mismatched, 6 skipped, exit 0. `onetruth`: 15 samples × 9 profiles, 0
divergences, zero unfiled.

**The lane predicted zero movers and was wrong by one — for a reason worth
keeping.** The prediction walked every behaviour change in the release against
the fifteen sample DOCUMENTS (#444's `move`, #312's spawn, #316's handles,
#400's fn-typed parameter, #391/#392's region charging, `[conf.exit]`,
`[type.list.lit.elem]`, `[mem.str.ws]`) and got all of them right; it never
checked whether the vendored INPUTS had moved, which tl09 measured explicitly
and this lane assumed. **A pin bump has two independent sources of transcript
movement — what the server answers and what the documents say — and a
prediction about one is not a prediction about the other.** Both named fallback
candidates held: `annotate/semanticTokens-error` did not move, so wolf-lang#434
is a strict extension on the same-module single-segment row entry, and
`errors.lu`'s `io.Error` still falls through to a tag.

**THE FINDING (wolf-lsp#32): `type-names-check` is green and blind at this pin.**
`crates/wolf_sema/src/prelude.rs` gains **`Scope`** and **`Proc`** (s170,
wolf-lang#316, B21) — the first prelude TYPE NAMES since s158's `range`.
Measured with the gate's own probe against both acquired binaries, byte-
identical source: `Scope`, `Proc` and `Proc[int]` are all `error[E0301]` at
0.2.15 and all resolve at 0.2.16, against four unmoved controls. The gate
cannot see them, because its candidate set is the second segment of every
`type.*` anchor and these two are anchored `[conc.task.scope]` and
`[conc.proc.handle]` — `conc.*`. That set is 18 words at both tags, zero added,
zero dropped. This is verbatim the first bullet of `type_names.rs`'s own "What
the gate cannot see", a hypothetical since wolf-lsp#24 and **live for the first
time here**. Both names are now classified by hand in
`TYPE_POSITION_UNPAINTED` (so the gate at least asserts they keep resolving —
6 unpainted → 8), the gate was **seen red** with a planted `ScopeXYZ` before
that was trusted, and neither is painted: painting `Scope` is a ruling, and the
corpus at this pin has zero uses of it in code to test one against.

**`spec/anchors.json` 524 → 539: 15 added, 0 dropped, 0 retargeted**, diffed as
key sets in both directions. A note for the next reader: the file's top level
has two keys, `anchors` and `version`, so a naive count of the JSON prints 2.

**`spec/grammar.ebnf` did not change**, checked two ways — `git diff --quiet`
exit 0 *and* the same blob sha `4b2ed993…` on both sides — so nothing derived
from it was regenerated. A commit of identical bytes would be a claim that
something moved.

**The six captured smokes are now TWO pins stale** (still `30731a6`), and
wolf-lsp#26's caveat stays in every `compat.json` unchanged rather than being
restated as current.

**A correction to this repository's own prose.** The 0.2.15 `PIN` said the
lupin pairing sha `41695e7` was unreachable "from any wolf-interp branch" and
sent a reader to fetch a wolf-interp tag. It is a **wolf-lang** commit,
preserved as a tag in **wolf-lang**; wolf-interp has no such object, so the
advice could only produce the error it warned about. At 0.2.16 the pairing pin
is `2e4ca76` — the v0.2.15 tag itself, an ancestor of trunk — and the hazard is
gone.

## tl10 — 2026-09-21 — two green-dark gates, each seen red before it was trusted

**Both claims in wolf-lsp#28 held.** The verbatim lines, the ten run ids and
the prediction that preceded them are in `docs/GATES.md`; this is the summary.

**`ci.yml` asked the LATEST release for the PIN's asset.** `gh release
download` with no tag resolves wolf-lang's latest release, and the asset name
carries the *pinned* version — so from a wolf-lang release until this repo's
next pin bump, the pattern matched nothing, the step printed `SERVER
UNAVAILABLE`, and `type-names-check`, conformance replay, D34 one-truth, the
five suites and the seeded fuzz **all skipped with the job green, on all three
OSes**. It merged in that state at least once: run `34682750158`
(2026-09-12, pin 0.2.12 against latest 0.2.13), while `v0.2.12`'s own tag
carried all four assets the entire time. The acquisition now asks **the pin's
own tag**, and absence is a **failure**.

**`nightly.yml` never acquired a server at all** — `grep -c 'release
download' .github/workflows/nightly.yml` was **0**. `available` was therefore
`no` on every nightly this repository has ever run, so the fifteen-minute fuzz
sweep and the D5 latency budgets have **never executed**: ten consecutive
`success` runs of 41 s – 1 m 18 s, the last of them `35587411389`. The nightly
now acquires, and **reds** when it cannot. Run `35671351880` is the first
night that ever measured anything: a 15 m 21 s sweep and a published
`lsp-latency-jsonl` artifact.

**The acquisition moved to `.github/actions/acquire-wolf`**, one copy for both
workflows, because two copies is exactly how the nightly came to have none.

**Four reds were planted and cited before anything was trusted** — a gate that
has only ever been green is indistinguishable from one that cannot fail:

- `35669433451` — the dark green **reproduced at this head** with the old
  workflow, so the 2026-09-12 window is not merely history;
- `35669729227` — the acquisition **red** on all three OSes at a version no
  release carries;
- `35671150476` — the nightly **red**, `fuzz-sweep` and `latency` skipped
  rather than green, with its acquire step forced absent;
- `35670143189` — and the fix's own defect: **wolf-lsp#28's suggested fix is
  wrong.** `gh release download --tag v0.2.15` is `unknown flag: --tag` — the
  tag is positional. Under the old `2>/dev/null` that misspelling would have
  printed the same `SERVER UNAVAILABLE` sentence forever while looking like a
  gate doing its job. The step keeps gh's stderr now, which is what turned a
  pin cycle into one run.

**The pin did not move.** `git diff origin/trunk -- vendor/upstream/PIN` is
empty at every commit on this branch; the temporary versions that forced the
defect's window open lived in the workflow's acquisition step and are gone
from this branch's head. 0.2.16 is r21's release and ww32/bs51's bump.

**Filed, not fixed:** `nightly.yml`'s `drift` job downloads nothing either. It
counts releases and prints prose, so "capability drift vs wolf-lang HEAD" has
never compared anything to wolf-lang HEAD. It is report-only, so it cannot be
silently green about a test it did not run — but it is dark, and it is named
in `docs/GATES.md`.

## tl09 — 2026-09-17 — the pin at 0.2.15, and the hole this repo filed coming back green

The pin moves `30731a6` → `2e4ca76` (`v0.2.14` → `v0.2.15`), by
`vendor/upstream/PIN`'s own rules: the annotated tag peeled
(`2e4ca769b396219585a07ff18492529c944672d9`), the seven hex digits read off
the ACQUIRED darwin arm64 archive (release 390641220, sha256 `166004ee…`),
never off a clone. `lspconf doctor` was READY before the first transcript, on
the acquired linux x86_64 archive (sha256 `dd28150c…`); both digests matched
the release API's own. The archive is whole — four assets, the same four-triple
set since v0.2.3 — and wolf-lang#226's self-publishing race reproduces a
**sixth** time: three empty drafts behind the tag (390641561, 390641914,
390644190), all four releases `created_at` 2026-09-17T11:02:05Z.

**The anchors, diffed both ways because a count hides a regeneration.**
`spec/anchors.json` goes **498 → 524**: 26 added, **0 dropped, 0 retargeted**,
measured as key sets in both directions and by comparing each surviving key's
file (wolf-lang#177's lesson). Twelve of the 26 are `type.*`, which grows
`type-names-check`'s candidate set by exactly four words — `comb`, `generic`,
`interp`, `method` — and all four answer `E0301` to the type-position probe, so
none needs a classification row. `TYPE_NAMES` does not move: `prelude.rs` grew
45 lines and `BUILTIN_TYPES`, `PRELUDE` and `PRELUDE_TYPE_ONLY` are each
byte-identical, the whole addition being `HOME_MODULES`, which are METHOD
names. `cargo xtask type-names-check --require-server` at the pin: 18 painted,
6 unpainted, 18 anchor candidates, all classified.

**The grammar CHANGED, and it cost five letters.** `spec/grammar.ebnf` is +5 −2
in one hunk: `0e8927e0` (wolf-lang#28) writes `FORMAT_SPEC` out as a real
production under the new `[type.interp.spec]` anchor, with
`FMT_TYPE ::= 'b' | 'o' | 'x' | 'X' | 'e' | 'E' | 'f'`, where it had been a
comment citing a `spec §7.4` that never existed. The word-terminal set goes
**70 → 75** and the delta is exactly `b`, `o`, `x`, `X`, `f` (`e` and `E` were
already `CONTEXTUAL`, for `EXPONENT`). The vscode generator refuses an
unclassified word, so the bump commit alone is RED — `grammar-drift` exits 1
naming all five, and `the_pinned_grammar_classifies_every_word_terminal` exits
101 — and the next commit rules them CONTEXTUAL: `FMT_TYPE` is reachable only
inside a string literal, which every generated artifact paints as a string
before any word rule is consulted, so painting them would colour the `x` of
`let x = 1` in order to paint nothing a reader can see. The symbolic terminal
set does not move at all, `reserved_kw` is byte-identical at fifty, and all
three `tmLanguage.json` files regenerate byte-identical. All fifteen vendored
samples are byte-identical across the tags, measured twice and two ways.

**The re-record falsified this lane's own prediction, and the falsification is
the result.** `crates/wolf_query/` — where the semantic-token walk lives — is
BYTE-IDENTICAL across `30731a6..2e4ca769`, so `PIN` predicted the EMPTY set.
Wrong. 71 scripted transcripts re-recorded: 70 header-only, and
`annotate/semanticTokens-error` gains exactly two tokens, `IoErrors` as `type`
at 0-based line 13 column 22 and `ConfigErrors` as `type` at line 15 column 27
(24 → 26 for the document, 2 → 3 for the `/range` request, so it is the walk's
answer in range mode too). That is **wolf-lang#379's fix** (`b2ad629`, s165) —
the hole tl07 filed FROM THIS TRANSCRIPT with the sentence "this transcript
pins the current answer so the fix announces itself as a red here". It did, and
#379's closing comment named both coordinates before this lane measured them.
The walk did not change; what the walk SEES did, because s165 makes an error
row entry naming an alias a reference to the item. A byte-identical query crate
is not a prediction of a byte-identical answer. `onetruth`: 15 samples × 9
profiles, 0 divergences, zero unfiled.

**One half is at the pin and the other is not (wolf-lsp#26).** `lspconf
--require-server replay` prints a SKIP line for the first time since le08:
**77 transcripts, 71 replayed, SIX SKIPPED, exit 0** — the six captured editor
smokes are still at `30731a6`. The exit code is 0 because a captured transcript
at another pin is a designed skip, so read the count, not the colour. They were
not re-captured because `lspconf capture` proxies the server for a real editor,
editor and harness therefore share a host, and no host available to this wave
has all six: kasumi (where wave 45 puts every `cargo` invocation) has no
`emacs`, `hx` or `fackr`, and nomad-1 has no `code`. Splitting the six across
two hosts would move `clientInfo`, `workspaceFolders[].name` and the vscode
method multiset for reasons unrelated to the pin. Each `compat.json` carries the
caveat; `docs/MATRIX.md` carries the table.

**The declared range moves, it does not widen.** `min` and `max_tested` are both
`0.2.15` — `earned_versions` derives the earned set from `PIN`, so the statement
can neither outrun nor lag the pin. `cargo xtask ci` is green on the new pin:
231 tests, every derived-artifact check, `release-check` at 16 checked / 0
failed / 7 pending.

## tl07 — 2026-09-14 — the pin that carries s158, and the gate that reads the compiler

The pin moves `a7f517e` → `30731a6` (`v0.2.12` → `v0.2.14`), by
`vendor/upstream/PIN`'s own rules: the annotated tag peeled, the seven hex
digits read off the ACQUIRED darwin arm64 archive (release 388081784, sha256
`80407e31…`), never off a clone. `lspconf doctor` was READY on that archive
before the first transcript, and every server-dependent step here ran against
it.

**What the spec diff moves in this repo, by delta.** `spec/grammar.ebnf` is
+9 −2 in six hunks and all of them are s158's or s157's — `error_item`,
`list_lit`, the `path` alternative after `'!'` in `ret_type` and `type`, the
bare `path` in `closed_pattern`; s159 and s160 add no ebnf or lexer line, and
`fn_body` predates the span. The word-terminal set goes 69 → 70 and the delta
is exactly `'error'`, which tl04 classified `CONTEXTUAL` ahead of the pin, so
the vscode generator met no unclassified word. `reserved_kw` is byte-identical
at fifty. All thirteen previously vendored samples are byte-identical across
the tags; the re-vendor is the ebnf, `PIN` and the gitlink.

**The server moves for the first time since v0.2.5, and the re-record is the
diff tl02 predicted.** 70 scripted transcripts re-recorded: 69 header-only,
and `annotate/semanticTokens-then` gains exactly one token — the contextual
`then` at line 12 column 20 as `keyword` (wolf-lang#356's fix, `928f9d9`).
Nothing else the server answers moved. All six captured smokes re-captured by
each client README's procedure: five header-only and byte-identical across
consecutive runs; vscode 16/16 three times at 55 records, one background rung
moved. The library is 77 files and `replay` skips none.

**wolf-lsp#22, measured: the FIRST outcome.** `annotate/semanticTokens-error`
over two new vendored samples — `rows/error_alias_union.lu` and the
cost-of-guessing witness `rows/error_alias_ident.lu` — records `error` as
`keyword` at both items and the alias names as `type` + `declaration`, while
all seven identifier `error`s keep their `property`/`function`/`variable`
types. #11 and #22 were one bug with two witnesses at v0.2.12; one upstream
commit closed both. One different hole is filed upstream (wolf-lang#379): the
alias name is painted where declared and not where used.

**wolf-lsp#24, closed with a gate that reads the compiler.** `spec/anchors.json`
joins the vendored snapshot (`sync-pin` compares it both ways), and
`cargo xtask type-names-check` asks the acquired binary whether every name in
`TYPE_NAMES`, every row in the new `TYPE_POSITION_UNPAINTED`, and every
`type.<name>` anchor resolves in type position; a resolving word in neither
list is red until classified. `range` is the first row it catches — proven by
removing its row and reading the one-problem red. CI runs it in the server
lane under `--require-server`. What it cannot see is written in the module.

**tree-sitter-wolf** does not lag on the grammar; its floor under-claims by
seven (584 gated at v0.2.14, floor 577) — tree-sitter-wolf#14.

## tl04 — 2026-09-12 — s158 classified ahead of its pin, and the mirror it cannot have yet

wolf-lsp#16 asks for s158's three additions "in the highlighter and wherever
the server's type and completion surfaces name builtin types". Neither half
can land here today, and both reasons are worth writing down rather than
working around.

**The highlighter half is blocked on a pin this lane must not move.** Every
derived artifact in this repository is read off
`vendor/upstream/spec/grammar.ebnf`, and that file is at `a7f517e` (v0.2.12),
which carries none of s158's productions — measured, not assumed: `list_lit`,
`error_item` and the brace-less alias tail are all absent from it. s158 is on
wolf-lang trunk at `c1e62fa` and in no release. Picking it up means a PIN
bump, and `replay.rs`'s only stranding condition is `wolf_pin`: a bump
immediately SKIPs all six captured smokes, which tl03 spent a sprint
re-driving through six real editors and which no script can re-record. So the
bump is its own lane with its own re-capture, exactly as tl02 → tl03 was, and
tl04 does not take it.

**The server half is not in this repository at all**, and the premise it was
handed is false. Both wolf-lsp#16 and tl04's contract say `BUILTIN_TYPES`
gains `range`. Read at `c1e62fa`, it does not: `wolf_sema/src/prelude.rs`
leaves `BUILTIN_TYPES` at the same seventeen prims and puts `range` in
`PRELUDE` beside `List` and `channel`, because it takes an argument, then adds
`PRELUDE_TYPE_ONLY` whose entire contents is `range` — the name resolves in
type position only. The issue also says `range` "joins `List`, `Map`, `Pool`,
`channel`" in a list here; there is no such list. `TYPE_NAMES` mirrors
`BUILTIN_TYPES` and nothing else, which is why those four names are absent
from it and from all four artifacts derived off it.

So `range` stays out, and `xtask/src/vscode.rs` now says so with a test. It
would be wrong twice over: it would paint a builtin scalar the compiler's
closed set does not have — le06's `usize`/`isize` correction in
tree-sitter-wolf, repeated — and these artifacts are REGULAR, so a
`syn keyword` can only ask whether the word is `range`, and wolf-lang's corpus
binds `var range = true` twice. tree-sitter-wolf#7 could take it because that
grammar is context-sensitive and scopes the paint to `(type_path …)`. Here the
surface that knows where a token stands is the server's semantic tokens.

**What did land is the classification, ahead of the pin, the way tl01 did it
for `then` at `39b9449`.** `inventory()` refuses to generate against a word
terminal nobody has classified, and that refusal is the design — so the
decision belongs to the lane that read the production, not to whoever bumps
the pin. Measured by feeding wolf-lang `c1e62fa`'s `spec/grammar.ebnf` through
`inventory()`: exactly ONE unclassified word terminal, `error`. s158's other
two additions introduce no word at all — a list literal's `[`, `,` and `]` are
already `DELIMITERS`, the alias tail's `!` is already an operator, and
`range[int]` is an ordinary `path type_args?` whose `range` is an IDENT and
never a terminal. Both facts now have tests.

`error` is contextual by a wider margin than `then`, not a narrower one.
wolfc decides it on THREE tokens — `Ident("error")`, an `Ident`, then `=` —
so a regular grammar cannot approximate the test at all, and
`corpus/rows/error_alias_ident.lu` spends its whole length on the cost of
getting it wrong.

**Measured at this pin, so the next lane has a before.** The box carries the
pinned `wolf 0.2.12 (wolfgang, pin a7f517e)`, so the three type-printing
surfaces could be probed against s158 syntax directly. `range[int]` PARSES —
the type production did not move — and fails at resolve with **E0301,
`nothing named `range` is in scope`**. `error IoErrors = {none, parse}` and
`[1, 2, 3]` do not reach resolve at all: E0203 and E0201, parse tier. So
hover, inlay hints and completion detail have nothing new to print here, and
the byte transcripts would have re-recorded header-only had anything moved
them.

The prediction for the lane that does bump the pin, stated now so it can be
checked then: hover and inlay hints WILL move — `range[int]` is a type the
server can print once it resolves — and completion detail will NOT, because
the prelude is missing from completion entirely. That last is not a guess:
`docs/MATRIX.md`'s completion row measures it by set intersection, and of the
**90** names in `PRELUDE` and the **17** in `BUILTIN_TYPES`, the call-position
answer offers **zero and zero**. `range` is a `PRELUDE` name, so it joins the
ninety that are already not offered.

Nothing here touches `PIN`, a transcript, a derived artifact or
`docs/MATRIX.md`'s stamp. The branch is one file.

## tl03 — 2026-09-12 — all six captured smokes driven again at `a7f517e`

tl02 moved the pin and could not take the captured half with it: a captured
transcript is the one artifact a pin bump cannot re-record, because no script
decided what the editor sent, so only the editor can say it again. All six were
left at `6ade878` and `lspconf replay` named them in a SKIP line. tl03 drove
all six.

**Before:** `lspconf --require-server replay` exits 0, replays 70, and prints

```
SKIP: 6 captured transcript(s) are at another pin and cannot be re-recorded — they need a re-CAPTURE from the real editor (docs/MATRIX.md, docs/RELEASE.md step 3b):
  transcripts/emacs/smoke.jsonl (captured at 6ade878, pin is a7f517e)
  transcripts/fackr/smoke.jsonl (captured at 6ade878, pin is a7f517e)
  transcripts/facsimile/smoke.jsonl (captured at 6ade878, pin is a7f517e)
  transcripts/helix/smoke.jsonl (captured at 6ade878, pin is a7f517e)
  transcripts/nvim/smoke.jsonl (captured at 6ade878, pin is a7f517e)
  transcripts/vscode/smoke.jsonl (captured at 6ade878, pin is a7f517e)
```

**After:** exit 0, **76 replayed, and no SKIP line at all.**

Each was driven by its own README's documented procedure with that client's
capture shim first on `PATH`, and every assertion ran while the session was
being recorded:

| smoke | editor | records | diff against le08 |
|---|---|---|---|
| emacs | GNU Emacs 31.1, eglot, 1/1 | 23 | **header-only** |
| fackr | fackr 1.2.1 at `496c7e2` + the mirror patch, 1 passed | 19 | **header-only**, 3 runs byte-identical |
| facsimile | `fac` v0.35.0 built at `a121ab3`, pty | 15 | **header-only**, 3 runs byte-identical |
| helix | helix 25.07.1, pty | 19 | **header-only**, 2 runs byte-identical |
| nvim | NVIM v0.12.5, 7/7 | 32 | header-only **+ `clientInfo.version`** |
| vscode | VS Code 1.120.0, 16/16 | 53 | method multiset: one background rung |

Counts are protocol records — `.jsonl` lines minus the header line. `MATRIX.md`'s
le08 table counts lines instead, so its numbers read one higher for the same
sessions.

"Header-only" is asserted field by field over every record, not by line count:
the only fields that moved are `recorded` and `wolf_pin`. So the real editors'
real traffic is unchanged across `v0.2.5..v0.2.12`, which is the same answer
the sixty-nine scripted transcripts gave at tl02 — now earned the expensive way
as well.

**The two that are not header-only are not the server.** nvim's extra field is
`clientInfo.version`, `0.12.5` → `0.12.5+v0.12.5`: Homebrew's neovim will not
start on this box (it links `libtree-sitter.0.26.dylib` against an installed
`tree-sitter` 0.27.0 and dies in dyld before `main`), so the official
self-contained v0.12.5 tarball drove it, and that build stamps
`NVIM_VERSION_BUILD` from the tag where Homebrew leaves it empty. vscode is not
byte-reproducible by construction, so the claim is the method multiset: every
test-driven rung identical to le08's, exactly one background rung moved
(`codeAction` 9 → 8).

**Three driver traps, written down because the two pty drivers are not
committed** and each cost a run: helix's pty must be DRAINED as well as sized
(unread, it blocks in `write()` and the session records startup only — 5
records — while the driver exits 0); helix's `i` and `x` must leave in one
`write()` (typed apart, `signatureHelp` fires ahead of the edit and rotates two
rungs); and facsimile's `// EOF` is a VIRTUAL line that becomes real document
text the moment the cursor touches it, which is what a RIGHT arrow used as the
debounce-flush key does after the repairing backspace.

**One claim was corrected rather than confirmed.** `clients/helix/README.md`
and `docs/SERVER-CONSTRAINTS.md` said helix never sends `shutdown` or `exit`,
verified across `:q`, `:qa` and `:q!`. One `:q!` capture in three here recorded
a `shutdown`. It is a race on teardown, not an absence — **wolf-lsp#17**. The
server-side constraint is unchanged and firmer: both endings come out of the
same quit path.

**wolf-lsp#11 stays open, and the blocker is confirmed at this pin.** One live
`textDocument/semanticTokens/full` over `grammar/if_then_ident.lu` answers, on
`    let n = if then then 1 else 0`: `let` `keyword`, `n` `variable`, `if`
`keyword`, `then` (the condition, an identifier) `variable`, **`then` (the
contextual keyword) nothing emitted**, `else` `keyword`. Every `then` that is
an identifier is classified, nothing is painted that should not be, and the
keyword is simply absent from the stream. That is **wolf-lang#356**, it cannot
be fixed in this repository, and nothing here patches around it.

Also filed: **wolf-lsp#18** — `lspconf capture` elides the repo root in URIs
but not in `workspaceFolders[].name`, so a re-capture from a worktree not named
`wolf-lsp` shows a spurious field diff. The same field was waived once before,
at wolf-lsp#7.

`cargo xtask ci` green on darwin arm64: `16 checked, 0 failed, 7 pending a
human action`, `onetruth: 13 sample(s) x 9 profile(s); 0 known divergence(s),
zero unfiled`, and all six smokes replaying inside the gate.

## tl02 — 2026-09-12 — the pin moves to `v0.2.12`, and the `then` it was waiting for is not painted

`vendor/upstream/PIN` had sat at `6ade878` / `v0.2.5` since le08. It is now
`a7f517e` / **`v0.2.12`**, seven releases on, and the `version` line was read
off the **acquired** darwin artifact (release 387405402, sha256 `6be493a9…`)
rather than any clone on the box — which is what makes its seven-hex pin clause
the artifact's own answer and not this box's (wolf-lang#199).

**The re-vendor touched one file.** All twelve paths in `samples.toml` are
byte-identical at the two commits, so `spec/grammar.ebnf` and this PIN are the
whole of it. The EBNF's four deltas are `fn_body` (s154, a nonterminal),
`trait_item`'s alias bound `'=' bound TERM?` (s155), `if_expr`'s `'then'`
(s151) and `closed_pattern`'s literal range (s147) — and `reserved_kw` is
byte-identical at fifty names. `'..'` and `'..='` were already terminals at
`v0.2.5` in `range_expr`, so the operator inventory did not move; `'then'` was
classified `CONTEXTUAL` by tl01 ahead of the pin, so the generator met no
unclassified word. **Predicted one drifted artifact and measured one:**
`grammar-drift` reported `1 problem(s)`, `clients/vscode/src/pin.ts`, and
`nvim-check` reported the matching one for `pin.lua`.

**The fifth delta is not in the EBNF**, and wolf-lsp#12 warned about it:
wolf-lang#276 retired E0005, so no terminator is inserted at a newline whose
next token is `else`. It is a lexer rule, and tree-sitter-wolf#6 met it as real
work because its external scanner decides terminator insertion itself. **This
repository has no lexer** — nothing it generates or tests inserts a terminator,
and `E0005` appears nowhere in the tree. Measured, not assumed.

**Sixty-nine scripted transcripts re-recorded header-only.** `69 files changed,
69 insertions(+), 69 deletions(-)`, every hunk `@@ -1 +1 @@`, every changed
field `wolf_pin` and `recorded`. No response body moved anywhere across
`v0.2.5..v0.2.12`, capability answers included — consistent with
`crates/wolf_lsp/` being one line different across that whole span and
`BUILTIN_TYPES` being byte-identical. `replay` and `onetruth` are green, 13
samples × 9 profiles, zero divergences.

**The one thing that came back wrong.** wolf-lsp#11's remaining half was the
server painting the contextual `then`, and it needed exactly this binary. It has
it, and the server does not paint it. On `let n = if then then 1 else 0` the
`if` at column 12 and the `else` at column 27 are both `keyword`, the `then` at
column 15 (the condition — an identifier) is correctly `variable`, and the
`then` at column 20 — the contextual keyword — produces **no token at all**. A
hole, not a miscolouring; an editor renders it as plain text between two
coloured siblings. Filed as **wolf-lang#356**.
`transcripts/annotate/semanticTokens-then` and the newly vendored
`grammar/if_then_ident.lu` pin the defect so the fix announces itself as a red
here. **wolf-lsp#11 does not close on this bump.**

**The six captured smokes are back at an old pin.** They cannot be re-recorded,
only re-CAPTURED by driving the real editor, and this lane had no editor on the
box. `replay` exits 0 having replayed 69 of 75 and SKIPs all six by name. The
le01 obligation le08 closed is open again — that is what a captured transcript
costs at every bump. `docs/MATRIX.md` and every `clients/*/compat.json` say so
in those words, and it is filed as **wolf-lsp#14**. `max_tested` moved to
`0.2.12` on the scripted evidence, which is what `compat-check`'s earned set is
derived from, and **`min` moved with it**. Pre-1.0 the declared range is a PIN
RANGE, one version wide — `health.lua` says so and both client suites assert it
(`eq(compat.min, compat.max_tested, 'pre-1.0 the range is a pin range, one
version wide')`, and `assert.strictEqual(COMPAT.min, COMPAT.maxTested)`). tl02
first left `min` at `0.2.5` on the reasoning that a range should widen rather
than move, and CI was right and that reasoning was wrong: the Neovim lane failed
with `expected "0.2.5", got "0.2.12"` and `tsc` refused `extension.ts:171` with
`TS2367` because the two literal types no longer overlap. Worth recording
because `cargo xtask ci` is green on a box with no Neovim and no VS Code — the
editor lanes SKIP politely there, so the local gate could not have caught it and
CI is the only place that could.

## tl01 — 2026-09-11 — `then`, classified before the pin that carries it

s151 (wolf-lang#307, `v0.2.9`) gave `if` a second spelling — `if c then a else
b` — and `then` is a **contextual** keyword: `[gram.expr.if]` says so twice,
and `reserved_kw`'s checksum stays at 50 with `'then'` appearing in `if_expr`
alone.

That makes `then` a word terminal outside `reserved_kw`, and
`xtask::vscode::inventory` refuses to generate against one nobody has
classified. The refusal is deliberate — it forces a human decision instead of
letting a new keyword become neither coloured nor declared — and it would
otherwise stop the next pin bump on a question that can be answered now. So it
is answered now: `then` joins `CONTEXTUAL`, and a test of its own feeds the
`v0.2.11` `if_expr` production through the partition and asserts that `then`
classifies, that it does not reach the keyword set, and that it is not an
operator.

`CONTEXTUAL` is where it belongs **because the grammars this repo generates are
regular**. A TextMate `match`, a vim `syn keyword` and an emacs `regexp-opt`
can only ask whether the word is `then`, and the answer is wrong in three of
the spec's own witnesses: `let then = true` binds it, `if then { … }` reads it
as the condition, and `less.then(greater)` is std's `Ordering.then` after a
`.`. Painting it from a word list would colour a method call as control flow in
every file that calls one.

`then` is nevertheless a keyword on screen, and it is the only entry in that
list of which that is true. The **server** paints it, through semantic tokens —
the one surface here that knows where a token stands. tree-sitter-wolf paints
it from the other side for the same reason (tree-sitter-wolf#5, its grammar is
context-sensitive where these are not). The split is not a compromise between
the layers; it is which layer can see the position.

`clients/vscode/inventory.md` listed fourteen contextual names against the
code's eighteen: `cap`, `n`, `r` and `t` were classified at the v0.2.2 and
83f83bb pins and the prose was never re-read. Re-derived from `CONTEXTUAL`, and
the same stale-facts family as wolf-lsp#10.

**Not taken here.** The pin is still `v0.2.5`, so the vendored EBNF has no
`then` and no client's generated artifact changes. The bump to `v0.2.11` is six
releases of `vendor/upstream/**` plus the `upstream` gitlink plus re-recording
every transcript against a `v0.2.11` binary — the pin-bump ritual, one commit,
and an le lane's worth of work rather than a subwave's. Filed.

wolf-lsp#7 and wolf-lsp#10 were both already resolved on trunk and are closed
against their shas, not by this branch: the `NEEDS_RECAPTURE` waiver has been
empty since le07 and all 75 committed transcripts carry no absolute path, and
`d194486` finished the eighth of #10's stale facts.

## le08 — 2026-09-05 — five calls, six smokes, and a red that was not one

The pin moves to wolf-lang v0.2.5 (`6ade878`, `lspconf doctor` READY), the
transcript library re-records header-only again, and the obligation this
repository has carried since le01 (the six captured editor smokes) comes
down to zero.

### s137 is five FUNCTIONS, and that is the whole LSP question

The `v0.2.4..v0.2.5` spec diff is two files and 168 added lines.
`[os.net.listen.opts]` (`net_listen_with`), `[os.net.wait]` (`net_wait`),
`[os.proc.inherit]` (`os_spawn_with`, `net_adopt_listener`) and `[os.cpus]`
(`os_cpus`) are five builtin FUNCTIONS; `[os.proc]` is a section header
declaring none. No new type, no new keyword, no new diagnostic code, no new LSP
capability. `crates/wolf_sema/src/prelude.rs`'s `BUILTIN_TYPES` is
byte-identical across the pins at seventeen names; what grew is `PRELUDE`.

All 67 inherited transcripts re-recorded with a header-only diff, only
`wolf_pin` and `recorded` moving, asserted by parsing every changed record and
comparing field by field. The two byte transcripts did not move either, which
is what this sprint was sent to check, since le07 pinned an ABSENCE in
`completion-byte` that s137's new builtins could have falsified.

### Two new transcripts, and the prediction-by-analogy was wrong

`requests/hover-net-wait`: five positions on a new vendored sample
(`net/wait_readiness.lu`, s137's own witness; the sample set had no net handle
at all). A transcript at le07 pinned that hover on the builtin TYPE name `byte`
answers `null`, and the same was predicted here for a builtin FUNCTION name. It
does not. Hover on `net_wait` answers `List[int] ! {io}` over the range of the
whole CALL expression. The two builtin namespaces are asymmetric in the editor:
a type name hovers to nothing, a function name hovers to the type of the call
it heads. It is not a signature (no parameter names, no arity, no clause
prose), but the error row rides the string, and `List[int] ! {io}` is character
for character the signature tail `[os.net.wait]` writes. That is why the
position is in a script and not in a paragraph.

`requests/completion-s137`: completion's absence re-verified and WIDENED.
le07 found that no builtin TYPE name is offered. Measured by set intersection
against the pin's own `prelude.rs`: of the 90 names in `PRELUDE` and the
17 in `BUILTIN_TYPES`, the call-position answer offers zero and zero.
`print` is not offered; `net_listen` is not offered in a document that calls it
twice above the cursor. The absence covers more than types: the prelude is
missing from completion entirely, which explains a non-event. s137 added five
names to `PRELUDE` and `completion-byte` could not move, because the surface
that would have shown them does not exist. The advertised `.` trigger still
answers empty, now measured on a `List[int]` that has a `len`.

### All six captured smokes, and the le01 obligation is closed

`lspconf replay` prints no SKIP line at all: 75 transcripts, zero skipped,
where le06 skipped six and le07 skipped one. nvim (7/7), fackr, helix, emacs and
vscode (16/16) all re-captured with header-only diffs, so the real editors' real
traffic is byte-identical at the new pin. That is five independent
confirmations that s137 moved nothing on the wire.

facsimile's red is WITHDRAWN. Two client-side reasons the session could not be
reproduced were reported at le07. The first stands: the documented key sequence
is stale because the server now advertises `completionProvider`, and the fix is
one character wide, breaking the file with `;` instead of a letter. The second,
*"facsimile sends exactly one `didChange` per session, and then stops"*, is
false, and it was one sprint away from becoming a permanent client limitation
in `MATRIX.md`. The le07 probe was sound; the inference drawn from it was
wrong. Read out of facsimile's source and then confirmed on the wire:

- The flush precedes a BLOCKING read. `app/main.f90:800` calls
  `flush_pending_document_changes` once per loop iteration and the next
  statement is `get_key_input`, which blocks. The debounce check runs
  microseconds after the edit that set `last_change_time`, declines, and the
  loop parks in the read. A pending change is flushed when the NEXT KEY
  ARRIVES; nothing wakes the loop when the timer expires. An edit followed by
  silence is never sent, however long a driver waits.
- A buffered burst is coalesced into ONE iteration ("fast typing, paste, or a
  consumer that fell behind"). A driver that writes its sequence in one
  `write()` gets one flush no matter how many edits it contains, which is what
  le07 measured.

Type, do not paste: one key per `write()`, more than `sync_delay` between them,
and a harmless non-edit key after each edit. The session then records rung for
rung with the `70bdd35` capture (both `didChange`s, `E0002` appearing and
clearing, hover `who: str`, `documentSymbol` `main`, `formatting` `[]`, zero
server→client requests, all asserted before the commit), and three consecutive
runs produce three byte-identical transcripts.

Two further facsimile findings, both filed: `Home` is a SMART home landing on
the first non-blank column (assume column 0 and you hover the `=` and get
`null`), and `-w` is required or `workspace_detect_from_file` walks past the
samples directory to a marker in `$HOME`, making `rootUri` a home directory the
normalizer cannot elide. The leak test caught that one. `didChange` still
carries `"version": 1`, now measured on the wire: two distinct edits, two
notifications, both version 1.

### The VS Code lane: a third silent no-op, and a client property

`VSCODE_CLI=1` is mandatory on macOS. `runTest.ts` hands the extension host
a `PATH` with the shim's directory first (the entire capture mechanism), but
VS Code, launched as a bare Electron binary instead of through its `code` CLI,
resolves the user's LOGIN-SHELL environment and REPLACES `PATH` with it. The
shim's log recorded zero invocations while the suite reported 16/16 and
printed the correct pinned version, because the real `wolf` on the login `PATH`
answered everything. Tests pass, no transcript is written, `git status` stays
clean: the third instance in this lane of a green tick over a no-op, after the
two found at le07.

The vscode capture is also not byte-reproducible. Three consecutive runs, all
16/16, produced 56, 54 and 58 records, because VS Code fires `documentSymbol`,
`codeAction` and `inlayHint` on its own timers. Every test-driven rung has an
identical count across all three. Compare the method multiset; the byte count
varies.

### wolf-lang#199 finally has its constant

Three sprints have recorded that D57's pin clause is clone-dependent and left
the threshold unstated, which made a step function read as drift. It is
16,384 packed objects (2^14), measured here: scratch repositories packed to
16,383 / 16,384 / 16,385 objects answer 7 / 8 / 8 hex digits (git 2.50.1), and
git's auto-abbrev counts PACKED objects only. The two clones on this box at
this commit: wolf-lang, 12,257 packed, answers `6ade878`; this repo's
`upstream/` submodule, 23,626 packed, answers `6ade878c`. Their COMMIT counts
are identical (1,020 each), so "the bigger clone" was never the test. The
consequence is worse than drift: the builder clone sits 4,127 objects below the
flip, so an ordinary `git fetch` will one day cross it and the pinned string
will become wrong with no commit changing. That is the argument for fixing #199
upstream instead of re-measuring it every sprint.

### Counts, and the wart that is no longer a coincidence

69 scripted transcripts (67 re-recorded header-only + 2 new) plus 6 captured,
12 samples, nine derived profiles, zero divergences; `cargo xtask ci` green,
`release-check 3b` PASS with an empty SKIP list.

`v0.2.5` has FOUR releases behind the tag: the published one with its four
archives plus three empty drafts, all stamped eight minutes earlier.
`v0.2.3` and `v0.2.4` have the identical shape, so wolf-lang#226's
self-publishing release racing is not a fluke; re-reported, and not compensated
for here. One more shape: `v0.2.5` is an annotated tag, so
`git rev-parse v0.2.5` answers the tag object (`0bb51c03…`) and the pin records
the peeled commit, since the unpeeled form is a sha no `wolf --version` will
print.

## le07 — 2026-09-03 — the byte in the editors, and five of the six

The pin moves to wolf-lang v0.2.4 (`982f857`, `lspconf doctor` READY),
the transcript library re-records header-only, and the obligation this
repository has carried since le01 (the six captured editor smokes, stuck at
pin `70bdd35`) comes down to one.

### The byte is the only thing on the wire, and a sweep could not see it

All 65 inherited transcripts re-recorded with a header-only diff, and
the only fields that moved are `wolf_pin` and `recorded`, asserted by
parsing every changed record and comparing field by field. So
`v0.2.3..v0.2.4` moved nothing about the server's wire behaviour, capability
answers included.

That is why it was not the end of the work. v0.2.4's one change
this repository can see is the `byte` type (`[type.byte]`, D72): `bytes()`
and the eight byte builtins answer `List[byte]` where they answered
`List[int]` (s136, wolf-lang#231), and hover prints types. No sample
bound a byte, so the sweep had nothing to notice. This sprint vendors
`strings/bytes_roundtrip.lu`, s136's own witness, and writes two
transcripts against it:

`requests/hover-byte` takes five positions, one per shape: the changed
binding (`let bs = s.bytes()` → `List[byte]`), a BARE `byte` (`for b in
bs`), the type as WRITTEN instead of inferred (a `List[byte]` parameter),
`[type.byte.cast]`'s widening from outside (`bs[5] as int` → `int`), and
hover on the builtin type NAME, which answers `null`. That last one is
recorded so a pin that documents builtins moves this record.

`requests/completion-byte` does not contain `byte`, and that is the
finding. Two of them, both upstream:

- Completion offers no builtin TYPE name at all. Asked in type position
  (inside `List[byte]`'s argument, where a type is the only legal
  completion) the server returns the locals in scope, the file's
  functions, and all FIFTY reserved keywords, and not `byte`, `int`, `str`
  or `bool`. Someone annotating a type in any editor is offered `while` and
  `spawn` and never the type they are annotating with. Measured
  context-free: the same set comes back everywhere.
- `.` is advertised and answers nothing. The server declares
  `completionProvider.triggerCharacters: ["."]`, so every client fires a
  request on every dot, and member completion returns an EMPTY list.

The MATRIX row was itself the bug that file exists to prevent. It
has cited `transcripts/requests/*` as completion's evidence since s133.
Measured: no transcript had ever sent `textDocument/completion`; the word
occurred only inside `initialize` capability blocks. The harness had no
`completion` verb to send one with. Both are fixed here.

### Five of the six captured smokes, re-captured

A captured smoke is a real editor's real traffic, so it cannot be
re-recorded, only re-CAPTURED by driving that editor again. At le06 all
six sat at `70bdd35` and `lspconf replay` skipped all six. Five were driven
here.

- nvim: `nvim --headless`, NVIM v0.12.5, 7/7 assertions passing
  while recording. The old capture's `initialize` answer had no
  `completionProvider`, so it was materially wrong about what the server
  serves. Profile re-derived: `inlayHint.resolveSupport` moved to the
  dotted `label.*` form and `didChangeWatchedFiles.dynamicRegistration`
  flipped true.
- fackr: a clean clone at `496c7e2` with `patches/wolf-integration.diff`
  applied, which is what `patches/STATUS.md` says to do and which still
  applies cleanly. (The smoke test lives in that diff, not upstream.)
- helix: driven through a pty, helix 25.07.1, the version the
  profile was derived from, whose captured capability document is
  byte-identical to it. Every rung reproduced plus a NEW `signatureHelp`,
  which helix fires on entering insert mode now that s134's provider is
  advertised. The `languages.toml` fragment this repo ships is what made
  `hx` resolve the server at all.
- emacs: `emacs --batch`, GNU Emacs 31.1 with built-in eglot
  1.24.31, all eight `ert-info` sections asserted while recording.
  Profile re-derived; eglot grew `$streamingDiagnostics`, `callHierarchy`,
  `diagnostic`, `semanticTokens`, `completion.insertReplaceSupport`,
  `publishDiagnostics.versionSupport` and `rename.prepareSupport`.
- vscode: 16/16, and the server half of that suite had never run
  anywhere. Two repairs got it there, and both had been hiding as an
  ordinary skip:
  - `extension.test.ts` compared the whole of `wolf --version` against
    `PIN.version`. The binary prints two lines and `PIN` records the first
    by its own definition, so the comparison could never succeed. This
    lane had skipped on every pin since the second line was added, never
    on the stale binary the check exists to catch. Found because the
    skip message printed two strings whose first lines were equal.
  - `@vscode/test-electron` 2.5.2 cannot launch a current VS Code on
    macOS: its darwin branch hardcodes `.../MacOS/Electron`, an alias VS
    Code dropped after 1.120, so the 1.136.1 bundle it downloads dies
    ENOENT. Symlinking the name back invalidates the signature and macOS
    SIGKILLs it. Linux takes another branch, which is why CI never saw it.
    `WOLF_VSCODE_EXECUTABLE` lets the lane run against an installed VS Code.

wolf-lsp#7 is CLOSED. Two captures that leaked a home directory and could
not be re-recorded were waived at le06, which recorded that nomad-1 could not
re-capture the vscode one *at all*. It could. Both re-captures are clean and
the exhaustive waiver in `tests/client_recorded.rs` is now empty; the
test's own retirement clause forced the cleanup.

### facsimile is the one narrow red, and the reason is measured

The editor CAN be driven here: `fac` v0.35.0 runs, `pexpect`/`pyte` are
present, and its read-only rungs all answer correctly at the new pin. The
*recorded session* cannot be reproduced, for two client-side reasons:

1. The documented key sequence is stale, because the server's capabilities
   moved under it. At `70bdd35` the server did not advertise
   `completionProvider`; at `982f857` it does, and facsimile PR #5 routes on
   the `initialize` reply, so the editor now opens a completion popup on the
   very keystroke the sequence uses to break the file.
2. facsimile sends exactly one `didChange` per session. This is not a driver
   artifact: a probe making five separate edits three seconds apart, pumping
   the input loop between each, produced zero `didChange`
   notifications. The break/fix round-trip, half the smoke's value, cannot
   be recorded at all.

A transcript missing that rung would replay green forever while covering
less than the one it replaced, so the `70bdd35` capture is kept and its row
keeps the pin it earned. Both findings go to facsimile.

### The mirror, re-read rather than re-asserted

The human's facsimile trunk is unmoved at `a121ab3`, so the citation stands;
three sentences did not, and were re-recorded:

- "`didChange` version is hardcoded to 1" is now an optional `version`
  argument and a live counter (`sync%version = sync%version + 1`) that
  neither of the two call sites connects. The fix is one argument at
  each site, which is a better bug report than "hardcoded" was.
- `patches/STATUS.md`'s "~120 commits past that base" is 38
  (`git rev-list --count 1242ffa..a121ab3`), an estimate nobody had run,
  out by three times.
- `a121ab3` is subject-lined "Bump to 0.35.0" and moves `VERSION` and
  `src/version_module.f90`, leaving `fpm.toml` at `0.34.0`. Three version
  sites, two bumped. Reported upstream; this mirror keeps citing 0.35.0
  because that is what the binary prints.

`handle_request` (still the empty `TODO` stub), `notify_file_closed`'s zero
call sites, the absent `$/cancelRequest` and the absent `shutdown`/`exit`
were all re-verified in the source instead of carried forward.

### Counts, and one upstream wart

67 transcripts (65 re-recorded header-only + 2 new), 11 samples, nine derived
profiles, zero divergences; `cargo xtask ci` green. `release-check 3b` stays
PASS and its SKIP list drops from six captured transcripts to one.

`v0.2.4` has FOUR releases behind the tag: the published one with its four
archives, plus three empty drafts (wolf-lang#226's self-publishing
release racing; `v0.2.3` has the identical shape). Acquisition resolves the
published one, but `gh release list` shows three Draft rows above it, the
shape a human checking "did the release land?" misreads. Recorded in
`vendor/upstream/PIN`, reported upstream, and not compensated for here.

## le06 — 2026-09-02 — the generator tells the truth

The tmLanguage generator stops saying two things the spec does not, the
pin moves to wolf-lang v0.2.3 (`3befc3e`), and a normalizer that had
been leaking absolute paths for eight sprints is caught by the pin bump
that re-recorded them.

The generator, and the two blocks that were the acceptance.
`raw-string` and `generalized-string` each carried `{ "include":
"#interpolation" }` while `[gram.lex.str.raw]` and `[gram.lex.str.gen]`
both say raw-mode; tree-sitter has always agreed, and the v0.2.3 EBNF
this sprint vendors now says it in productions too (`RAW_TEXT ::=
SCALAR*`, `GEN_TEXT ::= (SCALAR - ('"' | NL))*`; neither has an INTERP
alternative). Both rules carry an empty pattern list now. Measured
through wolf-book's own tmLanguage interpreter, before and after:

| block | before | after |
|---|---|---|
| ch02 §2.2 `r"C:\logs\{today}\wolf.log"` | `{`, `today`, `}` in interpolation scopes | one `string.quoted.other.raw.wolf` run, `13..37` |
| solutions `r"([{}])"` | `{`/`}` as hole punctuation | one raw run, `19..25` |
| solutions `r"when (a, b) { c[0] }"` | hole punctuation **and `0` as a numeric literal** | one raw run, `19..39` |

A fourth mover nobody had filed: `re"[a-z]+{2}"`'s regex quantifier
stopped reading as an interpolation hole. wolf-lsp#4 closes.

The hole scans the literals (wolf-lsp#5), and the second half is a
closed match. `#chars` drops straight in, so `'a'` inside
`"{(m + ('a' as int)) as char}"` paints as it does two lines above it.
The nested string ships as `#interpolated-string`, a closed match, and
not as `{ "include": "#strings" }`: that spelling is a reference
cycle (strings -> quoted-string -> interpolation -> strings), and the
one downstream consumer of this file that is not VS Code refuses it:
wolf-book renders every code block through `xtask/src/tm.rs`, which
expands includes eagerly and fails at LOAD with "include cycle through
`#strings` — the interpreter does not support recursion". The result is
no paint at all, book-wide. The closed form reads identically on
both engines, paints `"total"` in `print("{"total":<10}")`, and refuses
what it cannot prove: a nested literal with a brace or an escape
still goes unpainted, the same argument `#chars` has made since
le05. A generator test walks the emitted include graph and fails on any
cycle, so nobody re-introduces this one by accident.

The pin, and two terminals the default was wrong about. `vendor/
upstream/PIN` records `wolf 0.2.3 (wolfgang, pin 3befc3e)` and `lspconf
doctor` is READY here. The re-vendored data is one file:
`spec/grammar.ebnf` gains twelve lines that answer wolf-lang#215:
SCALAR, NL, STR_TEXT, the MULTILINE/RAW/GENERALIZED string productions
and CHAR_TEXT, the ones le05 filed as named-and-undefined. Those
productions are also the first to write `'"""'` and `'#'` as quoted
terminals, and xtask's partition sends every unlisted symbol to
`keyword.operator.wolf`. That default does not hold here: `#` in the
operator scope paints the fence of every `r#"…"#` and, worse, paints a
STRAY `#`, which is a stray byte by `[gram.lex.shebang]` and not
language. Both
join `DELIMITERS` as the literal-form fragments they are, so the emitted
tmLanguage is unchanged by the bump.

wolf-lang#199 gets its cleanest evidence yet. The measurement at le05
showed why the pin clause's width belongs to the builder's clone; here
two clones on ONE BOX at ONE COMMIT disagree. The installed binary prints `pin
3befc3e` (seven); `git rev-parse --short` in this repo's `upstream/`
submodule (22,590 objects) answers `3befc3e8` (eight). So a developer
who follows `vendor/README.md`'s own pin-bump ritual gets a string this
file would have to record as eight digits, and one who installs the
published archive gets seven. PIN records what the ACQUIRED artifact
prints, and says so.

Transcripts: 65 re-recorded, 60 header-only, and 5 that found a bug in
this repo. Every scripted transcript re-recorded at the new pin; sixty
diffs are `@@ -1 +1 @@` with `wolf_pin` the only moved field. That is
what s134 predicted for the eighteen `annotate/*` files, recorded
against a branch binary with the pin unmoved. The caveat retires, and
it is the second consecutive branch-recorded set to re-pin without
moving.

The other five are the normalizer's. `Stage::Paths` is unconditional
because a machine-specific path in a committed artifact is the one thing
no assertion may depend on, and it walked string VALUES only. LSP has
one map whose keys are data: `WorkspaceEdit.changes`,
`{ [uri: DocumentUri]: TextEdit[] }`. A rename or a code-action edit
answered to a client that does not declare `documentChanges` (nvim and
helix) stores its URIs in KEY position and nowhere else, so eight
records across six transcripts shipped a developer's home directory.
The sprint contract named this the "astral-path defect" and predicted
the fixtures root was missing from the elision list; measured, the
fixtures root was never the problem (`workspace fixtures` already
elides to `$WS`), the key-blindness was, and it reached
`vendor/upstream/samples` URIs just as readily. `elide_paths` also
learned the tilde form, because eglot names its workspace folder through
`abbreviate-file-name` and no absolute-prefix match can see `~/…`.

Six of the eight cleared on re-record. The two that did not are captured
sessions predating the fix, one of them recorded on a linux box, and a
script-less transcript cannot be re-recorded by design; they need a
re-CAPTURE, filed as wolf-lsp#7.
`tests/client_recorded.rs` now holds the property over every transcript
and every field, with those two in a waiver that is exhaustive in both
directions: a waived file that stops leaking fails the test too.

The clients. The vscode extension contributes `semanticTokenScopes`,
and the test that enforced their ABSENCE inverts to enforcing that the
mapping covers the server's closed legend exactly, in both directions.
VS Code's fallback for a token type a theme has no rule for is *no
rule*, so serving semantic tokens without a mapping would leave a file
less coloured than the TextMate grammar left it.
Inlay hints needed nothing: there is no contribution point, whether
hints show is the user's `editor.inlayHints.enabled`, and nvim's and
helix's stay off by those editors' own defaults. The README sentence
"semantic tokens and inlay hints are absent, and a test enforces it"
retires. compat rows earn 0.2.3 on measured evidence; Zed keeps its
NO-SESSION caveat with the wasm component re-built locally today.

wolf-lsp#3 closes. The acquire step asked for
`wolf-<shortsha>-linux-x86_64.tar.gz`, a name `xtask dist` has never
published at any tag this repo has pinned. Both fields come out of PIN
now. Two more things would have failed the moment a download succeeded:
the archive is a directory, so `--strip-components=1` is what makes
`.wolf-bin/wolf` the path `lsp_harness::locate` looks for (and puts the
runtime lib beside the binary), and the matrix is three OSes while the
pattern named linux. v0.2.3 publishes an asset for every runner in the
matrix (including the linux/aarch64 one le05 recorded as missing), so
the triple is derived per host. Whether the lane LIGHTS is CI's to
answer; docs/MATRIX.md is re-stamped from a CI result, never from an
edit, so its rows do not yet claim green.

THE SERVER LANE LIT, AND THEN IT WENT RED.
Pushing the acquire fix was the first time `server-lane` had ever
acquired anything (run `33694888387`): the download step and `lspconf
doctor` both passed on ubuntu AND macos, and the next step failed. The
failure was the six captured editor smokes, at pin `70bdd35`, which
`lspconf replay` refuses. That refusal has been documented-red in
`release-check 3b` for four sprints; it had simply never reached CI,
because CI had never had a binary.

So `replay` learns the distinction this repository already draws
everywhere else. A SCRIPTED transcript at another pin means somebody
forgot `lspconf rerecord`, a real error, still exit 2. A SCRIPT-LESS
one cannot be re-recorded by design; it needs a person and an editor.
Those six are a named `SKIP:` now, printed with both pins and the remedy
on every run, and the sixty-five transcripts that ARE at the pin get
replayed instead of the whole lane aborting before the first one.
Nothing that was checked stops being checked: they were never compared
against anything, they were killing the run.

A LANE THAT RUNS FINDS THINGS, AND IT FOUND ONE IMMEDIATELY. With
the six captures skipped, `server-lane` went green on ubuntu (acquire,
`doctor`, replay, one-truth, the five server-gated suites and the seeded
fuzz, all of them for the first time in this repository's history) and
red on macos, at `semantics::a_cancelled_request_completes_promptly_
with_request_cancelled`: `Timeout { awaited: "a
textDocument/publishDiagnostics notification for …/hello.lu", seen:
["response id=1 …"] }`. The two sibling tests in the same file, at 800 ms
and 1500 ms of injected slowness, passed; ubuntu passed all three.

Nothing was wrong with the server, and the first fix was not enough.
`slow_session` sets
`WOLF_QUERY_TEST_SLOW_MS`, which adds that many milliseconds at every
query checkpoint, and then waited on `DEFAULT_TIMEOUT`, a 20 s budget
whose own comment says it exists to cover a COLD non-resident compiler.
Adding one `ms` to it moved the failure from 20 s to 30 s and no
further: `didOpen` -> the first `publishDiagnostics` is an analysis
PIPELINE, not one query, so the setup wait pays the knob an unknown
number of times. Setup now gets `DEFAULT_TIMEOUT + 6 * ms` and the
caller gets `DEFAULT_TIMEOUT + ms` back, because every assertion past
the setup is about one query and handing it the setup's headroom would
let a slow server look prompt. Six is headroom, not a measured count.

Then windows acquired a binary too, `doctor` said READY, and 59 of the
65 transcripts ERRORed, every one of them `timed out waiting for a
textDocument/publishDiagnostics notification for file://D:/a/…`, with an
empty server stderr. The two slashes are the whole bug. A transcript
records document URIs as `file://$WS/…`, which is correct on unix by
accident of SHAPE: the workspace path there starts with `/`, so
`file://` + `/Users/…` is the three-slash form a `file:` URI requires and
eliding the workspace to `$WS` takes the slash with it. On Windows the
workspace is `D:/a/…`, so substitution yields `file://D:/a/…`, in which
`D:` parses as the URI's AUTHORITY. The server normalized what it was
sent and published `file:///D:/a/…`; the harness waited for the string it
had built. `session::file_uri` has always known this (its comment says
so), but replay and drive rebuild URIs by substitution instead of
calling it, so the knowledge never reached them. `expand_workspace` puts
it in one place; on unix the two forms are the same string and nothing
moves.

That fix bought the other half of the same fact. With the URIs
expanding correctly, windows stopped timing out and started
MISMATCHING: `/uri: expected "file://$WS/…", got "file:///$WS/…"`, three
records in each of 59 transcripts. Record and replay are mirrors: on
unix the workspace root supplies the third slash, so the whole library
is written `file://$WS/…`; on windows `file:///D:/a/…` elides to
`file:///$WS/…` unless the slash-prefixed root is elided too.
`elide_paths` now does. Unix is untouched, measured: re-recording all 65
transcripts moves nothing but the `recorded` date. The test that has
asserted "two machines normalize to the same transcript" since ls01 was
building its windows twin by a blunt substring swap (`file://C:/…`, a
URI in which `C:` is the authority and which no windows run emits), so
it agreed about a shape that does not exist. It builds the real one now.

AND THEN IT WAS GREEN ON ALL THREE. Measured at head `8df0f03`:
`server-lane` passes on ubuntu-latest, macos-latest and windows-latest,
every step run and none skipped: acquire, `doctor`, conformance replay,
one-truth, the five server-gated suites and the seeded fuzz. This
repository has never had that before; the lane had never resolved a
binary on any platform.

This is what a dark lane costs. Both bugs were reachable for as long as
the code has existed. One is a plain arithmetic error in a deadline that
needs a 3-core host to see; the other is a missing slash, in both
directions, that needs a Windows host. Neither is visible from one
18-core unix laptop, and CI could not see either until the acquire step
stopped asking for a filename nobody publishes. The MATRIX rows are not
re-stamped from this: a three-OS claim is the release commit's to make
(D35), and `server-lane` drives `lspconf`, not an editor.

Gates. `cargo xtask ci` is green on all 16 checked steps, the
first time this repository has had no red one; seven stay PENDING on a
human act, as before. `replay` is 65 ok / 6 named skips, `onetruth` 10
samples x 9 profiles with zero divergences, `doctor` READY,
`grammar-drift`, `config-check`, `compat-check`, `sync-pin`,
`nvim-check`, `emacs-check`, `independence` and `fixtures-check` green,
and the workspace suite passes. On the branch, CI is green on `test`,
`independence`, `nvim plugin`, `vscode extension`, `vscode package`,
`emacs mode`, `helix config` and `zed extension` across the three
tier-1 OSes.

A rig note that changed a verdict. `/opt/homebrew/bin/cargo`
precedes `~/.cargo/bin` on this box's PATH and is not a rustup shim, so
it ignores `rust-toolchain.toml`: gates run through it were 1.98.0
Homebrew, not the pinned 1.97.1, and a `collapsible_if` that is `-D
warnings` under the pin passed silently under it. The same PATH is why
`--target wasm32-wasip2` reported "can't find crate for core": cargo
1.97.1 spawning rustc 1.98.0, whose wasm std is not installed. Run the
gates here as `env PATH="$HOME/.cargo/bin:$PATH" cargo …`.

## s134 transcripts — 2026-09-02 — the server annotates (pinned at le06)

The server annotates: signature help, semantic tokens, inlay hints.
Recorded against the wolf-lang `s134` branch binary with the pin unmoved:
eighteen new transcripts under `transcripts/annotate/` (one script per rung
per maintained client: fackr, facsimile, nvim, vscode, helix, emacs), the
forty-seven existing ones re-recorded with the `initialize` answer as their
only diff (three providers gained), `lifecycle/unknown-method` re-targeted
at what the server still refuses. `lspconf`'s script DSL learned `req
signatureHelp <file> <l:c>`, `req semanticTokens <file> [l:c-l:c]` (a
range means `/range`) and `req inlayHint <file> <l:c-l:c>`. The answers
differ per profile by the profile's own declarations: the doc rides as
markdown where `signatureHelp.signatureInformation.documentationFormat`
lists it and plain text where the client declares nothing (facsimile
issues the request without declaring it, answered on merit, s122's
posture). `lspconf bench` before/after the s134 binary on the same
machine: `diagnostics-after-edit` p95 110.6 → 110.8 ms (p50 107.7 →
106.6), hover p95 0.2 → 0.1, cold 4.1 → 4.4, every class inside its
budget. MATRIX gains the three rows. Nothing in the clients moved:
the vscode extension still contributes no `semanticTokenScopes` and its
test still enforces that (a client packaging decision for le06, now that
the server serves them), nvim's and helix's inlay hints stay off by their
own defaults, and the extension's README sentence on the two absences
is le06's to retire at the re-pin.

## le05 — 2026-09-02 — the editors navigate

The pin moves to wolf-lang v0.2.2 (`8cda3aa`), the transcripts move
with it, and three documents that described a client stop being true
about it.

The pin, and wolf-lang#199 answered. `vendor/upstream/PIN` records
`wolf 0.2.2 (wolfgang, pin 8cda3aa)`, measured from the binary installed
on nomad-1, and `lspconf doctor` is GREEN here: `READY —
/Users/…/.local/bin/wolf serves LSP at pin 8cda3aa`. The re-vendored data
is one file: `spec/grammar.ebnf` takes the v0.2.2 deltas, and all ten
samples are byte-identical across the two tags.

The clause is seven hex digits where le04's was eight, and the reason was
measured here. `git rev-parse --short` sizes its
AUTO abbreviation to the object count of the clone it runs in, so the
width comes from the builder's clone and not from the commit: in a
2086-object clone `8cda3aa41…` abbreviates to `8cda3aa` and the binary
built there prints `pin 8cda3aa`; the same commit built from a full clone
of wolf-lang would print `pin 8cda3aa4`, and `doctor` would refuse it. The
PIN is doing its job: recording what ONE binary prints and
refusing everything else. Loosening it to accept a prefix would accept a
stale binary, the failure the mechanism exists to prevent. The
defect is upstream in D57's clause, it stays filed as wolf-lang#199,
and `docs/COMPAT.md` now states the consequence for anyone who builds
their own `wolf` instead of acquiring the published one.

The transcripts are at the pin, and s133's caveat is retired. All
47 scripted transcripts re-recorded; every diff is `@@ -1 +1 @@` and
the only field that moved is `wolf_pin`. The eighteen `navigation/*` files
are the ones that mattered: they were recorded at le04 against the wolf-lang
`s133` branch binary with the pin unmoved, predicting a header-only
diff at the re-pin. Measured: the `initialize` answer still carries
`definitionProvider`, `referencesProvider` and `renameProvider:
{prepareProvider: true}`, byte-identical. Every navigation row in
`docs/MATRIX.md` is now pinned by a transcript taken from a tagged
release build. `replay` 47/47, `onetruth` 10 samples × 9 profiles with
zero divergences, `verify` green. The six captured editor smokes are
NOT re-captured and still refuse replay at their own pin (`70bdd35`;
`67c977f` for fackr), which is the standing posture and the whole of what
keeps release-check 3b red.

`cap` is a contextual keyword. v0.2.2's `region_cap ::= 'cap' ':'
expr` (s132, `[mem.region.cap.1]`) put a new word terminal in the pinned
grammar, and `grammar-drift` refused to generate until it was classified,
which is what that gate is for. It joins `rc` and `pool` in
xtask's `CONTEXTUAL` list: contextual, not coloured, because `cap` is an
ordinary local in any code that measures one.

A stale test, red before this sprint touched it. `tests/negotiation.rs`
asserted that `textDocument/rename` answers `-32601`. s133 implemented
rename and did not update the list, so the test failed against any binary
that serves the capability `docs/MATRIX.md` credits it with, including at
trunk's own pin, measured. `signatureHelp` takes its place as the
real-but-unimplemented shape, and the positive half is now asserted too:
definition, references and rename must NOT answer MethodNotFound, so
moving a method off that list can never quietly mean "we stopped testing
it".

The acquire lane's darkness has a new owner: us. Measured 2026-09-02,
`gh release list --repo wolffe-lang/wolf-lang` reports v0.2.2 as
Latest, not Draft, carrying three tier-1 archives, and an
unauthenticated request for the download URL answers `200`.
wolf-lang#200 is resolved and `release-check` step 0, a step whose
reason had been rewritten twice as the world moved, is a PASS for the
first time. What still keeps `server-lane` dark is a stale glob in this
repo: `.github/workflows/ci.yml` asks for
`wolf-<shortsha>-linux-x86_64.tar.gz` while `xtask dist` publishes
`wolf-<version>-<target-triple>.tar.gz`, filed as wolf-lsp#3, with the
two things a fix has to get right. It is recorded here instead of
rewriting a CI lane this box cannot run, and the matrix rows say "dark:
acquire glob stale" instead of "no pin-matched artifact", which had
stopped being true. (One real upstream gap remains: no linux/aarch64 archive at this
tag; wolf-lang trunk `4d9683d` repairs it for the next.)

The facsimile mirror stops describing an editor that no longer exists.
Re-read against facsimile trunk `a121ab3` (v0.35.0), whose PR #5
(merge `2f5d5f4`) closed FortranGoingOnForty/facsimile#4, the issue filed
at le04. Every sentence below was true when written and is not now:

- *"the client's static capability table still gates the keys off"* →
  routing reads the server's own advertised capabilities. `lsp_server_t`
  carries nine `supports_*` fields filled from the `initialize` reply, and
  `server_serves()` consults them; the static table is demoted in its own
  comment to "the floor used before that reply arrives". All three
  navigation rows are reachable in that editor now, and not only
  answerable by the server.
- *"its definition parser reads `Location[]` while it declares
  `linkSupport: true`"* → `definition_target()` parses `LocationLink`,
  preferring `targetSelectionRange`. Of the two one-line fixes offered in
  `docs/SERVER-CONSTRAINTS.md`, facsimile took the one that makes its own
  declaration true.
- *"completion must be a `CompletionList` — a bare array yields zero
  items"* → the popup falls through to a bare `CompletionItem[]`, with the
  wolf-shaped failure named in its comment.
- *"the capability flags drive facsimile's request routing"* and
  *"`CAP_DIAGNOSTICS` is read by no routing code anywhere"* → both
  retired; nine capabilities have call sites and `server_serves`
  special-cases diagnostics by name.
- *"three real parts of wolf lexical structure are out of reach"* → two.
  `TOKEN_INTERP` is a tenth token class with a theme role of its own
  (`syntax.interp`), driven by a new `interpolated_strings` language flag
  that `load_wolf_syntax` sets because every wolf string is an f-string.
  `{{`/`}}` are recognised now instead of invisible. What is still out of
  reach is the expression *inside* a hole.
- *"in worktree, uncommitted"* (every row of `patches/STATUS.md`) →
  upstreamed, as one squashed commit `21e58aa`, which means the
  one-PR-per-group decomposition never happened and there is nothing in
  facsimile's history to point the labels at. Flagged there, with the
  number collision it creates: that table's own "PR5" is an unwritten
  offer, unrelated to facsimile's real PR #5.
- *"facsimile's Python table lists `\"` before the triple form and has
  exactly that bug today"* → fixed upstream at `d9fafb3`, whose sibling
  `c6f8878` is `docs/UPSTREAM.md`'s PR6. That row moves to `MERGED`,
  re-verified against trunk.
- A new section records what the mirror never had: `note_lsp_error`,
  the one-message channel that finally makes an LSP failure visible. Keys
  used to fail silently: the messages existed but went through
  `set_status_message`, which does not set `g_lsp_ui_changed`, so the main
  loop never redrew. `note_unserved_capability` now tells a user "wolf lsp
  does not serve go-to-definition" instead of letting the key do nothing,
  which is one more reason `wolf lsp` must keep answering `-32601` with
  the method it refused.

Gate posture. `doctor` GREEN, `verify` green, `replay` 47/47 scripted,
`onetruth` zero divergences, `config-check`, `grammar-drift`,
`compat-check`, `nvim-check`, `independence`, `vendor-check`,
`fixtures-check`, `sync-pin` all green, and the Rust suite passes.
`cargo xtask ci` is red on one step, `release-check 3b`: the six
captured editor smokes, which cannot be cleared without driving six real
editors and which `docs/MATRIX.md` has named as owed since le01. Measured
on this box: trunk was red on five release-check steps (2a, 2b, 3b, 5a,
5b), and one is left. The range in every `compat.json` moves to a
0.2.2 pin range, one version wide, as `plugin_spec.lua` asserts and the
pre-1.0 posture requires.

## s133-transcripts — 2026-09-02 — the server navigates

wolf-lang's s133 branch serves `textDocument/definition`,
`textDocument/references` and `textDocument/rename` (+`prepareRename`),
wolf-lang#208's three dead keys. This branch is the harness half,
recorded against that branch's binary with the pin UNMOVED:
`vendor/upstream/PIN` still names `v0.2.1`, every transcript header
still says so, and the sessions were driven with `WOLF_BIN` pointed at
a `wolf 0.2.1+dev` build of `s133` (the Doctor's version check was
satisfied by a local, uncommitted edit of the PIN's `version` line for
the duration of the recording, which is what these bytes were earned
against). le05 re-pins at the tag that carries s133
and re-records; that is expected to be a header-only diff.

21 new scripted sessions. `transcripts/navigation/` holds one script
per rung per maintained client profile (`definition-`, `references-`,
`rename-` × fackr, facsimile, nvim, vscode, helix, emacs) over
`resolve/two_mod` (a cross-file item, a module name) and `hello.lu` (a
local, a prelude name). The request lines are identical across the six
and the answers are not: `LocationLink[]` to the five
profiles that declare `linkSupport`, `Location[]` to helix;
`documentChanges` to the five that declare
`workspaceEdit.documentChanges`, the `changes` map to nvim. Rename's
refusal set rides every one of them as `-32803` errors, and
`docs/COMPAT.md` states it in a table. `transcripts/encoding/` gains
`astral-navigate-{utf8,utf16,utf32}`, the astral-utf16 shape applied to
navigation: the same `bmp` requested and answered at three different
columns.

The capability snapshot regains three providers. All 26 existing
sessions re-recorded: every diff is the header date plus
`definitionProvider: true`, `referencesProvider: true`,
`renameProvider: {prepareProvider: true}` in the `initialize` answer,
byte-identical otherwise, which is the regression claim for everything
s122 and before served. `lifecycle/unknown-method` probed
`textDocument/definition` as its unimplemented method and now probes
`signatureHelp` (s134's), since the old probe is answered.

Two harness changes. `lspconf`'s script DSL learned `definition`,
`references … decl|nodecl`, `prepareRename` and `rename … <newName>`
(the `raw` escape hatch would have done, but a verb per rung keeps the
scripts reviewable). The `set:` matcher accepts `null`: the array-
valued methods may all answer "nothing here", and a null is not a set of
anything; it matches only itself.

MATRIX gains a capability-rows table (what the server serves and
which transcript pins it per client); SERVER-CONSTRAINTS records
where facsimile's two response-shape traps landed: the server follows
the protocol (bare completion array; `LocationLink[]` to a `linkSupport`
declaration, facsimile's own), and the one-line fix is facsimile's,
filed on FortranGoingOnForty/facsimile#4 together with the static
capability table that still gates F12/Shift+F12/F2 off. The `lspconf
bench` table before/after the s133 binary: `diagnostics-after-edit` p95
105.7 → 105.7 ms (p50 104.9 → 104.6), so the number near perception
holds.

## le04 — 2026-09-01 — the pin and the escape

The upstream pin advances to `75fd2d0`, the `v0.2.1` release tag, and is
the first pin this repo has ever placed *at* a tag instead of on an
off-tag trunk commit, which changes two things and re-lights one gate's
reason.

The version string loses its `+dev`. D57 grants the release stamp
only when the builder sets `WOLF_RELEASE=v{version}` *and* that exact
tag points at HEAD, so this pin records the bare
`wolf 0.2.1 (wolfgang, pin 75fd2d0b)`. `doctor` says READY on it and
`compat`'s `version_number` (which learned semver build metadata at
le03) reads `0.2.1` off it unchanged, with the pin clause correctly
not mistaken for a version (both now asserted).

Two things about that string were measured, and both
contradicted the obvious guess. The pin clause is *eight* hex digits,
not seven: wolf-lang's own stamp runs `git rev-parse --short` with
git's auto width, which has grown past seven in a full clone of that
repo. And this repo's README recipe, a hand-rolled `cargo build` with
`WOLF_COMMIT=$(… --short=7 …)` in front of it, could not have produced
the pinned string at all, on two counts: it never grants the release
half, and it disagrees on the width. The recipe now runs upstream's own
`cargo xtask dist`, so the stamp is upstream's answer instead of our
restatement of it.

The ritual, in full. Re-vendored (samples byte-identical,
`grammar.ebnf` moves). All 26 scripted sessions re-recorded; replay and
onetruth green over 10 samples × 9 profiles, zero divergences. Every
re-recording is a one-line diff, with only the header's date and
`wolf_pin` moving, so the server's wire behaviour is byte-identical across
`83f83bb..v0.2.1`, which is what a patch release ought to look like and
is worth having checked. Compat rows earn `0.2.1`,
COMPAT regenerated, MATRIX re-stamped.

The escape reaches the editors. tree-sitter-wolf re-pins at its le04
head `bba5274`: v0.2.1's `UNI_ESC` bounds `\u{…}` at one to six hex
digits (wolf-lang#189, closed at the prose's letter), and the grammar
takes the bound where it can. Zed's shipped `highlights.scm` needed no
re-sync, since the queries are byte-identical at this bump, and the captures
were spot-verified with the shipped queries: `'\u{4}'`, `'\u{000041}'`
and `'\u{1F43A}'` still `@constant.character`, the in-string escape
still `@constant.character.escape`, and the seven-digit `'\u{0000041}'`
goes unpainted, which is the refusal a tree-sitter grammar can
express. The VS Code TextMate char rule takes the same bound: it had
written `HEX_DIGIT+` straight from the old `CHAR_ESC` while
`syntax/wolf.vim` already wrote `\x\{1,6}`, so the two editors disagreed,
and the amendment says vim was right.

Three pieces of prose were wrong rather than stale, and are fixed
instead of re-stamped:

- `wolf-mode.el`'s syntax table said "No character literal in wolf",
  false since s121/D58, and this pin's whole subject is the char escape.
  The behaviour is kept (a `'` that opened a string would swallow every
  apostrophe in every comment); the reason is corrected, and the
  unpainted literal is named as owed.
- `UPSTREAM.md`'s tree-sitter-wolf row described an empty seed repo and
  commented-out grammar blocks, three sprints after le02 wrote that
  grammar and made the blocks live. Flipped to `MERGED` with the true
  note. That file's own preamble is about this failure, so the
  "what refreshes this file" paragraph now names both directions it has
  been caught in.
- `release-check` step 0 said "no tagged wolf-lang release exists",
  false since v0.1.0. Its blocker today is below.

Standing obligations, re-checked and re-stated, none absorbed:

1. Zed and JetBrains have still never been run. Zed's wasm build was
   re-run locally at this pin (its compat row keeps the caveat in full);
   `profiles/zed.json` and `transcripts/zed/smoke.jsonl` are still owed,
   and JetBrains stays `NEVER` by design (T3).
2. The six captured editor smokes keep their recorded pins
   (`70bdd35`; `67c977f` for fackr) and refuse replay at `75fd2d0`, so
   release-check 3b is red on this until someone drives each
   real editor again. Re-capturing them was not this sprint's act.
3. The Windows stdio quarantine stands at `75fd2d0`: re-read at the
   new pin, the three stdio publish tests in wolf-lang's
   `lsp_one_truth.rs` are still `#[cfg_attr(windows, ignore)]`
   (backlog `lsp-windows-stdio`), byte-identical to `83f83bb`.
4. The fackr/facsimile patch series still have their re-verification
   obligation: unpinned upstreams, series written against one commit.
   Their inventory ledgers were re-read, not re-stamped:
   `BUILTIN_TYPES` is byte-identical across `83f83bb..v0.2.1`, so the
   drift is still seventeen names, neither wider nor narrower.
5. The astral-plane gap stays open, and it was measured here rather than
   repeated: a sweep of the whole 467-file corpus finds zero ZWJ and
   zero combining marks, in raw bytes or escape-spelled, while the spec
   now *uses* a combining pair as a worked example (`'e\u{301}'` is two
   scalars). `fixtures/astral.lu` stays under its gap entry.
6. The acquire step stays dark, for a NEW reason. Every earlier pin
   was an off-tag sha no published asset could match. This one is a
   release tag and wolf-lang's v0.2.1 release *does* carry four tier-1
   assets, but the release is a DRAFT, as is v0.2.0; only v0.1.0 is
   published. A draft's assets sit behind an `untagged-…` URL and need
   an authenticated request, so a user still cannot acquire the binary
   these clients are verified against. Reported upstream, not worked
   around. Only CI can make the three-OS server-lane claim (D35).

Known gaps: D67 (ruled 2026-09-01) makes pattern separators
required (`','` separates fields and `'..'` follows a separator like
one more member) and wolf-lang's s131 lands the wolfgang tightening on
trunk this wave, after this pin. The editors do NOT
take it here; they take it at their next pin (le05-era). Until then
tree-sitter-wolf still parses `Point { x .. }`, so a lax-comma file that
highlights cleanly today will start refusing under a future `wolfc`,
which is expected and not a regression. (`Point { x y z }` and
`(a b)`, the other laxities D67 names, already fail to parse in the
pinned grammar, so one spelling changes for the editors.) D67
names wolf-lang#190 as its tracker, but that issue is CLOSED
(`COMPLETED`, 2026-09-01, seconds after the v0.2.1 release draft) while
its own last comment says it stays open. Flagged on the issue and not
reopened, since reopening is the orchestrator's call.

## le03 — 2026-08-31 — the grammar catches up

The upstream pin advances four days (s121–s129 drift) to `83f83bb`,
under the ritual: re-vendored (samples byte-identical, `grammar.ebnf`
moves), all 26 scripted sessions re-recorded, replay and onetruth
green over 10 samples × 9 profiles with zero divergences. The pinned
version string is now the `WOLF_COMMIT`-stamped build's (D57: an
unstamped build prints `+dev.unknown`, which is the stale-binary hole
doctor exists to close), and the compat machinery reads through the
semver build metadata.

tree-sitter-wolf re-pins at its le03 head `09b3ca3` (char literals
(`[gram.lex.char]`, D58), D63 binder comma groups, struct patterns
(`[gram.pat.struct]`)) with Zed's shipped `highlights.scm` re-synced
and the captures verified over the new nodes: char literals as
`@constant.character`, struct-pattern heads as `@type`, fields as
`@variable.other.member`, group binders as locals definitions. The
type inventories catch up too: `char` joined `BUILTIN_TYPES` at s121,
so the vscode TextMate grammar (which also gains a closed char rule
and `#![…]` attributes), `syntax/wolf.vim` and `wolf-mode.el` all
paint it. Trunk CI was red since the le02 merge, which flipped the
grammar blocks live without flipping `config-check`, and the gate
now asserts the live posture instead: one grammar pin, two spellings,
held equal.

Standing obligations, re-checked and re-stated, none absorbed:

1. Zed and JetBrains have still never been run. Zed's wasm build
   was re-run locally at this pin (its compat row keeps the caveat in
   full); `profiles/zed.json` and `transcripts/zed/smoke.jsonl` are
   still owed, and JetBrains stays `NEVER` by design (T3).
2. The six captured editor smokes keep their recorded pins
   (`70bdd35`; `67c977f` for fackr) and refuse replay at `83f83bb`, so
   release-check 3b is red on this until someone drives each
   real editor again. Re-capturing them was not this sprint's act.
3. The Windows stdio quarantine stands at `83f83bb`: the three
   stdio publish tests in wolf-lang's `lsp_one_truth.rs` are still
   `#[cfg_attr(windows, ignore)]` (backlog `lsp-windows-stdio`).
4. The fackr/facsimile patch series still have their
   re-verification obligation (unpinned upstreams, series written
   against one commit) and their inventory ledgers' stale notes
   widened: the builtin type set is seventeen names now.
5. The astral-plane gap stays open: the `83f83bb` char-era
   witnesses add astral char literals, but no corpus sample carries
   combining marks or ZWJ, so `fixtures/astral.lu` stays under its
   gap entry.
6. The acquire step stays dark until wolf-lang publishes an
   artifact at this pin (v0.1.0 and v0.2.0 are ancestors of the pin,
   not at it), and only CI can make the three-OS server-lane claim
   (D35).

## le01 / le02 — 2026-08-28 — the editors go live at a real pin

The upstream pin advances seventeen days (s97–s120 drift) to f9ee9aa:
all 26 scripted sessions re-recorded, replay and onetruth green over
10 samples × 9 profiles with zero divergences. Helix and Zed
highlighting goes live (tree-sitter-wolf pinned at 0458cdf, Zed
ships its grammar key and highlights.scm), closing the track's
largest standing gap. The VS Code grammar snapshots re-recorded (the
extracted EBNF now carries the full precedence climb, so `==` and
`&&` are one token each). The upstream ledger was reconciled against
reality: six facsimile rows flipped NOT SUBMITTED → MERGED, and the
expired "wolf-lang tags no release" blanket retired. v0.1.0 shipped
2026-08-12, so the compat rows now earn a real 0.1.0 pin range.

## Quiet — 2026-08-12 → 2026-08-27

Two housekeeping commits only (GPL-3.0-or-later across server and
clients per D41 as amended; a prose pass correcting stale counts).
The standing obligations owed out of the track stood as written: Zed
and JetBrains capability profiles never run (stamped NEVER, not
dated), no tree-sitter grammar (until le02 above), and the Windows
stdio quarantine. Nothing was published anywhere: every channel is
built and rehearsed offline, gated on a human act.

## ls00–ls07 — 2026-08-09/10 — the whole editor layer, in one arc

The track's first arc, opened and closed in two days:

- ls00: workspace, three-OS CI, the wolf-as-binary pin strategy
  (the server is `wolf lsp` itself; this repo never builds the
  compiler in CI), and the transcript format.
- ls01: `lspconf`, the conformance harness: recorded JSON-RPC
  record/replay, capability profiles, position-encoding and
  cancellation suites, seeded partial-edit fuzz, latency budgets, and
  `onetruth`, which checks LSP diagnostics == build diagnostics per
  sample (D34 made checkable; it found and closed DIV-LSP-001).
- ls02/ls03: the daily drivers: fackr (utf-32 profile, 19-record
  live smoke) and facsimile (utf-16 profile, 15-record smoke), each
  with integration docs, patch sets, and a server-constraints ledger.
- ls04/ls05: the mainstream pair: `wolf.nvim` (dual-purpose
  native/lspconfig entry, spec-derived syntax, checkhealth, vimdoc;
  20-record live smoke negotiating utf-8) and the VS Code extension
  (spec-derived TextMate grammar with a drift gate, 42-record real
  session under xvfb, vsix installs clean at 316KB).
- ls06: the config tier: Helix and Emacs (eglot) exercised with
  recorded sessions, Zed built for wasm32-wasip2, JetBrains
  documented with a NEVER stamp; `docs/MATRIX.md` with
  staleness stamps and a promotion policy.
- ls07: packaging and release: compat schema with earned ranges,
  `release-check`, distribution docs naming the human act each
  channel waits on, and the upstream patch ledger.

Nine matrix rows, six with a recorded session, two never run at all,
and the matrix says which is which.
