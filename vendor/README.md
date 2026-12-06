# vendor/upstream

A tracked **data** snapshot of wolf-lang at the commit recorded in
`upstream/PIN` — byte-identical to the `upstream/` submodule at that pin.

It holds exactly five things:

- `PIN` — the sha, the `wolf --version` string that sha produces, and whether
  `wolf lsp` exists at it.
- `spec/grammar.ebnf` — ls05's TextMate/tree-sitter drift check reads it.
- `spec/anchors.json` — the spec's own index of clause anchors. The
  type-names gate (`cargo xtask type-names-check`, wolf-lsp#24) reads its
  `type.<name>` anchors as the candidate set of type-position names the spec
  has introduced, and asks the ACQUIRED binary which of them resolve. Vendored
  at tl07 because the builtin type set is not derivable from the EBNF and
  `prelude.rs` is compiler source, which this directory never carries.
- `spec/prelude.json` — wolf's published prelude list (`wolf prelude
  --json`, schema `wolf-prelude/0`, wolf-lang s212 at `6b5db762`; ruling
  #39 = B), vendored since tl18's pin at v0.2.25 (first released at v0.2.24).
  The type-names gate's candidate set is its `builtin_type` and `type`
  entries (25 at v0.2.25; 26 at v0.2.26, `never` the one new; 26 still at
  v0.2.29, whose thirty new names are all functions; 26 still at v0.2.30,
  whose eleven new names are all functions; 26 still at v0.2.32, whose
  seven new names, all at v0.2.31, are all functions; 26 still at v0.2.33,
  whose five new names are all functions; 26 still at v0.2.34, whose seven
  new names are all functions and whose one new mark, `busy`, is no type; 26
  still at v0.2.35, whose thirteen new names are all functions; 27 at
  v0.2.36, `VaList` the one new `type` beside six functions; 27 still at
  v0.2.41, whose thirty-four new names are all functions; 27 still at
  v0.2.42, whose one new name, `os_hostname`, is a function), and the gate
  also requires the pinned compiler's
  `wolf prelude --json` to be the same bytes; `vendor-check` compares the
  file with the submodule both ways.
- `samples/` + `samples.toml` — the only `.lu` files any test in this repo may
  touch, and the editor reason each was picked.

At v0.2.45 the prelude still has 27 type candidates: its 18 new names are
functions. The grammar and all seventeen samples are unchanged from v0.2.42.

## Why this exists, and why CI never builds the compiler

The interpreter track paid for this lesson: the upstream repo is **private**
and org policy disables deploy keys, so CI cannot clone the submodule at all
(`wolf-interp/vendor/README.md`). A tracked snapshot keeps CI hermetic.

This track adds a second reason. wolf-lang is a **binary** dependency here, not
a source one: `wolf lsp` is a program this repo drives over stdio, so building
the whole compiler in every job would be a multi-minute tax on a repo whose own
code compiles in seconds — to produce something the acquisition step is
supposed to *download*. CI acquires the tier-1 artifact wolf-lang's
`xtask dist` publishes, keyed by `PIN`, or it acquires nothing and says so.

**There is no third option.** No vendored compiler source, no cargo dependency
on any `wolf_*` crate, no `cargo build` in `upstream/`. `cargo xtask
independence` enforces all three.

## Rules

- **Never edit files here by hand.** Re-vendor on pin bumps (below).
- **Never reformat a sample.** Corpus bytes are canonical `wolf fmt` output at
  a STYLE_VERSION; reformatting forks the pin. A sample whose bytes change is a
  pin bump, in its own commit.
- If a sample looks wrong, that is a finding to report upstream, not a patch to
  apply here.
- Retire this directory if wolf-lang becomes readable to CI (public at v1, or
  deploy keys enabled).

## The submodule

`upstream/` is the wolf-lang repo as a git submodule pinned to an exact commit.
It is the pin's source of truth and a **local convenience** — a developer may
`cargo build --release` there to get a `wolf` binary — but it is never the CI
acquisition path. A fresh clone does not need it:

```sh
git submodule update --init upstream    # optional; local only
```

Everything in this repo falls back to `vendor/upstream/` when the submodule is
absent (`lsp_harness::upstream_root`), which is always the case in CI.

## The pin-bump ritual

One commit, touching the `upstream` gitlink, `vendor/upstream/**`, and nothing
else. Subject: `upstream: pin bumped to <short> (<reason>); re-vendored`.

```sh
# 1. Move the submodule to the new commit.
git -C upstream fetch
git -C upstream checkout <sha>

# 2. Re-vendor the data. Sample paths are corpus-relative, so this is a
#    mechanical copy — read samples.toml for the list, never improvise one.
mkdir -p vendor/upstream/spec
cp upstream/spec/grammar.ebnf vendor/upstream/spec/grammar.ebnf
cp upstream/spec/anchors.json vendor/upstream/spec/anchors.json
cp upstream/spec/prelude.json vendor/upstream/spec/prelude.json
#    …and each `path` from samples.toml, from upstream/corpus/<path>
#      to vendor/upstream/samples/<path>.

# 3. Record the new pin. `version` must be what the NEW binary prints.
git -C upstream rev-parse HEAD          # -> commit
cargo build --release --manifest-path upstream/Cargo.toml
./upstream/target/release/wolf --version   # -> version
#    …and flip `serves_lsp = true` the pin that first ships `wolf lsp`
#      (wolf-lang s52). That flip is what lights up every dark CI lane.

# 4. Verify and commit.
cargo xtask sync-pin
git add upstream vendor/upstream
```

`cargo xtask sync-pin` compares the snapshot to the submodule byte-for-byte in
both directions (a stale extra file in `vendor/` is drift too) and validates
`PIN` and `samples.toml` even when the submodule is absent. It runs in CI, where
only the second half can execute.
