from pydub import AudioSegment
import os
import wave

def duracion_wav(ruta_archivo):
    with wave.open(ruta_archivo, "rb") as archivo_wav:
        # Obtener la duración del archivo WAV en segundos
        duracion = archivo_wav.getnframes() / archivo_wav.getframerate()
        return duracion
    
def cortar_audio(archivo_entrada, inicio, fin, archivo_salida, path=os.getcwd()):
    # Cargar el archivo de audio
    audio = AudioSegment.from_wav(archivo_entrada)
    
    # Cortar el audio
    audio_cortado = audio[int(inicio * 1000):int(fin * 1000)]
    
    # Guardar el audio cortado en un nuevo archivo
    audio_cortado.export(archivo_salida, format="wav")

    if path != os.getcwd():
        # Mover el archivo WAV a la carpeta especificada
        if not os.path.exists(path):
            os.makedirs(path)
        os.rename(archivo_salida, os.path.join(path, archivo_salida))

if __name__ == "__main__":
        # Crear un directorio para guardar los archivos de audio cortados
    if not os.path.exists("texto_video1"):
        os.makedirs("texto_video1")
    else:
        for file in os.listdir("texto_video1"):
            os.remove(os.path.join("texto_video1", file))

    # Cortar el audio en segmentos de 60 segundos hasta que se haya acabado todo el audio

    minutos = 2
    for i in range(0, minutos * 120, 120):
        print("Corte de audio número", int(i/120))
        inicio = float(i)
        fin = float(i+120)

        cortar_audio("archivo_audio.wav", inicio, fin, f"texto_video/archivo_audio{int(i/60)}.wav")
        print("¡Audio cortado exitosamente!")

