# Upload the OER Atlas to Hugging Face

The package runs as a Static HTML Space. The 3D view, evidence records, icons, subtitles and video are included. The standard free hosting option is sufficient.

1. **Unzip the upload package.** Open the folder containing index.html, README.md, atlas-data.js, atlas.js, orbit.js, style.css and the media/, data/, icons/, figures/ and notices/ folders. From the GitHub repository, these files are inside space/.
2. **Create the Space.** Sign in at [Create a Space](https://huggingface.co/new-space). Under owner select **zlysunshine**, or select the organization that should own the public demo. Set the Space name to **oer-sdgs-sok**. The short description can be “Explore OER media, permissions and cross-border reuse in 3D.”
3. **Choose Static.** In the SDK row, select the **Static** card on the left of the Gradio card shown in the supplied screenshot. Choose a blank static template if offered. Set the license to **MIT** for the application code and select the desired visibility. The included credit notices describe all other components. Click **Create Space**.
4. **Upload the contents.** Open **Files** or **Files and versions**, then **Add file → Upload files**. Drag the extracted files and folders with their relative paths intact. The root must show both README.md and index.html. Replace the generated template README with the supplied one so the metadata declares the static SDK and entry file. Enter a commit message and choose **Commit changes**.
5. **Open the App tab.** When hosting finishes, open **App**, rotate the 3D illustration and select **Datasets and databases**, **Natural and health sciences**, and **Mainland China**. The practice panel should link Scientific Data and ScienceDB. In **IGHE connections**, select metacognition to see the two DOI records. In **Research film**, play the full 30 seconds and turn on English captions.
6. **Share the verified page.** For the owner and name above, the expected address is https://huggingface.co/spaces/zlysunshine/oer-sdgs-sok. Copy the address from your live Space. In the repository you can replace the upload-guide link with that verified public Space.

### Upload with a terminal

The Hugging Face command-line tool preserves asset folders. After creating the Space, install the official CLI and authenticate locally with an account allowed to update it. In the extracted folder, run the following. Keep tokens on your computer.

```sh
python -m pip install -U huggingface_hub
hf auth login
hf upload zlysunshine/oer-sdgs-sok . . --repo-type space
```

### Check locally or resolve an upload issue

Run `python -m http.server 8000` inside the extracted folder and open http://localhost:8000. A white page generally means the HTML or JavaScript path is missing. If the app shows a Gradio build prompt, replace the root README with the packaged file and check that its YAML says `sdk: static` and `app_file: index.html`. If the film cannot play, verify that media/oer-film.mp4, media/film-poster.jpg and media/oer-film.vtt appear under the same names in Files.

[Static HTML Spaces](https://huggingface.co/docs/hub/spaces-sdks-static) · [Space configuration reference](https://huggingface.co/docs/hub/spaces-config-reference) · [Upload files](https://huggingface.co/docs/hub/upload).
