# Changelog

The version number is part of the theme's name, so you can see which version a server has loaded on its setup checklist. When you change the template, raise the number in `commonshub/theme.hjson` and add an entry here. `tools/check.py` makes sure the two match.

A server shows the new number after it restarts. Communities that already added their starter pages keep the pages they have.

## v0.16 (17 December 2026)

- Fixed: a Discover Together card now shows the first image in the published article. Before, it kept the first picture ever uploaded, even after that picture was replaced.
- Existing articles pick this up after a restart. Nothing needs republishing.

## v0.15 (17 December 2026)

- Polish Discover Together with equal-height cards, edge-to-edge 16:9 images, tighter date spacing and stronger headlines.
- Responsive grid and reduced-motion support; navigation and article content unchanged.

## v0.14 (16 December 2026)

- Private handbook card layouts with headings, icons and useful descriptions.
- Discover Together cards show the article creation date, consistent with newest-first sorting and the edit list.
- Navigation and sharing unchanged.

## v0.13 (16 December 2026)

- Welcome focuses on participation; Get Involved becomes a compatibility link.
- Group rules and moderation under Info, and visible handbooks under Team, in both navigation layouts.
- Discover Together cards are ordinary links, so a wrong address shows an error instead of nothing.
- Clarify moderation and source suggestions without promising unverified synchronization or response times.

## v0.12 (16 December 2026)

- Fixed: Discover Together now really shows the newest article first, and its list shows the right date instead of Jan 1, 1970
- The list has separate See the page and Edit buttons
- The article starters' editor is as wide as the finished page

## v0.11 (16 December 2026)

- Fuller article starters: a headline and lead-in, a place for a picture, the question, one moment to watch, and an invitation
- The headline and lead-in show on the page without adding a Title Block, and can be changed by clicking them in the editor
- New Discover Together folder type: picture cards, newest first
- Existing communities: add a Discover Together folder and move to it by hand. Articles already written keep their text

## v0.10 (16 December 2026)

- Discover Together public card archive and three reusable visual-editor article starters.
- Private curator guide; member submissions handled manually pending permission validation.
- Existing communities add the folder manually; no automatic migration.
- Publishing and sharing are separate steps; the curator guide explains both.

## v0.9 (16 December 2026)

- New Light or Dark setting, so the site can match the hub page instead of following each visitor's device

## v0.8 (16 December 2026)

- Fixed: v0.6 and v0.7 failed to load, because Emissary damaged one line of the top menu while shrinking the HTML
- `tools/check.py` now catches this kind of line

## v0.7 (15 December 2026)

- Add a public What's New folder using native Emissary cards and publishing.
- Add a public Get Involved page linking existing participation resources.
- Preserve private handbook configuration. Existing communities need manual page creation.

## v0.6 (15 December 2026)

- Looks like the hub page: its light and dark colors, font and rounded corners
- The community's logo and name appear in the top menu
- New Hub Address setting, which adds a Community Hub link to the top menu
- Reaches existing communities after a restart, with no reset needed

## v0.5 (15 December 2026)

- Fixed: "Add the Starter Pages" stopped after the four public pages, because the handbook folders had no layout
- The community description can now be up to 1,000 characters instead of 100
- Fixed a typo in the theme's description

## v0.4 (15 December 2026)

- The version number now appears in the theme's name

## v0.3 (15 December 2026)

- Curators recommend changes, and one person makes them in the Commonshub dashboard
- Added a request form to the curators' Start Here page

## v0.2 (15 December 2026)

- Added the Curator Handbook
- Added a public Suggest a Source page

## v0.1 (15 December 2026)

- First draft: three groups, public pages and the Team Handbook
