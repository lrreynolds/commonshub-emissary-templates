# Commonshub templates for Emissary

A starter kit for new Commonshub communities running on [Emissary](https://github.com/EmissarySocial/emissary). It gives each one team groups, public community rules, and a private handbook for moderators and curators.

**Status: first draft, not yet tested on a running server.** Written against Emissary `main` at `f1197c0` (13 December 2026).

## What a new community gets

- **Groups:** Moderators, Curators, Contributors. (Owner is already built into Emissary.)
- **Public pages:** Welcome, Community Rules, How We Moderate
- **Private Team Handbook:** Your First Week, Approve Hold or Hide, Reply Templates, Serious Situations, Choosing Sources, Working as a Team
- **A five-step setup checklist** for the owner

## What's in this repository

| Folder | What it is |
|---|---|
| `commonshub/` | The theme: checklist, groups and the list of starter pages |
| `commonshub/content/` | The text of each page, in Markdown. **Most editing happens here.** |
| `commonshub-handbook/` | The private folder type. Sharing it shares every page inside. |
| `tools/check.py` | Checks for mistakes before you publish a change |

## Changing the content

Edit the files in `commonshub/content/`. Text in `[CAPITALS]` is for each community to fill in.

To add a page, create `commonshub/content/my-page.md`, then add an entry with the token `my-page` to `startupStreams` in `commonshub/theme.hjson`. The names must match. For a handbook page, add `"parentToken": "handbook"` and leave out `"anonymous"`, which would make a page public.

Then run:

```
python3 tools/check.py
```

Changes reach **new** communities only. Emissary adds starter groups and pages once, to an empty community, and never overwrites an operator's edits.

## Installing on an Emissary server

In the server's setup tool, add a template location **after** the built-in one:

- **Adapter:** Git
- **Location:** this repository's `https://` address

Then restart the server, so it reads the repository. Confirm the exact address format with Ben, especially if this repository is private.

## Setting up a community

1. Sign in as the owner and choose the **Commonshub Community** theme from the startup checklist.
2. Work through the checklist. Create the groups before the pages.
3. Open **Team Handbook**, choose **Edit**, then **Sharing**, and add Moderators and Curators. Until then, only the owner can see it.
4. Fill in everything in `[CAPITALS]`, starting with the contacts in **Serious Situations**.
5. Optional: under **Encrypted Messaging** in the server settings, turn it on for Moderators and Curators.

## Test before using it for a real community

- [ ] The server starts with no template errors
- [ ] The theme appears and the checklist completes
- [ ] Three groups and ten pages are created, with the right text
- [ ] A signed-out visitor sees the three public pages and **cannot open the handbook or any page in it, even by direct link**
- [ ] A Contributor cannot open the handbook
- [ ] After sharing, a Moderator can open the handbook and all six pages
- [ ] After removing the share, the Moderator can't
- [ ] Publishing the handbook sends nothing to followers
- [ ] Handbook pages don't appear in search or feeds for people without access

## Known limits

- **The handbook is shared by hand.** A theme can make a page public or leave it private, but can't share it with a group at setup. Worth asking Ben about.
- **The Moderators group doesn't grant admin powers.** Emissary's admin pages, including server blocking, are for owners only. Comment approval is handled by Commonshub.

## License

To be decided before this is made public.
