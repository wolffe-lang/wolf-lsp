//! Imported-module navigation must not depend on which editor tabs are open.

mod support;

use std::path::{Path, PathBuf};
use std::time::Instant;

use lsp_harness::session::file_uri;
use serde_json::{Value, json};

const MAIN: &str = "\
use checkout

fn main() -> !int {
    match checkout.inspect(\"p\") {
        checkout.State.Foreign => 1,
        checkout.State.Clean => 0,
    }
}
";

const CHECKOUT: &str = "\
use common

pub enum State {
    Foreign,
    Clean,
}

pub fn inspect(path: str) -> State {
    if common.empty(path) { State.Foreign } else { State.Clean }
}

pub fn score(state: State) -> int {
    match state {
        State.Foreign => 1,
        State.Clean => 0,
    }
}
";

const COMMON: &str = "pub fn empty(s: str) -> bool { s.len == 0 }\n";

struct Workspace(PathBuf);

impl Workspace {
    fn new() -> Self {
        static NEXT: std::sync::atomic::AtomicUsize = std::sync::atomic::AtomicUsize::new(0);
        let serial = NEXT.fetch_add(1, std::sync::atomic::Ordering::Relaxed);
        let root = std::env::temp_dir().join(format!(
            "wolf-member-navigation-{}-{serial}",
            std::process::id()
        ));
        for (name, text) in [
            ("main.lu", MAIN),
            ("checkout/checkout.lu", CHECKOUT),
            ("common/common.lu", COMMON),
            ("alpha/alpha.lu", "pub fn alpha() -> int { 1 }\n"),
            ("beta/beta.lu", "pub fn beta() -> int { 2 }\n"),
            ("gamma/gamma.lu", "pub fn gamma() -> int { 3 }\n"),
            ("delta/delta.lu", "pub fn delta() -> int { 4 }\n"),
            ("epsilon/epsilon.lu", "pub fn epsilon() -> int { 5 }\n"),
        ] {
            let path = root.join(name);
            std::fs::create_dir_all(path.parent().expect("parent")).expect("workspace directory");
            std::fs::write(path, text).expect("workspace file");
        }
        Self(root.canonicalize().expect("canonical workspace"))
    }
}

impl Drop for Workspace {
    fn drop(&mut self) {
        std::fs::remove_dir_all(&self.0).expect("remove workspace");
    }
}

fn occurrences(path: &Path, text: &str) -> Vec<Value> {
    text.lines()
        .enumerate()
        .flat_map(|(line, text)| {
            text.match_indices("Foreign").map(move |(character, _)| {
                json!({"uri": file_uri(path), "range": {
                    "start": {"line": line, "character": character},
                    "end": {"line": line, "character": character + "Foreign".len()}
                }})
            })
        })
        .collect()
}

fn sorted_locations(value: &Value) -> Vec<String> {
    let mut result: Vec<_> = value
        .as_array()
        .expect("navigation must answer with locations")
        .iter()
        .map(Value::to_string)
        .collect();
    result.sort();
    result
}

fn variant_navigation(occurrence: usize, seven_tabs: bool, importer_open: bool) {
    let Some(server) = support::server() else {
        return;
    };
    let workspace = Workspace::new();
    let mut session = server.session(&workspace.0, &server.profile("minimal"));
    let mut tabs = vec!["checkout/checkout.lu"];
    if seven_tabs {
        tabs.extend([
            "common/common.lu",
            "alpha/alpha.lu",
            "beta/beta.lu",
            "gamma/gamma.lu",
            "delta/delta.lu",
            "epsilon/epsilon.lu",
        ]);
    }
    if importer_open {
        tabs.push("main.lu");
    }
    for name in tabs {
        let path = workspace.0.join(name);
        let uri = file_uri(&path);
        session
            .notify(
                "textDocument/didOpen",
                json!({"textDocument": {"uri": uri, "languageId": "wolf", "version": 1,
                    "text": std::fs::read_to_string(&path).expect("open text")}}),
            )
            .expect("didOpen");
        session
            .notification(
                "textDocument/publishDiagnostics",
                Some(&uri),
                Instant::now(),
            )
            .expect("diagnostics barrier");
    }
    let mut expected = occurrences(&workspace.0.join("checkout/checkout.lu"), CHECKOUT);
    let origin = expected[occurrence].clone();
    let declaration = expected[0].clone();
    expected.extend(occurrences(&workspace.0.join("main.lu"), MAIN));
    let mut answers = Vec::new();
    for include in [false, true] {
        let id = session
            .request(
                "textDocument/references",
                json!({"textDocument": {"uri": origin["uri"]},
                    "position": origin["range"]["start"],
                    "context": {"includeDeclaration": include}}),
            )
            .expect("references request");
        let (answer, _) = session
            .response(id, Instant::now())
            .expect("references response");
        answers.push((include, answer));
    }
    let id = session
        .request(
            "textDocument/definition",
            json!({"textDocument": {"uri": origin["uri"]},
                "position": origin["range"]["start"]}),
        )
        .expect("definition request");
    let (definition, _) = session
        .response(id, Instant::now())
        .expect("definition response");
    session.shutdown_exit().expect("clean server shutdown");

    for (include, answer) in answers {
        let wanted: Vec<_> = expected
            .iter()
            .filter(|location| include || **location != declaration)
            .cloned()
            .collect();
        assert_eq!(
            sorted_locations(&answer["result"]),
            sorted_locations(&json!(wanted)),
            "every constructor and pattern must be reachable, includeDeclaration={include}: {answer}"
        );
    }
    assert_eq!(definition["result"], json!([declaration]));
}

#[test]
fn variant_references_from_declaration_with_importer_closed() {
    variant_navigation(0, false, false);
}

#[test]
fn variant_references_from_constructor_with_importer_closed() {
    variant_navigation(1, false, false);
}

#[test]
fn variant_references_from_pattern_with_importer_closed() {
    variant_navigation(2, false, false);
}

#[test]
fn variant_references_with_seven_module_tabs_and_root_closed() {
    variant_navigation(0, true, false);
}

#[test]
fn variant_references_with_importer_open_are_the_same_complete_set() {
    variant_navigation(0, true, true);
}
