import os
from youtube_mp4 import *
from mp4_a_wav import *
from audio_texto import *

import math
import shutil


def video_main(url_video, folder="videos", text_folder="text_video", wav_folder="wav"):
    if not os.path.exists(folder):
        os.makedirs(folder)
    if not os.path.exists(text_folder):
        os.makedirs(text_folder)
    if not os.path.exists(wav_folder):
        os.makedirs(wav_folder)
    if not os.path.exists("delete_wav"):
        os.makedirs("delete_wav")
    if not os.path.exists(f'{text_folder}/text_org'):
        os.makedirs(f'{text_folder}/text_org')
    if not os.path.exists(f'{text_folder}/text_ok'):
        os.makedirs(f'{text_folder}/text_ok')

    name = download_video(url_video, folder)
    print(f"Video downloaded {name}")
    file_mp4 = name
    print(type(name))
    file_wav = name + ".wav"
    path_mp4_file = f"{folder}/{file_mp4}.mp4"
    print(path_mp4_file)
    print(file_wav)
    print(wav_folder)
    mp4_a_wav(path_mp4_file, file_wav, wav_folder)
    path_wav_file = f"{wav_folder}/{file_wav}"

    print(path_wav_file)
    duration = wav_duration(f"{wav_folder}/{file_wav}")
    if duration % 60 != 0:
        minutes = math.ceil(duration / 60)
    else:
        minutes = int(duration / 60)
    
    for i in range(0, minutes * 60, 60):
        print("Cut audio number ", int(i/60))
        start = float(i)
        end = float(i+60)
        cut_audio(f"{wav_folder}/{file_wav}", start, end, f"audio_file{int(i/60)}.wav", "delete_wav")
        print("Audio cut successfully!")

    for i in range(0, minutes):
        text = audio_text(f'delete_wav/audio_file{i}.wav')
        with open(f'{text_folder}/text_org/{name}.txt', 'a') as file:
            file.write(text)
        
        print(f"Audio {i} converted to text successfully!")

    shutil.rmtree("delete_wav")

    input_file = f'{text_folder}/text_org/{name}.txt'
    output_file = f'{text_folder}/text_ok/{name}.txt'
    formatear_texto(input_file, output_file)




if __name__ == "__main__":
    carpeta_destino = "videos"
    if not os.path.exists(carpeta_destino):
        os.makedirs(carpeta_destino)

    action = input("¿Desea descargar una lista de reproducción de YouTube? (s/n): ")
    while action.lower() != "s" and action.lower() != "n":
        action = input("Por favor, introduzca 's' o 'n': ")

    if action.lower() == "n":
        url_video = str(input("Introduce la URL del video de YouTube: "))
        # https://youtu.be/QC9_8nRNNHA?si=bfHce2Wg0_LRmLl7
        video_main(url_video)
    
    else:
        url_playlist = input("Introduce la URL de la lista de reproducción de YouTube: ")
        title, urls = get_playlist_urls(url_playlist)
        for i in urls[7::]:
            video_main(i, f"videos/{title}", f"text_video/{title}", f"wav/{title}")


        #nombre_lista, nombre_video = descargar_lista_de_reproduccion(url_playlist, carpeta_destino)

    
        #urls_videos, nombre_lista = obtener_urls_lista_reproduccion(url_playlist)


    