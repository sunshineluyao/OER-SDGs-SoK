"""Create the cover frame and animated GitHub preview from the rendered film."""
from pathlib import Path
import subprocess
base=Path(__file__).resolve().parents[1]
movie=base/'space/media/oer-film.mp4'
ff=['ffmpeg','-loglevel','error','-y']
subprocess.run(ff+['-ss','2.1','-i',str(movie),'-frames:v','1','-q:v','2',str(movie.with_name('film-poster.jpg'))],check=True)
graph='[0:v]fps=4,scale=460:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=80:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4'
subprocess.run(ff+['-i',str(movie),'-filter_complex',graph,'-loop','0',str(base/'docs/film-preview.gif')],check=True)
