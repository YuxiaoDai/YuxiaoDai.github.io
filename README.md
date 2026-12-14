# yuxiaodai.github.io

Personal site built with [Quarto](https://quarto.org), deployed to GitHub Pages.

## Local preview

```sh
quarto preview
```

## Add a post

1. Create `posts/YYYY-MM-DD-slug/index.qmd` (or `index.ipynb`) with `title`, `date`,
   `description`, and `categories` in the front matter.
2. Run `quarto render` locally so results are frozen into `_freeze/`; commit `_freeze/`.
   CI never re-runs experiments.
3. Push to `main`. The workflow renders the site and deploys it with GitHub Pages Actions.

## Content rules

- Desensitized content only: no employer, no work history, no job-search signals.
- Finance is fine as a research topic (for example, notes on published papers about LLMs in
  finance), but no investment advice and nothing about my own work.
- Numbers from my own experiments link to the script that produced them. Numbers quoted from
  papers cite the paper and its table or figure; redrawn figures link to their script.
- A post may have a Chinese translation as `zh.qmd` next to `index.qmd`. Only `index.*` files
  appear in the Writing listing, so each post is listed once.

## First-time setup

1. Push this repo as `YuxiaoDai/YuxiaoDai.github.io` (public).
2. Settings → Pages → Source: **GitHub Actions**. No `gh-pages` branch is used.
