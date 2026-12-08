# DSA & Competitive Programming Cheatsheet

![DSA Cheatsheet — templates in Python, C++ and Java](images/social-preview.png)

Data structure and algorithm templates in Python, C++ and Java for competitive programming and coding interviews. Each topic page explains when to use the technique, lists practice problems and includes tested code you can copy; most pages also cover complexity and common mistakes. The source is on [GitHub](https://github.com/Dash10107/dsa-cheatsheet).

## Where to start

| If you are… | Start here |
| :--- | :--- |
| **A fresher / new to DSA** | Follow the **[Start Here (Fresher Guide)](start-here.md)** (4-week learning plan + top 6 WA/TLE fixes) |
| **Setting up for a contest** | Read the **[CLI & VS Code Setup Guide](cli.md)** (installs snippets for VS Code, Cursor and Windsurf) |
| **Looking for a VS Code trigger** | Search the **[VS Code Snippets Reference](snippets-reference.md)** or press `/` anywhere on this site |

## Install the CLI and editor snippets

```bash
# Python
pip install dsa-templates
dsa setup

# Node.js (no global install needed)
npx dsa-templates setup
```

Then scaffold & run your next practice or contest folder in two commands:

```bash
dsa new round-1 A B C D --lang py
dsa run round-1/A.py
```

![Illustrated demo of snippet insertion, contest scaffolding and a sample run](images/demo.gif)

*Illustrative demo; output values and timing are examples.*

## How to Browse This Handbook

- Use the **left sidebar** to jump to any Data Structure, Algorithm, CP Battle Kit guide, or Study Roadmap.
- Use the **top search bar** (`/` or `Ctrl+K`) to search by algorithm name, VS Code trigger, complexity, or problem keyword.
- Every topic page embeds copy-paste-ready **Python**, **C++20**, and **Java** tabs generated directly from the CI-tested repository templates.
