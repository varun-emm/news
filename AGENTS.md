# AGENTS.md — rules for AI agents working on this repo

This repo is **Varun's NEWS**: a personal, non-commercial news reader app served from GitHub Pages at
https://varun-emm.github.io/news (repo `varun-emm/news`, branch `main`). Pushing to `main` publishes it.

Your normal job is the **daily content build** described below. Work through it end to end without asking
questions, then commit and push to `main`.

---

## 1. The golden rule: content only

You update **content files only**. You never change the app's design or functionality unless Varun
explicitly asks for that specific change in his own message.

**You MAY change (content):**
- `news.json`, `more.json`, `fun.json`, `hindi.json`, `stories.json`, `fashion-week.json`, `tenders.json`, `mba.json`
- files inside `archive/` (moving yesterday's files there, and `archive/index.json`)

**You must NOT change without Varun's explicit OK:**
- `index.html` (the whole app: layout, styles, scripts, tabs, behaviour)
- anything in `tools/`
- `manifest.webmanifest`, icons, images, `Readme.md`, this `AGENTS.md`, anything in `docs/`
- repo settings, workflows, branch names

If a build seems to need an app or tool change (a tool breaks, a site changes its layout, a new field
would help), **don't make it**. Finish what you can with the content files and tell Varun exactly what you
would change and why, so he can decide.

`python3 tools/check.py` enforces this: it fails if anything outside the content files changed. Only when
Varun has approved an app change in his own message may you run it as `APP_CHANGE_APPROVED=1 python3 tools/check.py`.

Other standing rules:
- Never get around a 401/403, paywall, login or bot check. Use another source instead.
  Known blocked: Axios, The Economist, Bloomberg, Unsplash pages, Mr Porter, GQ India, Permanent Style,
  Fashionista, Business of Fashion, Moneylife, ANI.
- Never guess a URL (article or image). Every URL must be one you actually retrieved.
- Every fact must come from a page you actually read today (for fashion: when the pool was collected).
  No facts from memory.
- Don't commit `tools/__pycache__` (it's in `.gitignore`).
- Don't put Varun's email or personal details into any request to an outside service.

---

## 2. How the app reads the content

`index.html` fetches these files from the repo root:
- `news.json`: today's main stories (sections: Hospitals, Money Desk, World, India, AI, F1)
- `more.json`: extra stories
- `fun.json`: good news plus today's fashion items (the app slots them between news cards)
- `hindi.json`: "Aaj ki Hindi" phrase cards (3 phrases a card, one card after every 5 stories)
- `stories.json`: the Insta-style story circles at the top (10 circles: 5 Dynasties + 5 History & Art)
- `tenders.json`: medical furniture tenders (the 🛏️ Tenders tab, with pages between hospital stories)
- `archive/index.json` lists past days; a past day loads `archive/<date>.json`, `archive/<date>-fun.json`,
  `archive/<date>-hindi.json` and `archive/<date>-stories.json`

Look at the existing files to match the exact formats. The current files are always the best example.

Helper tools (run from the repo root; they only need Python 3 and `curl`):
- `python3 tools/peek.py URL`: an article's title, description, og:image, date and opening text
- `python3 tools/heads.py URL [pattern]`: the latest headline links on a section page
- `python3 tools/photo.py queries.json photos.json`: free-licence Wikimedia Commons photos for `{"id": "search words"}`
- `python3 tools/fashionday.py DATE`: copies DATE's fashion items from `fashion-week.json` into `fun.json`
- `python3 tools/frame.py fun.json`: sets each fun item's `embed` flag
- `python3 tools/hue.py stories.json`: stores each story photo's main colour (optional)
- `python3 tools/tenders.py DATE`: fetches new medical furniture tenders from Bid Detail
- `python3 tools/check.py [DATE]`: validates everything (run before every commit)

---

## 3. The daily build (one edition per day, date in Asia/Kolkata)

### Step 1: start
`git pull origin main`. Today's date is `TZ=Asia/Kolkata date +%F`. If `news.json` already has today's date,
stop: today is done. If more than one day was missed, build only today. Older editions stay as they are;
just archive whatever is in the root files under their own date.

### Step 2: research and write

