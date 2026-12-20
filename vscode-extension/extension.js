"use strict";

const fs = require("fs");
const path = require("path");

const SNIPPET_FILES = [
  { languageId: "python", label: "Python", file: "dsa-cheatsheet-python.code-snippets" },
  { languageId: "cpp", label: "C++20", file: "dsa-cheatsheet-cpp.code-snippets" },
  { languageId: "java", label: "Java", file: "dsa-cheatsheet-java.code-snippets" },
];

/**
 * Load all packaged DSA snippet files and return QuickPick-ready items.
 * Templates matching `activeLang` (e.g. "python", "cpp", "java") are sorted first.
 *
 * @param {string} extensionPath
 * @param {string} [activeLang]
 */
function loadSnippetItems(extensionPath, activeLang) {
  const orderedFiles = [...SNIPPET_FILES].sort((a, b) => {
    const aMatch = a.languageId === activeLang ? 0 : 1;
    const bMatch = b.languageId === activeLang ? 0 : 1;
    return aMatch - bMatch;
  });

  const items = [];
  for (const spec of orderedFiles) {
    const snippetPath = path.join(extensionPath, "snippets", spec.file);
    if (!fs.existsSync(snippetPath)) {
      continue;
    }
    const raw = JSON.parse(fs.readFileSync(snippetPath, "utf8"));
    for (const [name, entry] of Object.entries(raw)) {
      const prefixes = Array.isArray(entry.prefix) ? entry.prefix : [entry.prefix];
      const body = Array.isArray(entry.body) ? entry.body.join("\n") : String(entry.body || "");
      items.push({
        label: `$(code) ${name}`,
        description: `[${spec.label}]  ${prefixes.join(", ")}`,
        detail: entry.description || "",
        languageId: spec.languageId,
        prefixes,
        body,
      });
    }
  }
  return items;
}

/**
 * @param {import("vscode").ExtensionContext} context
 */
function activate(context) {
  const vscode = require("vscode");

  const disposable = vscode.commands.registerCommand(
    "dsaTemplates.searchAndInsert",
    async () => {
      const editor = vscode.window.activeTextEditor;
      const activeLang = editor ? editor.document.languageId : undefined;
      const items = loadSnippetItems(context.extensionPath, activeLang);

      if (items.length === 0) {
        vscode.window.showWarningMessage(
          "DSA Templates: no snippet files found in this extension installation.",
        );
        return;
      }

      const picked = await vscode.window.showQuickPick(items, {
        placeHolder:
          "Search DSA & CP templates by name, prefix (seg, dsu, cpq, sl), or language…",
        matchOnDescription: true,
        matchOnDetail: true,
      });

      if (!picked) {
        return;
      }

      let targetEditor = vscode.window.activeTextEditor;
      if (!targetEditor) {
        const doc = await vscode.workspace.openTextDocument({
          language: picked.languageId,
        });
        targetEditor = await vscode.window.showTextDocument(doc);
      }

      await targetEditor.insertSnippet(new vscode.SnippetString(picked.body));
    },
  );

  context.subscriptions.push(disposable);
}

function deactivate() {}

module.exports = {
  activate,
  deactivate,
  loadSnippetItems,
  SNIPPET_FILES,
};
