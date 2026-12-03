# Ring removal (small object erase on a moving hand)

Used for the Amazon Ergo EN take (a ring on the right hand). Works on the 720x1280 alpha webm from HeyGen.

1. Decode to `frames.mkv` (png, rgba) and `gray.npy` (grayscale stack) in a scratch folder.
2. `track.py '[{"f":550,"p":[490,1015],"from":480,"to":800}]' trk.json`: seed a point on the ring at one frame and
   track it both ways with pyramidal Lucas-Kanade (forward/backward check). Add one seed per window where it is visible.
3. `viz.py trk.json check.jpg 6`: contact sheet with the tracked point circled; drop frames where it slips.
4. `apply.py`: per tracked frame, segment pixels that differ from the surrounding skin inside radius R,
   inpaint (Telea), feather and re-encode with alpha. Paths and the per-window radius are set at the top.

The track for the Ergo EN take is in `jobs/2026-12-03_amazon-ergo-en/ring_track.json`.
