import yt_dlp

def download_video(url, path='.'):
    try:
        ydl_opts = {
            'format': 'best',
            'outtmpl': f'{path}/%(title)s.%(ext)s',
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(url, download=True)
            title = info_dict.get('title', None)
            return title
    
    except Exception as e:
        print("Error in the download: ", e)
        return None

def get_playlist_urls(playlist_url):
    ydl_opts = {
        'extract_flat': True,   # Extract only the video URLs
        'skip_download': True,  # No download the video
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info_dict = ydl.extract_info(playlist_url, download=False)
        title = info_dict.get('title', None)

        if 'entries' in info_dict:
            video_urls = [entry['url'] for entry in info_dict['entries']]
            return title, video_urls
        else:
            print("No videos found in the playlist.")
            return title, []

if __name__ == "__main__":
    video_url = "https://youtu.be/QC9_8nRNNHA?si=yPg-fZUi8G2puXip"
    download_video(video_url, "del")
    
    playlist_url = "https://youtube.com/playlist?list=PLU8oAlHdN5BnX63lyAeV0LzLnpGudgRrK&si=Mrfe9h6VvTyqY8kO"
    urls = get_playlist_urls(playlist_url)
    
    for url in urls:
        print(url)

"""import yt_dlp

def download_video(url, path='.'):
    try:
        ydl_opts = {
            'format': 'bestvideo+bestaudio/best',  # Descargar mejor video y audio
            'noplaylist': True,  # Solo descargar un video, no una playlist
            'outtmpl': f'{path}/%(title)s.%(ext)s',
            'merge_output_format': 'mp4',  # Fusiona en archivo .mp4 usando ffmpeg
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(url, download=True)
            title = info_dict.get('title', None)
            return title
    
    except Exception as e:
        print("Error en la descarga: ", e)
        return None

# Ejemplo de uso:
url = 'https://youtu.be/p7PAFstYoR8?si=ADvxGDj_1kvEtgYt'
download_video(url)



"""

