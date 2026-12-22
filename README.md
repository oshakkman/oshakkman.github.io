# OOS — Order of Systems: website and how to run it

Live: https://oshakkman.github.io (also on Netlify once connected, see below).
Previous design, kept for reference: https://oshakkman.github.io/previous/

## What is on the site

| Page | Address | What it does |
|---|---|---|
| Home | `/` and `/ar/` | Hero, this week's note, systems check, offerings, portfolio, principles, join, let's talk. |
| Library | `/library/` | Every note that is live, newest first, filter by series. |
| Notes | `/notes/<name>/` | Full version of each social post: steps, checklists that remember ticks, copy, print/PDF, share. |
| Systems check | `/tools/systems-check/` | 10 questions → score, weakest area, matching notes, email result. |
| Risk list | `/tools/risk-list/` | List, score and sort risks; print or copy. |
| Link in bio | `/start/` | For Instagram and TikTok bios. Always shows this week's note first. |
| Short links | `/n/05` (English), `/a/05` (Arabic) | Used in captions. The number is the post number. |

Everything exists in English and Arabic. Notes go live on their posting day by themselves (see `config.js`).

## Settings you can change yourself (no code)

Open `config.js` on GitHub → pencil icon → change the value between the quotes → "Commit changes". Live in about a minute.

- `CAMPAIGN_START`: the Sunday the social campaign starts. Notes appear on Sun/Tue/Thu from that date.
- `FORM_TO`: where messages, sign-ups and systems check results are sent.
- `WHATSAPP_CHANNEL`, `LINKEDIN`, `INSTAGRAM`, `YOUTUBE`, `TIKTOK`: paste full links. Buttons appear when filled.
- `GOATCOUNTER`: your GoatCounter code, for visitor numbers.

## One-time switches (do these before the first post)

1. **Contact form:** send one test message from the website. FormSubmit emails you an "Activate" link: click it once. Until then, nothing reaches you.
2. **Visitor numbers:** sign up free at goatcounter.com, pick a code (e.g. `oos`), put it in `config.js`.

## Connect Netlify (free, about 5 minutes, on a computer or iPad)

1. Go to app.netlify.com and sign in with GitHub.
2. **Add new project → Import an existing project → GitHub**, allow access to `oshakkman.github.io`, choose it.
3. Leave the settings as they are (the `netlify.toml` file sets them: no build command, publish folder `.`). Press **Deploy**.
4. **Project configuration → Change project name**, e.g. `orderofsystems` → your address becomes `orderofsystems.netlify.app`.
5. From now on, every change pushed to GitHub updates both GitHub Pages and Netlify automatically.

**Custom domain (optional, about 10–12 USD a year):** buy it at Cloudflare or Porkbun, then in Netlify: **Domain management → Add a domain** and follow the steps it shows. Turn on auto-renew. When the domain is live, ask Claude to switch the links in captions and the site to it.

## How content flows

Social posts are written once in `Rafiq-by-OOS/oos-community/content.js`. From there:
- images and reels are rendered (`render.js`),
- the playbook, calendar and captions are generated (`build-playbook.js`, `build-campaign.js`),
- the website notes are generated: `node oos-community/export-site.js`, then here `python3 _src/build.py`.

The website pages are plain files, already built. `_src/` holds the generator and the words (`_src/strings.py`).

## Costs

GitHub Pages, Netlify (free plan), FormSubmit, GoatCounter: 0. A domain is the only optional cost.

engineering change.

## Adding a file to the Library (PDF, Excel, tool)
1. Put the file in the `files/` folder.
2. Add one entry to `_src/resources.json` (type, date, link, English and Arabic title and line).
3. Run `python3 _src/build.py`. It shows first in the home page carousel and in the Library's "Templates and files".

## SPACE demo
`/space/` is a stand-alone page (English and Arabic toggle). The 2-page guide is `files/space-loyalty-system.pdf`.
