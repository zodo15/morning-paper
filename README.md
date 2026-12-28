# The Morning Paper

A personal daily newspaper as a static website. No build step, no dependencies:
plain HTML/CSS/JS deployed on Vercel.

## Structure
- `index.html` - shell, hash router target
- `styles.css` - newsprint design system (Fraunces / Source Serif 4 / Inter)
- `app.js` - router (today / archive / edition / longread), audio players with
  playback-speed control, and a reader mode that highlights each word as the
  browser speech voice reads it
- `data/editions.js` - `window.PAPER_DATA`: all editions, long reads, audio map
- `photos/` - title pictures (hero photos + generated plates)
- `fonts/` - variable woff2

## Adding a new edition (daily publish)
1. Append the day's structured edition to `window.PAPER_DATA.editions` in
   `data/editions.js`, add its `meta` entry, bump `PAPER_DATA.today`.
   Put the day's One Concept a Day (single merged section, includes Did You
   Know) on the edition record as `concept: {label, name, line}`. The site
   renders one concept slot on the Today page only; past editions stay as
   published. Section names are never hardcoded - groups render from data.
2. Drop the day's images into `photos/`.
3. When audio exists, set `PAPER_DATA.audio["<day>"] = { full: "audio/<day>-full.mp3", quick: "audio/<day>-quick.mp3" }`
   and commit the mp3s under `audio/`.
4. Commit and push to `main`; Vercel redeploys automatically.

Editions 1-7 (the trial week, Oct 6-12 2026) ship with placeholder audio;
the players unlock from edition 8.

## Daily publish contract (from edition 8, Oct 13 2026)

Every morning, three artifacts move from the newspaper pipeline to this repo:

| What | From | Format |
| --- | --- | --- |
| Edition source | newspaper agent | `editions-src/day-N.json` (schema below) |
| Full-read audio | main (TTS) | any audio file + the full-read script as .txt |
| Quick-listen audio | main (TTS) | any audio file |

Publish steps (publisher: the site task agent):

1. Convert the edition File into `editions-src/day-N.json`. Required:
   `day`, `meta{date,short,longread}`, `edition{fact,intro,groups,concept}`.
   `concept` is the single merged One Concept a Day section
   (`{label:"One concept a day",name,line}`) - the site renders one concept
   slot on the Today page only. Section names are never hardcoded; groups
   render from data. Past editions are immutable.
2. `python3 scripts/publish_day.py editions-src/day-N.json --full FULL.mp3 --quick QUICK.mp3 --script-full full-read-script.txt`
   - validates schema and day sequence
   - converts audio to AAC m4a 64k mono in `audio/`
   - derives sentence-sync timings for the full read from the audio itself
     (silence detection + script alignment) into `audio/dN-full.times.json`
   - regenerates `data/editions.js` (never edit that file by hand)
3. Push the printed file list to GitHub; Vercel auto-deploys in ~1 min.
4. Verify live at 390px: edition page renders, both players play,
   concept card populated, charts present, highlight follows the full read.

Script ground rules for the highlight to stay real:
- The full-read script must follow the printed text section by section, in
  paper order. Spoken glue (greeting, transitions) and numbers spelled as
  words are fine - the aligner normalizes and skips those.
- The script must NOT include photo captions or photo credits - print-only
  lines. If one slips through, the publisher cuts it from the audio
  (transcript-verified) and strips the line before aligning. (Rule added
  after day 8, where three narrated captions were surgically removed.)
- Alignment is transcript-anchored: the audio is transcribed in 30s clips,
  the transcript is aligned to the script globally (difflib with spoken-number
  normalization), and boundaries are snapped to real pauses. Pure
  silence-proportional timing drifts 15-35s over a 30-minute read - do not
  ship it alone.
- If the aligner reports <80% block coverage, inspect before publishing;
  blocks that do not match simply get no highlight, never wrong highlight.
- No timestamps are ever invented: sentence times come from the audio's own
  speech/pause structure mapped to the script.

### Re-synthesis: never replace part of a set at a different pace

Rule added after Edition 68 (12 Dec 2026). A late correction to the script means
some pieces get re-synthesised and the rest do not, and the new render can come
back at a different speed: on Ed68 segment6 arrived at 2.54 words a second
against 2.67-2.71 for the segments around it, about 6 per cent slower, because
the provider's pacing is not fixed between calls.

So when only some chunks are re-synthesised:

