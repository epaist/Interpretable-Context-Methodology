# Website intake

<!-- keywords: add website, bookmark, design resource, component library, template site, web design intake -->
A website is broken down into what it offers, never filed as one bookmark. Use this for any site the owner drops in: component libraries (React Bits), template marketplaces (Aura), inspiration galleries, design tools.

## Steps

1. **Read the site.** Home page, catalogue or index page, pricing and licence. In the cloud use Firecrawl (`firecrawl_scrape`, `links` for catalogues); on the PC use the browser. Record the read date.
2. **Source card.** Write `docs/web-design/sources/<site>.md` from the format of [react-bits.md](../docs/web-design/sources/react-bits.md): what it is, licence and how to pull code, paid tiers, a Breakdown table mapping the site's own categories to our STYLES and PATTERNS sections, and a `<!-- keywords -->` line with the site's name and nicknames.
3. **Spread it out.** For every style and pattern the site serves, add a "Seen in" row under that section of [STYLES.md](../docs/web-design/STYLES.md) or [PATTERNS.md](../docs/web-design/PATTERNS.md), naming two to ten concrete items with links. If an item fits no section, propose a new section to the owner.
4. **Template marketplace?** If the site sells or shares whole templates, run [TEMPLATES.md](TEMPLATES.md) for the top 15.
5. **Index.** Add the source to the Sources table in `docs/web-design/INDEX.md`.
6. **Check it is findable.** `python -m hces find workspaces/knowledgebase "<a use case the site covers>"` should list the new rows. If not, add keywords.

## Licence rules

- Free and open code: link it and record the install command. Do not copy component source into the library.
- Paid or pro code: never commit it. Breakdowns, screenshots for personal reference and our own rebuilds only.
