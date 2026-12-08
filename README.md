# Smarter Monte Carlo Sampling

A standalone recruiting site for Fred Hickernell and Yuhan Ding’s 2027 Illinois Tech Summer Undergraduate Research Experience project. [View the site](https://fjhickernell.github.io/sure-2027/).

## Edit the draft

| Material | Source |
| --- | --- |
| Student-facing project page | [index.qmd](index.qmd) |
| Title, advisers and short description for submission | [project-description.txt](project-description.txt) |
| Four-slide presentation | [Beamer source](slides/sure-2027.tex) and [PDF](slides/sure-2027.pdf) |
| Timed recording script | [Narration](video/narration.md) |
| Video and captions | [MP4](video/smarter-sampling.mp4) and [English captions](video/captions.vtt) |

The introduction currently uses a computer-generated guide voice. To record a personal version, present the four slides while reading the timed script. Replace the MP4 and English captions together, and update the transcript and voice credit on the site.

Run `quarto preview` from the repository root while editing. Run `quarto render` to build the site in `_site/`. Pushing to `main` rebuilds and publishes it on GitHub Pages.

## Rebuild the slides and guide recording

From `slides/`, run `latexmk -pdf sure-2027.tex`. The comparison figure is shared with the website. To regenerate it with NumPy, SciPy, and Matplotlib, run `python3 scripts/sampling.py` from the repository root.

To rebuild the guide recording on macOS, install Poppler and FFmpeg, then run the following from the repository root. A fresh temporary directory holds the slide frames.

```sh
frames_dir=$(mktemp -d)
pdftoppm -scale-to-x 1280 -scale-to-y 720 -png slides/sure-2027.pdf "$frames_dir/frame"
python3 scripts/render_video.py video/narration.md "$frames_dir" video
cp "$frames_dir/frame-1.png" assets/video-poster.png
quarto render
```

Each timing heading in the script sets the interval for one slide. Each line of narration produces one caption cue.
