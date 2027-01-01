# BTM Services NY

[Website](https://phantomdenied.github.io/btm-services-ny/)

GitHub Pages serves the `docs/` folder on `main`. No build step is required. The site is `docs/index.html`, with its pictures and font in `docs/assets/`.

It uses a stock [home exterior](https://images.unsplash.com/photo-1568605114967-8130f3a36994), the BTM logo and a bathroom project from [BTM Services NY](https://www.facebook.com/people/BTM-Services-NY/61596367023982/). Barlow Condensed is bundled under the [SIL Open Font License](docs/assets/OFL.txt). The animations are off for visitors who ask for reduced motion.

Preview with `python -m http.server 8000 --directory docs` and open http://localhost:8000/. Push to main to publish.

The faint photos behind the services are generated pictures, in `docs/assets/services/`.

The estimate form sends to `form-script/estimate-form.gs`, which runs as a web app in the BTM Google account and emails each request with its photos. The web app address goes in `formAddress` in `docs/index.html`. While that is empty, the page shows an email button instead of the form.

`docs/preview/` is a separate copy of the page for trying out changes. Its form shows but does not send. It shares the pictures in `docs/assets/`.

## Web address

The full web address appears in `docs/index.html`, `docs/404.html`, `docs/robots.txt` and `docs/sitemap.xml`. Update all four when the domain changes. `docs/404.html` sends old design links to the website.

## Service area

[Full-size service area map](https://phantomdenied.github.io/btm-services-ny/assets/service-area.png) · [Vector file](docs/assets/service-area.svg)

The map uses the [U.S. Census Bureau 2021 cartographic boundaries](https://www.census.gov/geographies/mapping-files/2021/geo/carto-boundary-file.html) at 1:500,000. This vintage preserves Fairfield County before the [Connecticut reporting change](https://cdn.www.census.gov/programs-surveys/acs/technical-documentation/user-notes/2023-01.html). The four highlighted counties come from BTM's flyer. No business address is inferred.

To reproduce the map, save the [national county KML archive](https://www2.census.gov/geo/tiger/GENZ2021/kml/cb_2021_us_county_500k.zip) as counties.zip and run python build-map.py from the repository root. Export the resulting SVG at 1600 pixels wide for the PNG in `docs/assets/`.

## Retired designs

Designs 02 and 04 are preserved in commit `eb384fb2d8ea8c1463a8c44338cdc05568e906c3`. To recover copies outside the published folder, run `git archive -o retired.zip eb384fb -- docs/designs/02 docs/designs/04`.

Designs 01, 03 and the animated preview 05 are preserved in commit `661b20b`. Run `git archive -o retired.zip 661b20b -- docs/designs`.
