# portfolio2.0 — the developer portfolio that started it all

**A neumorphic, animated single-page portfolio — typed-text hero, scroll-reveal sections, skill meters, a portfolio grid with modal case studies, light and dark themes — live at [shravanrevanna.me/portfolio2.0](http://shravanrevanna.me/portfolio2.0/). Pure static HTML/CSS/JS: no build, no framework, deploys anywhere in seconds.**

![CI](https://github.com/myselfshravan/portfolio2.0/actions/workflows/ci.yml/badge.svg)

![portfolio2.0 home screen](docs/screenshot.png)

## What it is

The 2022 version of my personal site, built in my first year of Computer Science (AI & ML) at Ramaiah Institute of Technology. I took the Inbio template and made it mine: my own hero, bio, rotating typed headline, skills, education, logo and links on `index.html`, plus a restyled `style.css`.

## What makes it fun

- **Typed-text hero:** the headline rotates through roles ("Self taught Web Developer", "AI and ML Enthusiast", "Creative Front-end Web Developer").
- **Soft neumorphic UI** with scroll-spy navigation, smooth scrolling and AOS / WOW reveal animations.
- **Skill meters, an education and resume timeline, a portfolio grid with modal details, and a blog section.**
- **50 page variants** ship with it (designer, photographer, freelancer, consulting, white and dark versions…), ready to remix.
- **Zero tooling.** Open `index.html` and it runs.

## How it works

```mermaid
flowchart LR
  B[Browser] --> I[index.html]
  I --> CSS[assets/css<br/>Bootstrap + style.css]
  I --> JS[assets/js<br/>jQuery · Slick · AOS · WOW · Feather · text-type]
  I --> IMG[assets/images]
  F[Contact form] -. AJAX .-> M[mail.php<br/>PHP hosts only]
  GH[GitHub Pages] --> B
```

Everything is static and served by GitHub Pages. `mail.php` handles the contact form on hosts that run PHP (Pages doesn't).

## Quickstart

```bash
git clone https://github.com/myselfshravan/portfolio2.0 && cd portfolio2.0
python3 -m http.server 8000      # open http://localhost:8000
```

Check it before you ship:

```bash
python3 scripts/check_links.py index.html   # every local src/href on the live page must exist
python3 -m unittest discover -s tests       # tests for the link checker
```

## Make it yours

- Text, links and images: `index.html` (hero around the `cd-words-wrapper` headline, the `#features`, `#resume`, `#portfolio` and `#blog` sections).
- Colours and spacing: `assets/css/style.css` (the source SCSS is in `assets/scss/`).
- Contact email: `$to` and the headers in `mail.php`.

## Tech stack

HTML5 · CSS3 / SCSS · Bootstrap · jQuery · Slick carousel · AOS + WOW.js animations · Feather icons · particles.js · PHP (contact form) · GitHub Pages · GitHub Actions (link check + tests)

## Credits and license

Built on the **Inbio** personal portfolio template by [Rainbow-Themes](https://themeforest.net/user/rainbow-themes/portfolio) (ThemeForest). The template's own license applies to its design, markup and assets, so this repo ships **without** an open-source license. My personal content (text, photos, logo) is © Shravan Revanna.
