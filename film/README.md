# Render the 30-second film

Install Node.js 22 or 24, Python 3, FFmpeg and a compatible Chromium on a CPU machine. Install Liberation Sans and Liberation Serif for matching typography. Run the following from film/.

```sh
npm ci
npm run render
```

The Wanim scene builder creates the globe curves, spatial grid and solar outline in geometry.json. Remotion composes 720 frames at 24 fps. The renderer encodes H.264 at 1280 by 720; score.py synthesizes the original 30-second accompaniment and FFmpeg muxes it as AAC. The output is ../space/media/oer-film.mp4. Set OER_CHROMIUM to a working Chromium executable if the renderer cannot locate one. Limit parallel browser tasks with OER_RENDER_WORKERS (default 3). A three-worker CPU render uses no GPU.

To recreate the thumbnail and the GitHub preview from the repository root, run `python scripts/film_previews.py`. The English captions and visual transcript are included in the Space. The five shots correspond to the timing gap, historical periods, component rights, three axes of the taxonomy and prospective tests.

The original scripts are MIT-licensed. Wanim and React publish MIT terms. Remotion has its [own license](https://www.remotion.dev/docs/license) and [eligibility conditions](https://www.remotion.dev/license). The redistribution contains the locked package manifest and original composition, with dependencies installed from their upstream packages. No third-party film, music or recordings were copied.
