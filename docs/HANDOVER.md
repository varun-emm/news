# Handover to ChatGPT Codex

Everything Codex needs is in this repo:
- `AGENTS.md` (repo root): the rules and the full daily build. Codex reads it automatically.
- `tools/check.py`: validates content, and blocks changes to the app or tools.
- `docs/mba-deck.md` + `docs/mba-syllabus.md`: the one approved app change (MBA deck + 5-day test).

State at handover:
- The last published edition is **2026-12-15**. 12-16 was never built.
- The fashion pool covers 12-09 to 12-15, so the first build must collect a new fashion week.
- Tenders were last searched on 12-15. With 44 tenders, the next search is due 12-18.
- The live app is v4.18.

## Step 1: set up the Codex environment (once)

In ChatGPT → Codex → Settings → Environments, create or edit the environment for `varun-emm/news`:
1. **Repository:** `varun-emm/news`, branch `main`.
2. **Internet access:** turn it **on** for the agent. Codex blocks it by default, and without it Codex can't research anything. If it asks for a domain list, choose "all domains", or at least allow:
   - News: inc42.com, techcrunch.com, aljazeera.com, npr.org, theguardian.com, theverge.com, the-decoder.com, thehindu.com, health.economictimes.indiatimes.com, expresshealthcare.in, medicaldialogues.in, bbc.com, autosport.com, news.google.com, feeds.acast.com, shows.acast.com, stratechery.com.
   - Good news: goodgoodgood.co, reasonstobecheerful.world, goodnewsnetwork.org.
   - Fashion: gq.com, gq-magazine.co.uk, esquire.com, vogue.com, dazeddigital.com, wwd.com, robbreport.com, therake.com, harpersbazaar.com.
   - Photos and reference: commons.wikimedia.org, upload.wikimedia.org, en.wikipedia.org.
   - Tenders: biddetail.com.
   - Image hosts: hips.hearstapps.com, media.gq.com, media.gq-magazine.co.uk, assets.vogue.com, images-prod.dazeddigital.com.
3. **Setup script:** none needed. The tools use only Python 3 and `curl`.
4. **Pushing:** Codex usually opens a pull request instead of pushing to `main`. That's fine: merge the PR each morning. It's also safer, because you see what changed. If you'd rather have direct pushes, let Codex push to `main`.

## Step 2: paste this as the daily task in Codex

> Do today's daily NEWS build for this repo, exactly as AGENTS.md describes (Section 3), for today's date in
> Asia/Kolkata. Change content files only: news.json, more.json, fun.json, hindi.json, stories.json,
> fashion-week.json, tenders.json, mba.json and archive/. Do not touch index.html, tools/ or anything else.
> Run `python3 tools/check.py` and fix everything it reports before committing. Commit as "NEWS <date>".
> Finish with the short report from AGENTS.md Step 5.

**First day only**, add: "12-16 was never built, so archive the 12-15 files under 2026-12-15 and build only today."

## Step 3: the MBA deck (once, before or after the first daily build)

> Build the MBA learning deck and 5-day test exactly as docs/mba-deck.md describes. This is an approved app
> change to index.html (and the listed edits to tools/check.py and AGENTS.md). Keep every existing design and
> feature unchanged. Test it in a phone-sized browser, then write the first mba.json (S1).
> Run `APP_CHANGE_APPROVED=1 python3 tools/check.py` before committing.

## Step 4: running it every day

- **Easiest:** start the Step 2 task each morning in Codex, then merge its PR.
- **If Codex offers scheduled or recurring tasks** (check the Codex settings; this may have changed), schedule the Step 2 prompt daily at about 03:40 IST.
- **Fully automatic alternative:** a GitHub Actions workflow on a daily timer that runs Codex with an OpenAI API key saved as a repo secret. API usage is billed separately from ChatGPT. Ask Codex to set this up only if you want it, since it's an app/repo change.

## Content-only safety

- `AGENTS.md` tells Codex the rule.
- `tools/check.py` fails if any file outside the content list changed. Codex must run it before committing.
- With PRs, you can also see the file list before merging. If you ever see `index.html` or `tools/` in a daily PR you didn't ask for, don't merge it.

## Optional: a normal ChatGPT chat

Normal chat with the GitHub connector is fine for questions ("what did today's edition cover?") and small
content fixes. The daily build itself needs Codex, because it runs the Python tools and fetches many pages.
