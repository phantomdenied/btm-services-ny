# BTM Services NY

[Style 3 — Simple & Bright](https://phantomdenied.github.io/btm-services-ny/designs/03/) uses an illustrative generated cabinet repair image and a bathroom project by BTM. The estimate form prepares a draft in the visitor’s email app.

[Current website](https://phantomdenied.github.io/btm-services-ny/) · [Design previews](https://phantomdenied.github.io/btm-services-ny/designs/)

GitHub Pages serves the `docs/` folder on `main`. No build step is required.

## Designs

- [01 — Navy & Sky Blue](https://phantomdenied.github.io/btm-services-ny/designs/01/) uses a stock [home exterior](https://images.unsplash.com/photo-1568605114967-8130f3a36994), the BTM logo and a bathroom project from [BTM Services NY](https://www.facebook.com/people/BTM-Services-NY/61596367023982/). Barlow Condensed is bundled under the [SIL Open Font License](docs/designs/01/OFL.txt).
- [05 — Navy & Sky Blue, Animated](https://phantomdenied.github.io/btm-services-ny/designs/05/) is the current website. It is design 01 with an entrance for the logo and headline, and content that appears as you scroll. The animation is off for visitors who ask for reduced motion.

## Adding a new look

1. Create a new folder such as `docs/designs/06/` with its own index.html and assets. Keep previous versions intact.
2. Add a link to the new look in `docs/designs/index.html` and this list. Use relative links for GitHub Pages.
3. Preview with `python -m http.server 8000 --directory docs` and open http://localhost:8000/designs/.
4. Push to main to publish. The main site is `docs/index.html`, with its pictures in `docs/designs/05/`.

## Search engines

The full web address appears in `docs/index.html`, `docs/designs/05/index.html`, `docs/robots.txt` and `docs/sitemap.xml`. Update all four when the domain changes. Designs 01 and 03 are marked noindex so they do not compete with the main site.

## Service area

[Full-size service area map](https://phantomdenied.github.io/btm-services-ny/designs/01/service-area.png) ? [Vector file](docs/designs/01/service-area.svg)

The map uses the [U.S. Census Bureau 2021 cartographic boundaries](https://www.census.gov/geographies/mapping-files/2021/geo/carto-boundary-file.html) at 1:500,000. This vintage preserves Fairfield County before the [Connecticut reporting change](https://cdn.www.census.gov/programs-surveys/acs/technical-documentation/user-notes/2023-01.html). The four highlighted counties come from BTM's flyer. No business address is inferred.

To reproduce the map, save the [national county KML archive](https://www2.census.gov/geo/tiger/GENZ2021/kml/cb_2021_us_county_500k.zip) as counties.zip and run python build-map.py from the repository root. Export the resulting SVG at 1600 pixels wide for the PNG in both active folders.

## Retired designs

Designs 02 and 04 are preserved in commit `eb384fb2d8ea8c1463a8c44338cdc05568e906c3`. To recover copies outside the published folder, run `git archive -o retired.zip eb384fb -- docs/designs/02 docs/designs/04`.
