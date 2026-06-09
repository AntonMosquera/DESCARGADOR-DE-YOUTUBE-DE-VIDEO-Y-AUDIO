import subprocess
from pathlib import Path

def mp4_a_mp3_ffmpeg(input_path):
    input_path = Path(input_path)
    output_path = input_path.with_suffix(".mp3")

    # -vn = sin video; libmp3lame = mp3; -b:a = bitrate; -ar = frecuencia de muestreo
    cmd = [
        "ffmpeg",
        "-y",
        "-i", str(input_path),
        "-vn",
        "-acodec", "libmp3lame",
        "-b:a", "192k",
        "-ar", "44100",
        str(output_path),
    ]
    subprocess.run(cmd, check=True)
    print(f"Conversión completada ✅ -> {output_path}")

if __name__ == "__main__":
    mp4_a_mp3_ffmpeg("./macedonia-scopieMúsica Clásica para Estudiar y Concentrarse y Memorizar 📚 Música para Trabajar y Concentrarse Piano.mp4")
