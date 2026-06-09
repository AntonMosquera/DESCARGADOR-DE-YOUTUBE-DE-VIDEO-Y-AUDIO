
import requests
from bs4 import BeautifulSoup
import urllib

def descargar_video(url, nombre_archivo):
    response = requests.get(url, stream=True)
    with open(nombre_archivo, 'wb') as archivo:
        for chunk in response.iter_content(chunk_size=1024):
            if chunk:
                archivo.write(chunk)

def obtener_enlaces_videos(url):
    response = requests.get(url)
    if response.status_code == 200:
        html = response.text
        soup = BeautifulSoup(html, 'html.parser')
        
        # Modifica esta parte según la estructura específica de la página
        enlaces_videos = [video['src'] for video in soup.find_all(['video', 'iframe'])]

        return enlaces_videos

    else:
        print('Error al realizar la solicitud HTTP')

# URL de la página web que deseas analizar
url_pagina = 'https://www.aprendejavascript.dev/clase/introduccion/tipos-de-datos'

# Obtener enlaces de videos
enlaces_videos = obtener_enlaces_videos(url_pagina)

# Descargar cada video
for i, enlace_video in enumerate(enlaces_videos, start=1):
    nombre_archivo = f'video_{i}.mp4'
    descargar_video(enlace_video, nombre_archivo)
    print(f'Video {i} descargado como {nombre_archivo}')

