# Camera-aware drone following with MPC

Website mirror for **ME C231A · UC Berkeley · Group 20**.

Dhruv Bisla · Yucheng Yang · Yankang Liu

The controller, experiments, and development history live in the [team repository](https://github.com/DhruvBisla/drone-vehicle-following/tree/yucheng). This repository holds only the public project page and selected visualizations; it adds no new experimental results.

**[Open the project website](https://yuc-0423.github.io/drone-vehicle-following-site/)**

GitHub Pages deployment and live browser checks passed on December 8, 2026, including recorded-data loading, route/information filters, separation notices, and animation pause/play.

Working documents: [Overleaf draft](https://www.overleaf.com/project/6b187b8087bd32410a582982) · [Google Slides](https://docs.google.com/presentation/d/1VTTqR0EXazS3EvU7g2CmE3vwJXC13ULKCXXcRMNnNPQ/edit). The final paper PDF and presentation recording remain pending.

## Preview and refresh

```sh
python3 -m http.server 8000 --bind 127.0.0.1
# Open http://127.0.0.1:8000/
```

With the team checkout beside this folder as `../final_project`:

```sh
python3 scripts/refresh_site.py
python3 scripts/refresh_site.py --check
```

The refresh script copies an explicit public-file allowlist from `final_project/docs/`, retaining this README and script. `SOURCE.json` records source revisions and asset hashes; the result JSON retains experiment provenance. The preview is recorded simulated motion and geometric camera projection, not hardware footage or a rendered sensor image.

GitHub Pages publishes **main → /(root)**. Update the local mirror, review and commit its changes, then push `main` to this repository; check the resulting Pages deployment. This static HTML/CSS/JavaScript site needs no build step or backend. The team repository remains the source of controller code and experimental results.
