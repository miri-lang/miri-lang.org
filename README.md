# miri-lang.org

The website for **Miri: GPU-first programming language** — homepage, documentation, and eight live GPU demos that are real Miri programs compiled to WebGPU.

Jekyll with `jekyll-feed` (part of GitHub Pages), deployed to GitHub Pages from `main`. Live at [miri-lang.org](https://miri-lang.org).

## Running it locally

```bash
bundle install
bundle exec jekyll serve      # http://localhost:4000, with live reload
bundle exec jekyll build      # one-shot build into _site/
```

The GPU demos need a browser with WebGPU enabled. They degrade to a poster image and a message where it is unavailable, so the rest of the site works without it.

## Layout

```text
index.html            Homepage — hero, examples switcher, feature cards, demo previews
docs/                 Documentation hub, the language guide, the GPU guide, the game tutorial, the guide for coding agents
gpu-demos.html        The playground gallery; each demo has a page in _gpu_demos/
benchmarks.html       /benchmarks/ — rendered from _data/bench/ (generated)
blog/, _posts/        The blog index and its posts; Atom at /feed.xml
_layouts/             default (head, nav, footer, JSON-LD), docs pages, demo pages, blog posts, legal
_includes/            nav, footer, schema.html (structured data), email/address helpers
assets/
  css/style.css       The whole design system — one file, no preprocessor
  js/miri-demos.js    Loads and drives every compiled demo bundle
  demos/              Compiled Miri → WebGPU bundles + poster images
  fonts/              Self-hosted woff2
  img/                Logo SVGs and app icons (generated)
  og/                 1200×630 share cards (generated)
tools/                Build-side scripts (fonts, demos, brand assets, share cards)
impressum.html
datenschutz.html      German legal pages
```

## Generated files

Some files come from the [compiler repo](https://github.com/miri-lang/miri), checked out next to this one as `miri`, or from a script. Change the source and re-run the script instead of editing them by hand.

| Files | Regenerate with |
|---|---|
| Demo sources: `assets/demos/*.mi` and the code blocks in `_gpu_demos/` | `tools/gen_displayed_demos.py` |
| Compiled demos: `assets/demos/bundles/`, `assets/js/miri-gpu.js` | `tools/gen_demo_bundles.py` |
| Compiler output in the agent guide: `_data/agent_*.json`, `_data/diagnostics_schema.json` | `tools/gen_agent_docs.py` |
| Compiled steps of the game tutorial: `assets/demos/bundles/game-*.json`, from `_includes/examples/game-*.mi` | `tools/gen_game_tutorial.py` |
| Guide topic pages: `_docs_*/`, split from `docs/*/index.html` | `tools/split_docs.py` |
| Benchmark data and charts: `_data/bench/`, `assets/bench/` | `bench/export_site.py` in the compiler repo |
| Logo and icons: `assets/img/`, `favicon.ico` | `tools/gen_brand_assets.py` |
| Share cards: `assets/og/` | `tools/gen_og_images.py` |
| Fonts: `assets/fonts/` | `tools/fetch-fonts.rb` |

## License

Site content and code: [Apache-2.0](https://github.com/miri-lang/miri/blob/main/LICENSE), same as the compiler.

The screenshots of [Lumbolt](https://github.com/miri-lang/lumbolt) in `assets/img/lumbolt/` show its artwork. [All rights to it are reserved](https://github.com/miri-lang/lumbolt/blob/main/LICENSES/LicenseRef-Lumbolt-Art.txt).
