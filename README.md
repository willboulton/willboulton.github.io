# willboulton.github.io

Personal academic site built with [al-folio](https://github.com/alshedivat/al-folio).

## Local preview

```bash
docker compose up
```

Then open http://localhost:8080

## Deploy

Push to `main`. GitHub Actions builds and deploys to GitHub Pages automatically.

## Key files

- `_config.yml` — site settings, URL, plugins
- `_pages/about.md` — homepage bio
- `_data/socials.yml` — social links (Scholar ID, LinkedIn, etc.)
- `_data/cv.yml` — CV page data
- `_bibliography/papers.bib` — publications (BibTeX)
- `_posts/` — blog posts (`YYYY-MM-DD-slug.md`)
- `_projects/` — research projects
- `assets/img/prof_pic.jpg` — profile photo (replace this)
