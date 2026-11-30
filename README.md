# Differentially Private Data Synthesis

Project page for research on differentially private data synthesis (tables, distributed and MPC settings, images, text, code, trajectories, time series, network traces) from the UVA DP Lab and collaborators: papers, code, and talk slides.

Site: https://dplab-uva.github.io/dp-synthesis/

Several of the tabular methods are being contributed to [DPSynth](https://github.com/google-parfait/dpsynth).

To add a talk, build the Slidev deck with `build-deck.sh <deck.md> <slug> <pdf>`; it writes `talks/<slug>/` with a relative base, so the site works at any URL. Papers and talks live in `papers.json`; edit it and run `python3 build.py` to regenerate `index.html`.
