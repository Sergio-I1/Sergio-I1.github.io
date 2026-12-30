# Sergio-I1.github.io

Site root for app links.

- `.well-known/assetlinks.json` lets the Zone Hunt Android app open https://sergio-i1.github.io/zone-hhunt/ full-screen, without a browser bar.
- `.nojekyll` makes GitHub Pages serve the `.well-known` folder.
- The home page forwards to Zone Hunt.
- `channel-views/` shows views for every channel. A nightly task runs `update.py` to rebuild `data.json`.
