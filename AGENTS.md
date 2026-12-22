# AGENTS.md: the rulebook for any AI helper in `.github`

Read by Claude Code (through `CLAUDE.md`), Codex, Cursor, Copilot, Gemini CLI and any helper that honours this file.
People are welcome too. This repository holds the organisation's profile, its letter and decks, and the defaults every repository shares.

## This home's own rules for words (The Entheos Project)

A friend, Christopher W (`drasticstatic`), set this home up on Dec 22, 2026 beside the public work of David Wade Pope.
Every helper here keeps to these, above anything else on this page:

1. **His own site is the front door:** <https://theentheosproject.com/>. Point to it; never copy its pages.
2. **Only his own published pages are a source.** Each fact carries its page and the day it was read. Nothing rounded up,
   nothing inferred, and nothing from a call, a message or a conversation, whoever tells you.
3. **No medical claim and no medical advice.** What he teaches is named and pointed to, never written up.
4. **His crisis page is linked, never paraphrased.** Any page that touches crisis support carries the plain line
   "In the US, call or text 988" and points to <https://theentheosproject.com/start>.
5. **His faith, his recovery and the people in his story stay on his pages.** Quote sparingly, with the page. Never retell.
6. **The home speaks for nobody.** Pages say it was set up by a friend, Christopher (drasticstatic on GitHub), and that nothing here speaks for The Entheos
   Project. Search engines are asked not to list it; `ready` and `indexable` change only on his word.
7. **No support, donation or payment row,** and no handle, address or code from a helper. No email address in any file.
8. **His mark** is shown to his standard: whole, in his own colours, never redrawn. One word from him changes or removes
   any page.
9. **Look-alike names are not his.** Other groups, books and projects use a similar name. Never link to one, and never copy
   a line from one.

## How the work is done

- Sync first: `git pull --rebase --autostash`. Never `git push --force`.
- Work on a branch and open a pull request against `main`. A person with the role merges it, with a merge commit.
- No secrets, ever: never read, print or commit `.env` files, keys or tokens; never use `--no-verify`.
- No `rm`, no `git rm`: move with `git mv`, mark retired.
- Every commit carries the lab's two trailer lines
  ([`my-template/AGENT-SYNC/README.md`](https://github.com/drasticstatic/my-template/blob/main/AGENT-SYNC/README.md)).
