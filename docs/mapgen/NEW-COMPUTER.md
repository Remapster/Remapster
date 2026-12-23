# Mapgen on a new computer

For Windows or Linux. Claude does the work; you say yes, and answer a few questions. You need Final Fantasy XI on the computer, 25 GB of free disk space, and a GitHub account that can see this page.

**1. Install Claude Code.** Skip this if you have it.

Windows: open PowerShell from the Start menu and paste these two lines.

```
irm https://claude.ai/install.ps1 | iex
& "$env:USERPROFILE\.local\bin\claude.exe"
```

Linux: in a terminal.

```
curl -fsSL https://claude.ai/install.sh | bash
~/.local/bin/claude
```

Sign in when it asks.

**2. Paste this into Claude:**

```
Install mapgen for me. It is in the private GitHub repository AkadenTK/Remapster.
1. If gh, the GitHub CLI, is missing, install it (Windows: winget install --id GitHub.cli -e --source winget --accept-source-agreements --accept-package-agreements; Linux: the release archive from github.com/cli/cli, checked, into ~/.local/bin, which needs no administrator). Tell me before anything asks for an administrator. This window may not find it by name afterwards: call it by its full path if so.
2. Sign me in to GitHub in my browser: run "gh auth login --hostname github.com --git-protocol https --web" in the background and give me the code and the address it prints. Never ask me for a password or a token. Then git may use that sign-in, for my whole user (gh auth setup-git, once git is there).
3. Read the instructions and follow them:
gh api -H "Accept: application/vnd.github.raw" repos/AkadenTK/Remapster/contents/.claude/skills/remapster-install/SKILL.md
```

Claude asks before most steps. Halfway it tells you to open a new window and what to type there.

**3. When it is done,** say "draw Rabao".

If something breaks later, or to update: start `claude` in the folder `Remapster` and say "install mapgen" again.
