# Source and Style

Shreenjoy Sengupta | IS310 Fall 2026

My group's theme is sports becoming national and global culture through media, and my own strand is tennis players who switch the country they represent. So for both parts I used a tennis object from the Library of Congress: a 1913 Davis Cup photo of an American player against an Australian one, back when the event was literally countries playing each other.

## Assignment 1: Inspecting the Cultural Web

**Site:** Library of Congress item page, "Tennis match for Davis Cup - Rice [and] McLoughlin"
https://www.loc.gov/item/2014693170/

**GitHub:** the Library has an org at https://github.com/LibraryOfCongress (59 public repos when I checked), but I couldn't find a repo for the loc.gov website itself. The repos there are side projects and tools like `concordia` (their crowdsourced transcription site), `bagit-python`, `newspaper-navigator` and `api.congress.gov`.

![The item page in the browser](images/loc-item-page.jpg)

### What web technologies were used?

I inspected the page in the browser and listed what it loaded:

- **HTML:** the page is server-rendered HTML. The item details are already in the HTML when it arrives, not built by JavaScript afterward. There are leftover HTML comments in the source, like `<!-- end class="about-this-item-row" -->` and one about "non-digitized issues in Directory of US Newspapers Collection", which suggests one shared template is used for lots of collection types.
- **CSS:** just one stylesheet, `/static/stylesheets/base.css`, plus 5 web font files (`.woff2`) and 4 SVG icons.
- **JavaScript:** only 3 scripts:
  - `jquery-1.8.2.js`, a very old version of jQuery (from 2012)
  - `base.js`, their own site script
  - an Adobe "satelliteLib" script from `assets.adobedtm.com`, which is Adobe's tag manager for analytics
- **Files I didn't recognize:** the image itself comes from a separate server, `tile.loc.gov/storage-services/...`, and the master copy is a 23 MB `.tif`. The page also has Dublin Core `<meta>` tags (`dc.title`, `dc.type`, `dc.relation.isPartOf=bain collection`), which is library metadata hidden in the page head for machines to read.
- **Bonus:** adding `?fo=json` to the URL gives the same item as JSON, so the site is basically a front end on top of an API.
- When I tried to get the page with a Python script instead of a browser, Cloudflare sent back a "challenge" page, so there's bot protection in front of the site too.

### Who built it?

There's no credit to individual developers anywhere on the page. The footer only has institutional links (Accessibility, Legal, Inspector General, Careers, Donate). So it reads as built by "the Library of Congress" as an institution. I'd guess a large team, since the site is served across several of their own domains (`www.loc.gov`, `tile.loc.gov`) and also uses outside vendors (Adobe for analytics, Cloudflare for protection).

The photo has a credit trail of its own: the Bain News Service took it, the Library's catalogers described it, and the summary was improved by Flickr Commons users in 2009 plus a New York Times article from June 7, 1913. So the "people involved" in what I'm looking at includes way more than web developers.

## Assignment 2: Styling the Cultural Web

`index.html` in this folder presents the photo with its title, image, description, links to the Bain Collection and the item, and a metadata list. It has a `<style>` block and a small `<script>` button that shows or hides the full catalog note.

Open it by double clicking `index.html`, or run `open index.html` on a Mac.
