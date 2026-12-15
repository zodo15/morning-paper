import crypto from 'node:crypto';
import { loadFeed } from './_lib.js';

/* The Cards feed carries the last three days only. Older cards are deleted from
   storage by the trim action in /api/card, and this window is the second line of
   defence: if a trim is ever missed, stale cards still cannot be served. */
const FEED_WINDOW_MS = 3 * 24 * 60 * 60 * 1000;

/* The feed must never be served from a cache: a card published a second ago has to
   show up on the next plain reload, and a push opens a deep link into the list.
   s-maxage + stale-while-revalidate used to hold a published card back for up to
   90 seconds, so the reader landed on the previous card. Every request now reads
   the feed (loadFeed falls back to its last-good copy if GitHub is unhappy) and
   carries a version the client can compare against what it has stored. */
export default async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store, max-age=0, must-revalidate');
  try {
    const state = await loadFeed({ maxAge: 0 });
    state.cards.sort((a,b) => a.publishedAt < b.publishedAt ? 1 : -1);
    const cutoff = Date.now() - FEED_WINDOW_MS;
    const cards = state.cards.filter(c => Date.parse(c.publishedAt) >= cutoff).slice(0, 80);
    const v = crypto.createHash('sha1').update(JSON.stringify(cards)).digest('hex').slice(0, 12);
    res.setHeader('X-Cards-Source', state.source);
    res.setHeader('X-Cards-Version', v);
    res.status(200).json({ cards, v });
  } catch (e) { res.setHeader('Cache-Control','no-store'); res.status(503).json({ error: 'Cards temporarily unavailable' }); }
}
