# Camera-aware drone following with MPC

Website mirror for **ME C231A · UC Berkeley · Group 20**.

Dhruv Bisla · Yucheng Yang · Yankang Liu

The controller, experiments, and development history live in the [team repository](https://github.com/DhruvBisla/drone-vehicle-following/tree/yucheng). This repository holds only the public project page and selected visualizations; it adds no new experimental results.

The page is prepared for `YuC-0423/drone-vehicle-following-site`. **Deployment is not yet verified.** The paper and presentation links remain unavailable until their deliverables are published.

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

For GitHub Pages, select **Settings → Pages → Deploy from a branch → main → /(root)**. Verify the deployment and live URL before sharing it as published. This static HTML/CSS/JavaScript site needs no build step or backend.
