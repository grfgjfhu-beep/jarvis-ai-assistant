"""Loop a music file into a long sleep video using ffmpeg (if installed)."""
import shutil
import subprocess
from pathlib import Path


def ffmpeg_available():
    return shutil.which("ffmpeg") is not None


def build_loop_command(input_file, hours, output_file, image_file=None):
    """Return the ffmpeg command list (does not run it)."""
    seconds = int(float(hours) * 3600)
    cmd = ["ffmpeg", "-y", "-stream_loop", "-1", "-i", str(input_file)]
    if image_file:
        cmd += ["-loop", "1", "-i", str(image_file),
                "-map", "1:v", "-map", "0:a",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "1"]
    else:
        cmd += ["-f", "lavfi", "-i", "color=c=black:s=1920x1080:r=1",
                "-map", "1:v", "-map", "0:a",
                "-c:v", "libx264", "-pix_fmt", "yuv420p"]
    cmd += ["-c:a", "aac", "-b:a", "192k", "-t", str(seconds),
            "-shortest", str(output_file)]
    return cmd


def loop_music(input_file, hours, output_file=None, image_file=None):
    if not ffmpeg_available():
        return ("ffmpeg is not installed. Install it from https://ffmpeg.org/download.html "
                "then try again.")
    input_path = Path(input_file)
    if not input_path.exists():
        return f"File not found: {input_file}"
    output = output_file or f"output_{int(float(hours))}h.mp4"
    cmd = build_loop_command(input_path, hours, output, image_file)
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        return "ffmpeg failed:\n" + result.stderr[-500:]
    return f"Done: {output} ({hours} hours)"