- Measure the pace of the new pieces (words / duration) against the pieces they
  will sit beside, and say so in the report before publishing. A seam inside a
  read-along is audible at a chapter boundary.
- If the pieces belong to one long read or one segment set, either redo the whole
  set at the new pace or accept the seam knowingly. Do not swap a subset in and
  call it uniform.
- Once the paper has been delivered, do not re-render the rest to even out the
  pace. Swapping audio under an edition the reader has already heard is worse
  than the seam itself. Leave it and carry the measurement into the next edition.

## Audio sync (times.json) gotcha

`scripts/align_audio.py` names the audio reference it writes from the source json:

- With a `day` key it writes `audio/d<day>-full.m4a`.
- Without a `day` key it derives the name from the output file, so
  `audio/lr84-full.times.json` correctly points at `audio/lr84-full.m4a`.

So align the long read against a source json **without** a `day` key. Passing
`editions-src/day-84.json` for the long read silently produces a `d84-full`
reference and the long-read player loses its sync. Extract the long read's own
entry from `editions-src/longreads.json` and drop `day` first:

    python3 -c "import json;d=json.load(open('editions-src/longreads.json'))['84'];d.pop('day',None);json.dump(d,open('/tmp/lr84-src.json','w'))"
    python3 scripts/align_audio.py audio/lr84-full.mp3 /downloads/ed84audio/lr-full.txt /tmp/lr84-src.json audio/lr84-full.times.json

### Sync fallback: allowed only when transcription is impossible

`align84_run.py` (and its siblings) force `align_audio.py`'s
silence-anchored path by stubbing `transcribe_clips`. That path places
sentences proportionally across real speech time and snaps each boundary to a
pause the audio actually contains. It is pause-anchored, not transcript-anchored.

Allowed only when the transcription route is genuinely unavailable (the tool
that reads a clip is missing from the box, or the per-clip retry ladder would
run past the command window). Not allowed because it is faster. The preferred
route is the transcript-anchored one, and when the fallback is used the run
report must say so, with the block coverage and average match ratio.

### A check for presence is not a check for absence

Copy-forward and stale-carryover faults survive a grep for the corrected wording,
because grepping the new phrase finds the files that have it and says nothing
about the files that still have the old one. Edition 84 shipped a full read whose
first seconds said "edition eighty" and "Saturday the twenty-sixth", and a
front-page paragraph still saying "the controls take effect", because the fix was
applied to the parts that contained the corrected sentence and nobody looked at
the parts that did not.

So after any late text change: sweep the masters themselves. Split every mp3
into 30-second clips, transcribe each clip with `tools read`, and read what the
audio actually says. `tools read` works from the tools box on workspace paths, so
the clips can be cut in the workspace and read from the tools box.

### Verify the exchange's answer, not just the lookup

A BSE scrip code that looks valid can return a different company silently.
Edition 84 cited a filing at scrip 531950, which BSE returns as VERTEX, not Yes
Bank (532648). An announcement search on the wrong code comes back empty, and a
document URL on the wrong code resolves to another company's filing.

So: every filing, before it goes in the paper, is checked by the company name
the exchange returns for that code, not only by the code looking plausible.

### Check the URLs, not just the prose

The same fault passed every text check: the sentence read correctly, the link
label was accurate, and the URL was syntactically fine. It just pointed at
another company's document. Preflight cannot see that.

So: for each citation, open what the URL resolves to and confirm the document is
the one the label names. Never construct a filing URL from a pattern; if the real
URL is not in hand, print the label without a link.

### A publication date from search is not a date

Search results and aggregator cards report a page as fresh when it is not. The
mechanism, seen on one domain on 28 December 2026: pages with no
`article:published_time`, no `og:updated_time` and no JSON-LD `datePublished`
carry only the caching plugin's stamp, and WP-Super-Cache writes "Cached page
generated by WP-Super-Cache on <today>" seconds before serving. Search reads that
and reports today. Three pages from that domain came back as fresh and were from
June 2024, 19 December and March 2025.

So: a date comes from the article body as the publisher prints it, or from the
primary document's own date. A search result's date field is not acceptable
evidence in the sources line or for the seven-day gate. A page with no body date
is undated, not fresh, and does not enter the paper as current.

Anything in a generator that trusts a date from a search result or a fetch rather
than from the document it cites is a bug of the same family as the hard-coded
opening and the date-keyed strip rule.
