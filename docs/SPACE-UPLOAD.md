# Upload the OER Atlas to Hugging Face

The package runs as a Static HTML Space. The 3D view, evidence records, icons, subtitles and video are included. The demo runs in the browser and uses the standard free hosting option.

## Update the live Space from GitHub

The [public OER Atlas](https://huggingface.co/spaces/zlysunshine/oer-sdgs-sok) publishes from the [space/ directory](../space/) on the GitHub `main` branch.

1. **Edit the source.** Commit changes to `space/` on `main`, or merge a pull request that changes those files.
2. **Check the deployment.** Open the [Space deployment workflow](https://github.com/sunshineluyao/OER-SDGs-SoK/actions/workflows/sync-space.yml). A successful run publishes the new and updated files. To republish the current version, select **Run workflow** and choose `main`.
3. **Verify the update.** Open the live Atlas, try the changed feature, and check that the published files appear in the Space's [version history](https://huggingface.co/spaces/zlysunshine/oer-sdgs-sok/commits/main).

The workflow uses the GitHub Actions secret `HF_TOKEN_OER`. If a run reports `403 Forbidden`, check that the token can write to this Space. If you replace the token, update the [GitHub secret](https://github.com/sunshineluyao/OER-SDGs-SoK/settings/secrets/actions) and rerun the failed job.

## Create a separate copy

1. **Unzip the upload package.** Open the folder containing index.html, README.md, atlas-data.js, atlas.js, orbit.js, style.css and the media/, data/, icons/, figures/ and notices/ folders. From the GitHub repository, these files are inside space/.
2. **Create the Space.** Sign in at [Create a Space](https://huggingface.co/new-space). Choose your account or organization as the owner and an available Space name, such as `oer-sdgs-sok`. The short description can be “Explore OER media, permissions and cross-border reuse in 3D.”
3. **Choose Static.** In the SDK row, select `Static`. Choose a blank static template if offered. Set the license to `MIT` for the application code and select the desired visibility. The included credit notices describe all other components. Click `Create Space`.
4. **Upload the contents.** Open `Files` or `Files and versions`, then `Add file → Upload files`. Drag the extracted files and folders with their relative paths intact. The root must show both README.md and index.html. Replace the generated template README with the supplied one so the metadata declares the static SDK and entry file. Enter a commit message and choose `Commit changes`.
5. **Open the App tab.** When hosting finishes, open `App`, rotate the 3D illustration and select `Datasets and databases`, `Natural and health sciences`, and `Mainland China`. The practice panel should link Scientific Data and ScienceDB. In `IGHE connections`, select metacognition to see the two DOI records. In `Research film`, play the full 30 seconds and turn on English captions.
6. **Share the verified page.** Copy the address from the App tab of the Space you created and use that address when sharing your copy.

### Upload with a terminal

The Hugging Face command-line tool preserves asset folders. After creating the Space, install the official CLI and authenticate locally with an account allowed to update it. In the extracted folder, run the following commands. Replace `YOUR_ACCOUNT/YOUR_SPACE` with the owner and name of your copy.

```sh
python -m pip install -U huggingface_hub
hf auth login
hf upload YOUR_ACCOUNT/YOUR_SPACE . . --repo-type space
```

### Check locally or resolve an upload issue

Run `python -m http.server 8000` inside the extracted folder and open http://localhost:8000. A white page generally means the HTML or JavaScript path is missing. If the app shows a Gradio build prompt, replace the root README with the packaged file and check that its YAML says `sdk: static` and `app_file: index.html`. If the film cannot play, verify that media/oer-film.mp4, media/film-poster.jpg and media/oer-film.vtt appear under the same names in Files.

[Static HTML Spaces](https://huggingface.co/docs/hub/spaces-sdks-static) · [Space configuration reference](https://huggingface.co/docs/hub/spaces-config-reference) · [Upload files](https://huggingface.co/docs/hub/upload).

### Check the story, map and film

Open the graphical abstract and select **History**, **Permissions** and **Learning** to trace the three questions. In **World map**, choose **Datasets and databases** and **Asia**. The marker and accessible place list both lead to ScienceDB. The city locates a documented example and the source link explains the practice. Select **Software and notebooks** to see NeurIPS among the international venues. In **Research film**, select a chapter, turn on English captions and confirm that the complete film lasts 30 seconds. The bundled outline and place list remain available when street tiles cannot load.