Use web search for fresh news, `tools/heads.py` to list section pages, and `tools/peek.py` to read
articles. Check each article's date (`article:published_time` / `datePublished`).
Good pages:
- https://inc42.com/buzz/, https://techcrunch.com/, https://www.aljazeera.com/, https://www.npr.org/sections/world/, https://www.theguardian.com/world
- https://techcrunch.com/category/artificial-intelligence/, https://www.theverge.com/ai-artificial-intelligence, https://the-decoder.com/
- https://www.thehindu.com/news/cities/bangalore/, https://www.thehindu.com/news/national/
- https://health.economictimes.indiatimes.com/news/hospitals (text is hidden; read the JSON-LD `articleBody`), https://www.expresshealthcare.in/news/, https://medicaldialogues.in/news/health/hospital-diagnostics
- https://www.bbc.com/sport/formula1, https://www.autosport.com/f1/news/
- good news: https://www.goodgoodgood.co/articles/rss.xml, https://reasonstobecheerful.world/feed/, https://www.goodnewsnetwork.org/feed/
- money: https://feeds.acast.com/public/shows/unhedged (curl), https://stratechery.com/feed/
- Google News RSS search (via curl): `https://news.google.com/rss/search?q=<words>+when:14d&hl=en-IN&gl=IN&ceid=IN:en`. Then find the publisher's own URL and read it.

The Hindu and Inc42 pages start with subscription boilerplate; read further into the text.

**news.json**, in this exact section order:
1. **HOSPITALS: at least 3, no upper limit.** New hospitals and hospital expansion in India: openings, new blocks or wings, bed additions, hospital acquisitions, AIIMS and government medical colleges, chains' expansion plans.
   - Include every real story from the last ~3 days; widen to ~7 days if there are fewer than 3.
   - Don't repeat hospital stories from the last 3 editions.
   - Prefer Bengaluru, Karnataka and Tamil Nadu when real.
   - All hospital stories go here, never in more.json.
2. **MONEY DESK: exactly 5.** One each from FT Unhedged, Axios Pro Rata (Dan Primack), StrictlyVC / TechCrunch Venture, Stratechery and The Economist. If one has nothing new or readable, use the best current money/VC story from another outlet and say whose report it is.
3. **WORLD: exactly 3**, from the last 24h and different regions.
4. **INDIA: exactly 3**: markets or economy, business or startups, and policy. Add a Bengaluru or Tamil Nadu item if there's a real one.
5. **AI: exactly 3.** Groundbreaking AI and frontier tech from the last ~48h (widen to ~7 days if quiet).
   - Covers new frontier models and capabilities, research breakthroughs, chips and compute, robotics, agents, AI in science and medicine, big open-source releases, and safety findings.
   - Prefer real technical advances over funding rounds or lawsuits. Add an India angle when real.
   - Don't repeat AI stories from the last 3 editions.
6. **F1: exactly 1.** The most important Formula 1 news from the last ~24–48h. Never repeat yesterday's F1 story.

Don't repeat yesterday's headlines in any section.

**more.json**: up to 20 extra verified stories, none overlapping with news.json: about 6 world, 5 India, 5 money/VC/tech and 3 more AI, most important first. No hospital stories. Fewer is fine.

**fun.json**: 3–4 GOOD NEWS items (real, last ~72h). Optionally 1 RECORD RELEASE, only for a landmark AI model or product launched in the last ~3 days (usually none). Fashion is added afterwards from the weekly pool (see below).

**hindi.json**: `{"date","generatedAt","levels":{"basic":[...],"acha":[...],"bahut":[...]}}` with exactly 24 NEW items per level.
- Each item is `{"hi","en"}`: casual spoken Hindi written ONLY in English letters (never Devanagari), with a natural English translation.
- Levels:
  - **basic**: very short, simple present-tense lines.
  - **acha**: everyday sentences with past/future tense and common slang.
  - **bahut**: fast, natural Hindi with idioms and longer sentences.
- Topics: food, work, traffic, weekend plans, family, friends, cricket, movies, weather, shopping and feelings. Bengaluru-life touches are welcome.
- Group phrases in threes that fit together (e.g. a question then its reply).
- No phrase may repeat from the last 7 days of `archive/*-hindi.json`.

