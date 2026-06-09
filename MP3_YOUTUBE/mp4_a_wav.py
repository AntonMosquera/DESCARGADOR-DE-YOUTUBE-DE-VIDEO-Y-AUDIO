from moviepy.editor import VideoFileClip
import os
from pydub import AudioSegment
import wave

def mp4_a_wav(mp4_file, wav_file, path='.'):
    try:
        # Charge the video file
        video_clip = VideoFileClip(mp4_file)

        # Extract the audio from the video
        audio_clip = video_clip.audio

        # Save the audio to a WAV file
        audio_clip.write_audiofile(wav_file, codec='pcm_s16le')

        # Close the video and audio clips
        if path != '.':
            # Move the WAV file to the specified folder
            if not os.path.exists(path):
                os.makedirs(path)
            os.rename(wav_file, os.path.join(path, wav_file))

        print("¡Conversion completed successfully!")
        
    except Exception as e:
        print("Error ocurred: ", e)

def wav_duration(path_file):
    with wave.open(path_file, "rb") as wav_file:
        # Obtener la duración del archivo WAV en segundos
        duration = wav_file.getnframes() / wav_file.getframerate()
        return duration
    
def cut_audio(start_file, start, end, end_file, path='.'):
    # Load the audio file
    audio = AudioSegment.from_wav(start_file)
    
    # Cut the audio
    audio_cuted = audio[int(start * 1000):int(end * 1000)]
    
    # Save the cut audio to a new file
    audio_cuted.export(end_file, format="wav")

    if path != os.getcwd():
        # Move the WAV file to the specified folder
        if not os.path.exists(path):
            os.makedirs(path)
        os.rename(end_file, os.path.join(path, end_file))

if __name__ == "__main__":
    # Name of the MP4 file
    mp4_file = "videos/Curso HTML 5. Presentación. Vídeo 1.mp4"
    # Name of the WAV file
    wav_file = "Curso HTML 5 Presentación Vídeo 1.wav"

    # Convert the MP4 file to a WAV file
    mp4_a_wav(mp4_file, wav_file, "wav")

    wab_file = "wav/Curso HTML 5 Presentación Vídeo 1.wav"

    # Create a directory to save the cut audio files
    if not os.path.exists("text_video1"):
        os.makedirs("text_video1")
    else:
        for file in os.listdir("text_video1"):
            os.remove(os.path.join("text_video1", file))

    # Cut the audio into 60-second segments until all the audio has been used up

    minutes = 2
    for i in range(0, minutes * 120, 120):
        print("Cuted number ", int(i/120))
        start = float(i)
        end = float(i+120)

        cut_audio(f"{wab_file}", start, end, f"text_video1/audio_file{int(i/60)}.wav")
        print("¡Audio cut successfully!")
