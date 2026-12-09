# Smarter Monte Carlo Sampling

Sou-Cheng Choi, Yuhan Ding, and Fred J. Hickernell’s SURE 2027 project at Illinois Tech. [Recruiting website](https://fjhickernell.github.io/sure-2027/).

Open the [VS Code workspace](SURE-2027.code-workspace) to edit all materials. On a fresh clone, run `git submodule update --init --recursive` to install the pinned HickernellAcademicLib. The site uses its shared website settings and CSS. The Reveal.js presentation uses its research slide settings, Sass theme, campus title artwork, and mathematics support.

| Material | Source |
| --- | --- |
| Student-facing project page | [index.qmd](index.qmd) |
| Title, project team, and description for submission | [project-description.txt](project-description.txt) |
| Five-slide presentation | [Quarto source](slides/sure-2027.qmd) and [PDF](slides/sure-2027.pdf) |
| Personal recording | [60-word recording card](video/recording-card.md) |
| Guide video transcript | [Timed narration](video/narration.md) |
| Captioned video | [MP4](video/smarter-sampling.mp4) and [English captions](video/captions.vtt) |

## Edit and preview

From the repository root on Fred’s Macs, run `quarto-slides-live sure-2027` (or `qsl all`) to preview the deck and see edits as you save. The source is `slides/sure-2027.qmd`. Run `quarto preview` for the recruiting page. The source for the sampling figure is [scripts/sampling.py](scripts/sampling.py). It uses the same six-dimensional grid, IID, and scrambled Sobol′ designs as [the November 16 seminar](https://fjhickernell.github.io/StrategicSamplingColloquium/). Use regular-weight panel titles, serif italic axis variables, and decimal midpoint labels (0.5). On the application slide, each image links to its source.

## Publish and record

GitHub Pages builds both the site and HTML slides when changes reach `main`. A local production build follows the same steps:

```sh
quarto render
quarto render slides
mkdir -p _site/slides
cp slides/_site/sure-2027.html _site/slides/
```

To refresh the PDF after editing the deck, open the rendered slides in Chrome with `?print-pdf` appended to the URL. Print with background graphics enabled, browser headers and footers off, and save as `slides/sure-2027.pdf`.

The SURE 2027 submission includes the bridge-simulation project description, the five-slide PDF, and Fred’s recorded introduction (2 minutes 9 seconds). The recruiting website hosts the captioned 90-second guide with computer-generated narration.

For a new take, use the [recording card](video/recording-card.md) or press **S** in the HTML deck to open the same five cues in Presenter View. Share the audience window for the recording. When replacing the website video, update the MP4, captions, transcript, and voice credit together.

To regenerate the guide recording on macOS with Poppler and FFmpeg, run these commands from the repository root after exporting the PDF:

```sh
frames_dir=$(mktemp -d)
pdftoppm -scale-to-x 1280 -scale-to-y 720 -png slides/sure-2027.pdf "$frames_dir/frame"
python3 scripts/render_video.py video/narration.md "$frames_dir" video
cp "$frames_dir/frame-1.png" assets/video-poster.png
```
