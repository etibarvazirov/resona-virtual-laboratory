# RESONA 05 — Virtual Laboratory

## Run locally
Python 3.11 recommended.
```
python -m venv .venv
```
Windows: `.venv\Scripts\activate`; Linux/macOS: `source .venv/bin/activate`.
```
pip install -r requirements.txt
streamlit run app.py
```
## Streamlit Community Cloud
Extract the ZIP. Upload app.py, physics.py, requirements.txt and the data directory to the root of a GitHub repository. On https://share.streamlit.io/ create an app, select the repository and branch, and set the entrypoint to app.py. No secrets or GPU required.

## Scientific boundaries
Live simulation uses the 03C modal plate equations, with independent seeded measurement drift. Live detection uses a simple centered residual and 95th percentile of 20 simulated healthy repeats, not the original ExtraTrees model (trained weights were not exported). The live selector variants are demonstration implementations; archived benchmark metrics are unchanged. Blind challenge hides the randomly sampled state until reveal; it is not a secure adversarial environment. All spectra are computed in memory, but only selected current bins enter the decision. Real replay uses exported 04B/04C/04D results, not live acquisition. Frequency-bin savings do not imply acquisition-time savings. One building and three damaged recordings limit inference. Some scientific labels remain in English in all languages. Before public redistribution, verify source dataset licensing and attribution requirements; dataset links are in Evidence. No raw external dataset is included.

## Checks
Python syntax and physics/selector smoke tests passed. Streamlit was not installed in the build environment, so browser execution and cloud deployment remain untested.