**stories.json**: the 10 story circles. Match the current file's shape: circle `dynasty` (title "Dynasties", 👑, color `#7a5a12`, accent `#f5c451`), then circle `history` (title "History & Art", 🏛️, color `#5b2333`, accent `#ff9e7a`).
- **Count and order:** exactly 5 slides per circle. Put about 3 `"kind":"latest"` slides first (real news from the last ~14 days), then about 2 `"kind":"past"` slides, each with an `"era"` like "1639" or "9th–13th c.". On quiet days use more past slides.
- **Slide format:** `{"id" (d1–d5 / h1–h5), "kind", "label" (≤12 characters, shown under the circle), "era"? (past only), "title" (≤ ~12 words), "body": [3–4 short factual lines], "source" (publisher · short date, or the reference's name), "url", "image"?}`.
- **Subjects:** every slide needs a different subject. Never reuse a slide URL or title from the last 14 days of `archive/*-stories.json`.
- **DYNASTIES:** family business dynasties and how founders hand over control. Covers splits, settlements and family holding companies, and how business equity becomes lasting family wealth (Varun's "Dhirubhai model"). Examples: Arnault/LVMH, Hermès, Prada (1913 Group), Murugappa, Godrej, Bajaj, Ambani/Reliance, TVS, Tata, Birla, Mahindra, Wadia, Walton, Agnelli, Porsche-Piëch, Samsung, Mars.
- **HISTORY & ART:**
  - Colonial-era Madras: Fort St George, George Town, Mylapore, Indo-Saracenic buildings, Madras people and institutions.
  - Indian art history: Chola bronzes, Tanjore painting, Mughal and Rajput miniatures, Company school, Ravi Varma, the Bengal and Bombay schools, the modernists.
  - World art and buildings: cathedrals, temples, palaces, museums, restorations, discoveries, auctions and restitution.
- **Photos:** use `tools/photo.py`. Every circle's photo is its face, so try hard. Drop any photo that could be mistaken for the subject (a different painting, an unrelated building).

**WEEKLY FASHION** (`fashion-week.json` feeds ~7 items a day for 7 days). If it has items for today, skip this step. Otherwise collect a new week:
- **Archive the old pool:** `git mv fashion-week.json archive/<its weekStart>-fashion-week.json`.
- **What to gather:** 49–56 men's and celebrity fashion articles from the last ~10 days that aren't in any `archive/*-fun.json` or archived pool.
- **File shape:** `{"weekStart": today, "weekEnd": today+6, "generatedAt", "items": [...]}`.
- **Item shape:** `{"day", "id": "<day>-fw<n>", "type": "fashion", "category", "source", "emoji", "color", "headline", "caption", "body": [3 sentences], "url", "linkLabel", "published", "image": {"url": the article's own og:image, "credit", "creditUrl", "preview": true}}`.
- **Order:** 7–8 items per day, with the freshest articles on the earliest days.
- **Variety rules:**
  - At least 8 publishers across the week.
  - Each day needs at least 4 publishers, with at most 2 items per publisher. GQ + GQ UK count as one publisher, and so do Esquire + Esquire UK. Highsnobiety gets at most 1 a day.
  - `category` is one of clothing | celebrity | watch | accessory | brand | culture | footwear | grooming.
  - Footwear: at most 1 a day and 6 a week. Watches: at most 2 a day. Grooming: at most 1 a day.
- **Readable sources:**
  - GQ: https://www.gq.com/style (`/story/`); GQ UK: https://www.gq-magazine.co.uk/fashion and /watches (`/article/`)
  - Esquire: https://www.esquire.com/style/ and /uk/style/
  - Vogue: https://www.vogue.com/fashion (`/article/`)
  - Dazed: https://www.dazeddigital.com/fashion
  - WWD: https://wwd.com/menswear-news/
  - Robb Report: https://robbreport.com/style/
  - The Rake: https://therake.com/stories/
  - Harper's BAZAAR: https://www.harpersbazaar.com/fashion/
  - Also Put This On, Vogue India, The Cut, Hodinkee and Highsnobiety.
- **Skip:** sponsored posts ("Created by", "From Esquire for", brand partners), deals, sales and gift guides.
- **Writing:** caption ≤18 words. Body is 3 short sentences; the last is a "How to wear it:" or "Style lesson:" tip.
- **Every day, after writing fun.json**, run `python3 tools/fashionday.py <today>` then `python3 tools/frame.py fun.json`.

**MEDICAL FURNITURE TENDERS**: search every third day only, when `tenders.json` `lastSearched` is 3 or more days before today.
- **Fetch:** run `python3 tools/tenders.py <today>`. It adds new tenders to the front of the list and sets `lastSearched`.
- **What counts:** check every new tender by hand. Keep only:
  - patient and bed furniture: beds, mattresses with beds, stretchers, trolleys, couches, examination/delivery/OT tables, bedside lockers, wheelchairs, IV stands, ward furniture;
  - office furniture for a hospital or health institution.
- **What goes:** equipment-only, lab, veterinary, repair/AMC, auction/scrap and construction tenders. Remove them from `tenders` and add their `tid` to `rejected`.
- **Fields to fill on each kept tender:**
  - `state`: from the address, organisation or PIN; write "Not stated" if it can't be told, never guess.
  - `name`: ≤ ~8 words naming the item and buyer.
  - `desc`: 1–2 plain sentences.
  - `items`: a clean list, ≤14 items.
  - `checked: true`.
- **VALUE (Varun needs at least a rough value on every tender):** if `value` is empty, do a second web search (buyer + items + "GeM" / "tender" / "estimated value" / "EMD"; an EMD of ~2% points to the value).
  - If you find the real figure, set `"value": "INR <amount>"` and `"valueSource": "<https url>"`.
  - Otherwise add `"estimate": {"low", "high", "basis"}`. The basis starts with "Rough estimate: the listing gives no value, and a second search found no published figure." and then says how you got the range (similar tenders' real values, or item prices you retrieved).
  - Keep the range honest and wide when the quantity is unknown. Never present an estimate as the real value.
- **Never** delete or edit older tenders. You may only add a real value to an old tender that has just an estimate.
- If Bid Detail is down or blocks you, leave `lastSearched` alone so the next day retries.

### Step 3: photos (never guess an image URL)
- Fashion, good news and releases use the article's own og:image as `{"url","credit": publication,"creditUrl": article,"preview": true}`.
- News stories and story slides use `tools/photo.py`. Check each returned title really fits the story (never show one hospital brand's building on another brand's story). Use only `url/credit/creditUrl/license`. Leave `image` out when nothing fits.

### Step 4: formats
- **Story** (news.json / more.json):
  - Fields: `{"id","section","source","kicker","emoji","stat","statLabel","headline","body":[3 sentences],"joke","vc","url","linkLabel","color","font","image"?}`.
  - `section`: health | money | world | india | ai | f1.
  - ids: h1…hN, m1–m5, w1–w3, i1–i3, a1–a3, r1 (news.json); x1… (more.json). All are prefixed with the date, e.g. `2026-12-17-w1`.
  - `color`: a hex suited to the mood, dark enough for white text, never repeated within a file.
  - `font`: news | impact | tech | finance | serious | editorial.
  - `stat` drives the animated graphic. Use a real number: "-16%", "$1B", "₹5,645 cr", "1,538 → 2,204", bed counts, points gaps, benchmark scores.
  - `vc`: the business angle. For AI it's the market angle, for hospitals the business or public-health angle, for F1 the business-of-sport angle.
- **fun.json:** `{"date","generatedAt","items":[{"id" (date-f1…),"type":"good"|"release"|"fashion","source","emoji","headline","caption" (≤18 words),"body":[2–3 sentences],"url","linkLabel","color","image"?,"embed"}]}`.
- **news.json / more.json:** `{"date","generatedAt" (ISO),"stories":[...]}`.
- **Writing:**
  - Basic English and short sentences; explain jargon. Use your own words, with no quote over 10 words.
  - Headline ≤ ~10 words; body < ~70 words. The first sentence must work alone as a description.
  - Jokes are light and witty, never partisan, and never at the expense of patients or victims.
  - The joke is `""` for deaths, disasters, crashes with injuries, attacks, violence, abuse or tragedy.

### Step 5: archive, validate, publish
1. Archive the previous edition under ITS date (skip any that already exist):
   `git mv news.json archive/<its date>.json` (no "-news" suffix), `git mv fun.json archive/<its date>-fun.json`,
   `git mv hindi.json archive/<its date>-hindi.json`, `git mv stories.json archive/<its date>-stories.json`
   (and `mba.json` → `archive/<its date>-mba.json` once the MBA deck exists). Add that date to the front of
   `archive/index.json` `"days"` (no duplicates). `tenders.json` is never archived.
2. Write the new files, run `tools/fashionday.py <today>` then `tools/frame.py fun.json`.
3. Run `python3 tools/check.py`. Fix every problem it lists. Don't commit until it prints OK.
4. Commit as `NEWS <date>` and `git push origin main` (retry on network errors). If Codex makes a PR
   instead, it must touch only content files.
5. Report in a few lines:
   - the top headline per section;
   - how many hospital stories ran;
   - today's fashion publishers, and whether a new fashion week was collected (with its publisher and item counts);
   - the 10 circle labels;
   - whether today was a tender search day, and if so: tenders added (with states), rejected, real values found vs estimates, and the new total;
   - anything that went wrong.

---

## 4. MBA learning deck (pending app change, approved by Varun)

Varun has approved ONE app change: the MBA learning deck and the 5-day test. It's described in
`docs/mba-deck.md`; the syllabus is in `docs/mba-syllabus.md`. Until that feature is built and merged, skip
`mba.json` in the daily build. Once it exists, the daily build also writes `mba.json` as that spec says.
