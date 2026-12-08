# Camera-aware drone following with MPC

Website mirror for **ME C231A · UC Berkeley · Group 20**.

Dhruv Bisla · Yucheng Yang · Yankang Liu

The controller, experiments, and development history live in the [team repository](https://github.com/DhruvBisla/drone-vehicle-following/tree/yucheng). This repository holds only the public project page and selected visualizations; it adds no new experimental results.

**[Open the project website](https://yuc-0423.github.io/drone-vehicle-following-site/)**

The page presents the overview, method, and recorded results in a concise paper-style layout, with an interactive 3D replay. Desktop/mobile layout, playback, camera projection, and result filters have been checked in the browser.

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

The refresh script copies an explicit public-file allowlist from `final_project/docs/`, retaining this README and script. `SOURCE.json` records source revisions and asset hashes; the result JSON retains experiment provenance. The 3D figure renders archived MuJoCo poses and predictions with Three.js; its camera matches the numerical FOV. Playback does not execute physics or MPC. Three.js and its MIT license are vendored; the static animation remains a fallback.

GitHub Pages publishes **main → /(root)**. Update the local mirror, review and commit its changes, then push `main` to this repository; check the resulting Pages deployment. This static HTML/CSS/JavaScript site needs no build step or backend. The team repository remains the source of controller code and experimental results.
