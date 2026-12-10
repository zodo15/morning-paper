# GitHub Pages is over its published-site size limit

Written 10 December 2026, after the Edition 66 publish.

## What is happening

The `gh-pages` branch carries every edition's audio and is served by GitHub Pages
at `https://zodo15.github.io/morning-paper/`.

- 631 files in `audio/`, 1.68 GB total (1,807,166,043 bytes) as of Edition 66.
- GitHub Pages' published-site soft limit is 1 GB, so the site is about 1.7x over it.
- Build times have stretched: the Edition 65 build took 3m51s; the Edition 66 build
  for commit 658320f took about 12m30s.
- On 9 December one Pages build errored outright ("Page build failed", commit 42a9b00)
  and only succeeded on the next commit.

During the Edition 66 publish the new audio returned 404 for roughly 13 minutes after
the push, while the previous edition's audio kept serving 200. Nothing was wrong with
the push itself: the files were confirmed present on the branch, and the site caught up
when the build finished.

## Why it matters

The daily paper depends on audio being reachable when the edition goes live. A build
that fails, or that takes longer than the gap between publish and delivery, leaves the
audio buttons dead at the moment the user opens the paper.

## Options, none adopted yet

1. Keep the last N editions on `gh-pages` and move older audio to an archive branch
   (or a tarball in the repo), so nothing is lost and the published site stays under 1 GB.
   Cheap, reversible, but old editions lose playable audio unless it is re-hosted.
2. Move audio to object storage or a CDN and keep only the current edition on Pages.
   The durable fix; a build change, so it needs the user's agreement first.
3. Do nothing and accept slower, occasionally failing builds.

Decision is with the user, not taken in the build.
