---
description: prepare a repository for double-blind review.
---

# How to Anonymize Your Code for Publications

## Things to search for

All the following should be searched for and verified, for you AND your co-authors:

- Your names
- Your various usernames (Mila, Mila cluster, DRAC, Github, etc.)
- References to your affiliations (Mila, Rolnick Lab, etc.)
- Don't forget to search also for partial matches and variations, abbreviations, etc. (First name, last name, Mila, Quebec AI Institute, etc.)
- Hard coded file paths in your code or documentation
- All Urls (and their destinations!)
- Coding agent files (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.claude/`, etc.): remove them, or check them like any other file
- And of course, never include the `.git/` folder, as it contain all the commit information

## How to search for these things

While building a script to automate this, based on a list of strings can certainly be useful, this approach can silently fail (meaning that you won't know of you made a mistake in your script). You also probably need to handle different cases in different ways for it to make sense; you can't replace hardcoded paths with "anonymous" like you wound with a name, and you wouldn't want "Firstname Lastname" to be replaced with "anonymous anonymous".

For this reason, even if you do build yourself a script to help you in this, I recommend using the search function in Vscode: it's quick, it's powerful, and you can even use search and replace for the straight forward cases.

Useful regex patterns:

- Emails : `\b[A-Za-z0-9._%+-]+@(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}\b`
- Listing multiple names/affiliations (in this case, foo, bar and baz) : `\b(?:foo|bar|baz)\b`
- Paths, filenames and url-like : `\b(?:[\w\-. ]+[/\\])+[\w\-. ]*[/\\]?\b`
    - This one is a bit more messy and can give lots of false positives, and might miss others

## Useful tools

[Anonymous Github](https://anonymous.4open.science/) can be a great tool and can be a great way to anonymize your code, but do take great care when defining your list of terms and ALWAYS VERIFY!
