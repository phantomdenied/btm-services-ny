# BTM Services NY

[Style 3 — Simple & Bright](https://phantomdenied.github.io/btm-services-ny/designs/03/) uses an illustrative generated cabinet repair image and Tyler’s actual bathroom project. The estimate form prepares a draft in the visitor’s email app.

[Current website](https://phantomdenied.github.io/btm-services-ny/) · [Design previews](https://phantomdenied.github.io/btm-services-ny/designs/)

GitHub Pages serves the `docs/` folder on `main`. No build step is required.

## Designs

- [01 — Navy & Sky Blue](https://phantomdenied.github.io/btm-services-ny/designs/01/) uses a stock [home exterior](https://images.unsplash.com/photo-1568605114967-8130f3a36994), the BTM logo and a bathroom project from [BTM Services NY](https://www.facebook.com/people/BTM-Services-NY/61596367023982/). Barlow Condensed is bundled under the [SIL Open Font License](docs/designs/01/OFL.txt).

## Adding a new look

1. Create a new folder such as `docs/designs/02/` with its own index.html and assets. Keep previous versions intact.
2. Add a link to the new look in `docs/designs/index.html` and this list. Use relative links for GitHub Pages.
3. Preview with `python -m http.server 8000 --directory docs` and open http://localhost:8000/designs/.
4. Push to main to publish. To change the default design, update both links in `docs/index.html`.

## Style 2

[Mountain Sunset & Chrome](https://phantomdenied.github.io/btm-services-ny/designs/02/) pairs the original BTM logo and promotional graphics with a generated mountain background.

## Style 4

[Mountain Blue](https://phantomdenied.github.io/btm-services-ny/designs/04/) combines the Style 3 estimate workflow with BTM's promotional graphics and the Style 2 backdrop.

[Full-size service area map](https://phantomdenied.github.io/btm-services-ny/designs/04/service-area.png) ? [Vector file](docs/designs/04/service-area.svg)

The map uses the [U.S. Census Bureau 2021 cartographic boundaries](https://www.census.gov/geographies/mapping-files/2021/geo/carto-boundary-file.html) at 1:500,000. This vintage preserves Fairfield County before the [Connecticut reporting change](https://cdn.www.census.gov/programs-surveys/acs/technical-documentation/user-notes/2023-01.html). The four highlighted counties come from BTM's flyer. No business address is inferred.

To reproduce the map, save the [national county KML archive](https://www2.census.gov/geo/tiger/GENZ2021/kml/cb_2021_us_county_500k.zip) as counties.zip and run python build-map.py from the repository root. Export the resulting SVG at 1600 pixels wide for the PNG.
