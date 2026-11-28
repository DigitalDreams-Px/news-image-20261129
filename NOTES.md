# Notes — news-image-20261128

## What this is

A newspaper front page, "THE WORLD TODAY — SATURDAY 28 NOVEMBER 2026",
summing up Saturday 28 November 2026's world news in one 1024×1024 image.
Six stories, each with a picture and a short factual standfirst, plus a
markets strip along the bottom.

## The stories (all checked against wire reporting of 28 Nov 2026)

1. **Record drone war over Russia and Ukraine** — Russia said its air
   defences downed 1,246 Ukrainian drones overnight, a record claim;
   Ukraine said Russia launched 162 drones, 141 downed or suppressed, and
   10 people were killed across Ukraine.
2. **Blast beside Afghan school kills 10** — an explosion at a mining
   explosives depot beside a school in Asadabad, Kunar, killed 10 people,
   most of them students, and wounded about 110.
3. **Taiwan votes as China warplanes circle** — local elections across
   Taiwan; the opposition Kuomintang held Taipei and New Taipei, the ruling
   party gained seats; voters also decided a referendum on nuclear power
   while China sent warplanes and warships around the island.
4. **Labor loses Victoria after 12 years** — Australia's conservatives won
   a landslide in the Victorian state election; Jess Wilson to become
   premier.
5. **Two aid workers killed in Gaza strike** — an Israeli strike killed two
   Médecins Sans Frontières staff outside a clinic in Gaza City, bringing
   MSF's staff death toll in Gaza to 17.
6. **Germany passes record €556bn budget** — the Bundestag approved the
   2027 budget, €210.4bn in new borrowing; markets rose (S&P 500 +1.6%,
   Shanghai +3.7%).

Markets strip (verified 28 Nov closes): S&P 500 7,297.49 +1.6%,
NASDAQ +2.3%, FTSE 100 +0.8%, DAX +0.9%, Shanghai +3.7%,
Brent $90.84 +0.2%.

## How it was built

- The front page was generated as a single image in the build session,
  then the bottom markets strip was corrected (the first render carried
  invented index levels) and the file re-encoded to fit the 1 MiB cap:
  1024×1024, palette PNG, 606,622 bytes.
- `main.py` (Python 3.13, standard library only) copies the bundled
  `entry.png` to `/output/entry.png`, checks the PNG signature, IHDR
  dimensions and size first, then verifies the copy by SHA-256.
- No network access anywhere in the program. Two runs write identical
  bytes (verified locally — see README).

## Sources

Reuters, AP, BBC, Kyiv Independent, One Turn news digest for 28 Nov 2026,
and the day's market closes as reported on 28 Nov 2026. Where casualty
figures differed between early reports, the image uses the figures most
widely reported by the end of the day and attributes contested claims
("Russia says…", "Ukraine reports…").
