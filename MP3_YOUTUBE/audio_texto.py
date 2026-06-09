import os
import math
import speech_recognition as sr
import shutil

def audio_text(audio_file, path=os.getcwd()):
    if path != os.getcwd():
        # Mover el archivo WAV a la carpeta especificada
        if not os.path.exists(path):
            os.makedirs(path)
        os.rename(audio_file, os.path.join(path, audio_file)) 

    r = sr.Recognizer()

    with sr.AudioFile(audio_file) as source:
        audio = r.listen(source)

        try:
            text = r.recognize_google(audio, language='es-ES')
            return text
        except:
            return 'The audio could not be converted to text'

# Formatear txt para que sea más legible y no tenga mas de 119 caracteres por línea salvo que sea una palabra
def formatear_texto(archivo_entrada, archivo_salida):
    with open(archivo_entrada, "r") as entrada:
        contenido = entrada.read()

    lineas = contenido.splitlines()
    texto_formateado = []

    for linea in lineas:
        palabras = linea.split()
        linea_formateada = ""
        caracteres_en_linea = 0

        for palabra in palabras:
            if len(linea_formateada) + len(palabra) + 1 <= 119:
                if linea_formateada:
                    linea_formateada += " " + palabra
                else:
                    linea_formateada += palabra
                caracteres_en_linea += len(palabra) + 1
            else:
                texto_formateado.append(linea_formateada)
                linea_formateada = palabra
                caracteres_en_linea = len(palabra)

        if linea_formateada:
            texto_formateado.append(linea_formateada)

    with open(archivo_salida, "w") as salida:
        salida.write("\n".join(texto_formateado))


if __name__ == "__main__":
    url = "https://www.youtube.com/watch?v=QC9_8nRNNHA&list=PLU8oAlHdN5BnX63lyAeV0LzLnpGudgRrK"
    nombre = descargar_video(url, "videos")
    archivo_mp4 = nombre + ".mp4"
    archivo_wav = nombre + ".wav"
    ruta_archivo_mp4 = "videos/" + archivo_mp4

    mp4_a_wav(ruta_archivo_mp4, archivo_wav, "wav")
    ruta_archivo_wav = "wav/"+ nombre + ".wav"

    # Cortar el audio en segmentos de 60 segundos hasta que se haya acabado todo el audio
    duracion = duracion_wav(ruta_archivo_wav)

    if duracion % 60 != 0:
        minutos = math.ceil(duracion / 60)
    else:
        minutos = int(duracion / 60)

    for i in range(0, minutos * 60, 60):
        print("Corte de audio número", int(i/60))
        inicio = float(i)
        fin = float(i+60)

        cortar_audio(ruta_archivo_wav, inicio, fin, f"audio_file{int(i/60)}.wav", "wab_borrar")
        print("¡Audio cortado exitosamente!")

    for i in range(0, minutos):
        text = convertir_audio_a_texto(f'wab_borrar/audio_file{i}.wav')
        if not os.path.exists('texto_video'):
            os.makedirs('texto_video')

        with open(f'texto_video/{nombre}.txt', 'a') as file:
            file.write(text)
        print(f"¡Audio {i} convertido a texto exitosamente!")

    # Eliminar la carpeta con los archivos de audio cortados
    try:
        shutil.rmtree("wab_borrar")
        print("Carpeta eliminada correctamente.")
    except OSError as e:
        print(f"No se pudo eliminar la carpeta: {e}")
    archivo_entrada = f'texto_video/{nombre}.txt'
    archivo_salida = f'texto_video/{nombre}1.txt'

    formatear_texto(archivo_entrada, archivo_salida)