# Commonshub templates for Emissary

A starter kit for new Commonshub communities running on [Emissary](https://github.com/EmissarySocial/emissary). It gives each one team groups, public community rules, and private handbooks for moderators and curators.

**Status: early draft. It loads on a running Emissary server, but the checks below are not finished.** Written against Emissary `main` at `f1197c0` (13 December 2026).

## What a new community gets

- **Groups:** Moderators, Curators, Contributors. (Owner is already built into Emissary.)
- **Public pages:** Welcome, What's New, Get Involved, Community Rules, How We Moderate, Suggest a Source
- **Private Team Handbook** (moderators and curators): Your First Week, Approve Hold or Hide, Reply Templates, Serious Situations, Working as a Team
- **Private Curator Handbook** (curators): Start Here, Choosing Sources, Building Channels, Starting Conversations, A Curator's Routine, Working with Creators
- **A five-step setup checklist** for the owner

## What's in this repository

| Folder | What it is |
|---|---|
| `commonshub/` | The theme: checklist, groups and the list of starter pages |
| `commonshub/content/` | The text of each page, in Markdown. **Most editing happens here.** |
| `commonshub/stylesheet/` | The hub look, for light and dark |
| `commonshub/navigation.html`, `includes-head.html` | Emissary's own files, with small additions noted at the top |
| `commonshub-handbook/` | The private folder type. Sharing it shares every page inside. |
| `tools/check.py` | Checks for mistakes before you publish a change |

## Changing the content

Edit the files in `commonshub/content/`. Text in `[CAPITALS]` is for each community to fill in.

To add a page, create `commonshub/content/my-page.md`, then add an entry with the token `my-page` to `startupStreams` in `commonshub/theme.hjson`. The names must match. For a handbook page, add `"parentToken": "handbook"` (or `"curator-handbook"`) and leave out `"anonymous"`, which would make a page public.

Raise the version number in the theme's `label` and add a line to `CHANGELOG.md`. Then run:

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

1. Sign in as the owner and choose the **Commonshub Community** theme (its version number is in the name) from the startup checklist.
2. Work through the checklist. Create the groups before the pages.
3. Open each handbook, choose **Edit**, then **Sharing**. Share **Team Handbook** with Moderators and Curators, and **Curator Handbook** with Curators. Until then, only the owner can see them.
4. Fill in everything in `[CAPITALS]`, starting with the contacts in **Serious Situations**.
5. Optional: under **Encrypted Messaging** in the server settings, turn it on for Moderators and Curators.

## Test before using it for a real community

- [ ] The server starts with no template errors
- [ ] The theme appears and the checklist completes
- [ ] Three groups, two handbooks and seventeen pages are created, with the right text
- [ ] A signed-out visitor sees the six public pages and **cannot open either handbook or any page in them, even by direct link**
- [ ] A Contributor cannot open either handbook
- [ ] After sharing, a Moderator can open the Team Handbook and its five pages, but not the Curator Handbook
- [ ] After sharing, a Curator can open both handbooks
- [ ] After removing the share, the Moderator can't
- [ ] Publishing the handbooks sends nothing to followers
- [ ] Handbook pages don't appear in search or feeds for people without access

## Known limits

- **The handbooks are shared by hand.** A theme can make a page public or leave it private, but can't share it with a group at setup. Worth asking Ben about.
- **The Moderators group doesn't grant admin powers.** Emissary's admin pages, including server blocking, are for owners only. Comment approval is handled by Commonshub.

- **The Commonshub dashboard has one user, the owner.** The handbooks assume curators send requests and one person makes the changes. Update `curator-start.md` and `working-together.md` when Emissary groups can control dashboard access.

## License

To be decided before this is made public.

### Front-of-house setup (v0.7)

What's New uses the native public Folder with Cards layout. Owners can add visual-editor articles and explicitly publish them for public viewing. Check anonymous visibility of each article. Get Involved uses the existing registration navigation and source suggestion page; replace contact placeholders before launch. Existing communities can create these pages manually without resetting their handbooks.

## Discover Together (v0.10)

New communities get a public Discover Together card folder. Existing communities: create a Discover Together folder at the top level manually, then add child pages using Featured Question, Community Discovery or Join the Conversation. These extend the native Visual Editor and seed editable prompts, not a fixed-field form. The headline and lead-in show on the page automatically; add the image and links in the editor. Publishing does not make an article public: an owner must also open its Sharing tab and choose Share with Everyone (the steps are in the Running Discover Together guide). Keep publishing owner-only until delegated permissions are verified. Accept member discoveries privately via your chosen contact channel; review before publishing. No automated submission queue, scheduling or comment deep links are assumed. Test template loading, anonymous visibility, drafts, images, links and permissions on a test site before rollout.

## Participation-first navigation (v0.13)

Welcome (/home) replaces the separate participation copy. Get Involved remains a compatibility page, hidden from navigation. Info and Team menus use only entries returned by native Navigation; direct access permissions are unchanged. Existing communities must manually replace Welcome content and fill in contact details. Test desktop and mobile menus, including owner, curator, moderator, contributor and anonymous views. Custom page tokens may need manual adjustment. The initial Welcome uses native Markdown, not illustrated cards.
