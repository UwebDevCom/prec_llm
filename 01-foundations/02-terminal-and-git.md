# Terminal & Git

## Why this matters
Every developer — especially AI-first developers — lives in the terminal. Claude Code runs in the terminal. You install tools in the terminal. You deploy apps from the terminal. Git is the system that tracks every change to your code. Without it, you can't collaborate, can't undo mistakes, and can't use GitHub (where most AI tools and open source code live). These are day-one skills.

---

## Core concepts

**Terminal basics:**
- **Navigate** — `cd` (change directory), `ls` (list files), `pwd` (where am I?)
- **Create/delete** — `mkdir` (make folder), `touch` (create file), `rm` (delete file)
- **Read files** — `cat` (print file), `code .` (open in VS Code)
- **Run programs** — `node script.js`, `python main.py`, `npm run dev`
- **Install tools** — `npm install`, `pip install`

**Git essentials:**
- `git init` — start tracking a folder with git
- `git status` — what files have changed?
- `git add .` — stage all changes
- `git commit -m "message"` — save a snapshot
- `git log` — view history
- `git diff` — see exactly what changed
- `git branch` — create separate lines of work
- `git checkout` / `git switch` — switch branches
- `git merge` / `git pull` / `git push` — sync with others

**GitHub:**
- Creating a repository
- Pushing code to GitHub
- Cloning someone else's repo
- Reading README files and issues

---

## What to learn / Resources

- **Terminal:** [The Odin Project — Command Line Basics](https://www.theodinproject.com/lessons/foundations-command-line-basics) (free, ~2 hours)
- **Git:** [git-scm.com/book](https://git-scm.com/book/en/v2) — Chapters 1 and 2 are enough to start
- **Visual Git learning:** [learngitbranching.js.org](https://learngitbranching.js.org) — interactive, free, highly recommended
- **GitHub:** Create a free account at github.com — you need this

---

## Hands-on exercises

1. Open your terminal and navigate to this folder (`C:\work\claude`) using `cd`
2. Run `git init` in a new test folder and make 3 commits with different messages
3. Create a GitHub account, create a new repo, and push your test folder to it
4. Clone a public GitHub repo you're curious about
5. Practice branching: create a branch, make changes, merge it back

---

## Checklist

- [ ] Can navigate the file system in the terminal without looking up commands
- [ ] Have a GitHub account set up
- [ ] Can make a commit from scratch (init → add → commit)
- [ ] Can push a project to GitHub
- [ ] Completed learngitbranching.js.org main track
