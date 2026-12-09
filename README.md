# Camera-aware drone following with MPC

Website mirror for **ME C231A · UC Berkeley · Group 20**.

Dhruv Bisla · Yucheng Yang · Yankang Liu

The controller, experiments, and development history live in the [team repository](https://github.com/DhruvBisla/drone-vehicle-following/tree/yucheng). This repository holds only the public project page and selected visualizations; it adds no new experimental results.

**[Open the project website](https://yuc-0423.github.io/drone-vehicle-following-site/)**

The page presents the method and audited simulation results in a concise paper-style layout. The [CV/CTRV delay demo](https://yuc-0423.github.io/drone-vehicle-following-site/delay-demo.html) compares two routes with a prescribed 200 ms execution delay, synchronized 3D and rigid-camera views, and requested/actual following bearing. All four recordings complete 18 seconds. The historical baseline replay and results remain available and are labeled separately.

Desktop/mobile layout, both demo routes, playback, seeking, terminal states, and camera projection were checked locally in the browser. The [single-file offline copy](assets/delay-demo/offline.html) embeds its modules and data; it was tested through HTTP, not separately through a file URL. These are recorded-pose replays, not live physics or hardware validation, and prescribed delay is not a real-time claim.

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

The refresh script copies an explicit public-file allowlist from `final_project/docs/`, retaining this README and script. `SOURCE.json` records source revisions and asset hashes. The delay demo's JSON separately records its four source archive, summary, decision, and audit hashes. Three.js and its MIT license are vendored; the original static animation remains a fallback for the historical replay.

GitHub Pages publishes **main → /(root)**. Update the local mirror, review and commit its changes, then push `main` to this repository; check the resulting Pages deployment. This static HTML/CSS/JavaScript site needs no build step or backend. The team repository remains the source of controller code and experimental results.
