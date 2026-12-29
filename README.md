# Jonathan Hustead | Portfolio

Astro portfolio for [jonathanhustead.com](https://jonathanhustead.com).

## Stack

- Astro 7 (static output)
- TypeScript
- Native CSS (no UI framework)
- Web3Forms for contact
- `@astrojs/sitemap` for SEO

## Develop

```bash
npm install
npm run dev
```

## Build

```bash
npm run build
npm run preview
```

## Contact form

Copy `.env.example` to `.env` and set `PUBLIC_WEB3FORMS_ACCESS_KEY` if you need to override the default access key.

## Content

Site copy, experience, education, skills, and project metadata live in `src/data/site.ts`. The site generates `/index.md` from the same data. Featured captions live in `src/components/Projects.astro`. Run `python scripts/generate_resume.py` after `npm ci` and `python -m pip install reportlab fonttools brotli` to build the single-page PDF with embedded fonts and `python scripts/generate_icons.py` with Pillow to regenerate the monogram assets. Update asset version queries when replacing cached files.
