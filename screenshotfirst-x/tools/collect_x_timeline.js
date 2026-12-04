// Collect an X (Twitter) profile's own posts, back to a cutoff date, from your logged-in browser.
//
// How to use:
//   1. Open https://x.com/<handle> (Posts tab) in a logged-in browser.
//   2. Paste this whole file into DevTools > Console and press Enter
//      (or have Claude inject it). Edit HANDLE / CUTOFF below first if needed.
//   3. It scrolls the timeline by itself. Progress: window.__xc.status()
//   4. When done it sends the data to tools/x_receiver.py (start that first),
//      which writes it into dataset/raw/. Then build: py -I tools/build_dataset.py dataset dataset/raw/*.json
//      Full steps: tools/README.md
//
// It only reads what the page shows you. Images are recorded as their
// original-size URLs (name=orig) on pbs.twimg.com. Long posts are cut off on
// the timeline (truncated: true); tools/README.md covers the full-text pass.
(() => {
  const HANDLE = (location.pathname.split('/')[1] || 'screenshotfirst').toLowerCase();
  const CUTOFF = new Date('2024-07-15T00:00:00Z');
  const RECEIVER_PORT = 8765;      // tools/x_receiver.py
  const STEP_MS = 1400;            // wait after each scroll so posts load
  const MAX_STALLS = 40;           // give up after this many scrolls with nothing new
  const SCROLL_STEP = 0.6;         // fraction of a screen per scroll; bigger skips tall posts

  if (window.__xc && window.__xc.running) { console.log('[xc] already running'); return; }
  const xc = window.__xc = {
    running: true, done: false, reason: '', tweets: {}, stalls: 0, scrolls: 0,
    status() {
      const list = Object.values(this.tweets);
      const dates = list.filter(t => !t.pinned).map(t => t.date).sort();
      return { running: this.running, done: this.done, reason: this.reason, scrolls: this.scrolls,
               tweets: list.length, images: list.reduce((n, t) => n + t.images.length, 0),
               oldest: dates[0] || null, newest: dates[dates.length - 1] || null };
    },
    stop() { this.running = false; this.reason = 'stopped by user'; },
  };

  function origUrl(src) {
    const u = new URL(src);
    u.searchParams.set('name', 'orig');
    return u.toString();
  }

  function grab() {
    let added = 0;
    for (const art of document.querySelectorAll('article[data-testid="tweet"]')) {
      const time = art.querySelector('time');
      const link = time && time.closest('a');
      const m = link && (link.getAttribute('href') || '').match(/^\/([^/]+)\/status\/(\d+)/);
      if (!m) continue;
      const [, author, id] = m;
      const social = (art.querySelector('[data-testid="socialContext"]') || {}).innerText || '';
      const textEl = art.querySelector('[data-testid="tweetText"]');
      // images of this post and of any quoted post inside it
      const images = [...new Set([...art.querySelectorAll('img[src*="pbs.twimg.com/media/"]')]
        .map(i => origUrl(i.src)))];
      const videoPosters = [...new Set([...art.querySelectorAll('video[poster]')].map(v => v.poster))];
      const t = {
        id, author,
        url: `https://x.com/${author}/status/${id}`,
        date: time.getAttribute('datetime'),
        pinned: /pinned/i.test(social),
        repost: author.toLowerCase() !== HANDLE,
        text: textEl ? textEl.innerText : '',
        truncated: !!art.querySelector('[data-testid="tweet-text-show-more-link"]'),
        images, videoPosters,
      };
      const old = xc.tweets[id];
      if (!old) { xc.tweets[id] = t; added++; }
      else {
        // keep the richest version seen (images load lazily)
        if (t.images.length > old.images.length) old.images = t.images;
        if (t.videoPosters.length > old.videoPosters.length) old.videoPosters = t.videoPosters;
        if (t.text.length > old.text.length) old.text = t.text;
      }
    }
    return added;
  }

  function oldEnough() {
    // stop once the 5 oldest non-pinned own posts seen are all before the cutoff
    const own = Object.values(xc.tweets).filter(t => !t.pinned && !t.repost).map(t => new Date(t.date));
    return own.filter(d => d < CUTOFF).length >= 5;
  }

  function retryButton() {
    return [...document.querySelectorAll('button, [role="button"]')].find(b => /^\s*retry\s*$/i.test(b.innerText));
  }

  function payload() {
    const list = Object.values(xc.tweets)
      .filter(t => new Date(t.date) >= CUTOFF)
      .sort((a, b) => b.date.localeCompare(a.date))
      .map(t => ({ ...t, kind: t.pinned ? 'pinned' : t.repost ? 'repost' : 'post' }));
    return { handle: HANDLE, cutoff: CUTOFF.toISOString(), collected: new Date().toISOString(),
             source: 'profile timeline', count: list.length, tweets: list };
  }

  // Default: hand the data to tools/x_receiver.py on this computer (no download prompt).
  // Start the receiver first. This navigates the tab away from X, so it runs last.
  function save() {
    const data = payload();
    console.log(`[xc] sending ${data.count} posts to the local receiver on port ${RECEIVER_PORT}`);
    location.href = `http://127.0.0.1:${RECEIVER_PORT}/receive#` + encodeURIComponent(JSON.stringify(data));
  }
  // Fallback if the receiver isn't running: __xc.download() saves to the Downloads folder instead.
  function download() {
    const blob = new Blob([JSON.stringify(payload(), null, 2)], { type: 'application/json' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = `${HANDLE}-tweets.json`;
    document.body.appendChild(a); a.click(); a.remove();
  }
  xc.save = save;
  xc.download = download;

  // Long posts are cut off on the timeline. Open each one inside the app (no
  // page reload, so collected data survives) and read its full text.
  async function fullText(t) {
    history.pushState({}, '', `/${t.author}/status/${t.id}`);
    dispatchEvent(new PopStateEvent('popstate', { state: {} }));
    for (let i = 0; i < 40; i++) {
      await new Promise(s => setTimeout(s, 400));
      if (!location.pathname.endsWith(t.id)) continue;
      const head = t.text.slice(0, 40);
      for (const art of document.querySelectorAll('article[data-testid="tweet"]')) {
        const el = art.querySelector('[data-testid="tweetText"]');
        if (!el || art.querySelector('[data-testid="tweet-text-show-more-link"]')) continue;
        const own = [...art.querySelectorAll('a[href*="/status/"]')]
          .some(a => (a.getAttribute('href') || '').split('?')[0].endsWith('/status/' + t.id));
        if (own || (head && el.innerText.startsWith(head))) return el.innerText;
      }
    }
    return null;
  }
  async function fillFullText() {
    const todo = Object.values(xc.tweets).filter(t => t.truncated && new Date(t.date) >= CUTOFF);
    xc.reason += `; full text for ${todo.length} long posts`;
    for (const t of todo) {
      const text = await fullText(t);
      if (text) { t.text = text; t.truncated = false; }
      await new Promise(s => setTimeout(s, 700));
    }
  }
  xc.fillFullText = fillFullText;

  (async () => {
    while (xc.running) {
      const added = grab();
      xc.stalls = added ? 0 : xc.stalls + 1;
      if (oldEnough()) { xc.reason = 'reached cutoff'; break; }
      if (xc.stalls >= MAX_STALLS) { xc.reason = 'timeline stopped loading (end, or rate limit)'; break; }
      const r = retryButton();
      if (r) { r.click(); await new Promise(s => setTimeout(s, 5000)); }
      window.scrollBy(0, window.innerHeight * SCROLL_STEP);
      xc.scrolls++;
      await new Promise(s => setTimeout(s, STEP_MS));
    }
    grab();
    await fillFullText();
    xc.running = false; xc.done = true;
    console.log('[xc] finished:', xc.reason, xc.status());
    save();
  })();
  console.log('[xc] started for @' + HANDLE + ', back to ' + CUTOFF.toISOString().slice(0, 10));
})();
