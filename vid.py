from yt_dlp import YoutubeDL
def downloadvid(url,format, res):
    ydl_opts = {
        'format': f'bv*[ext={format}][height<={res}]+ba[ext=m4a]/b[ext=m4a]',
        # "outtmpl": '/',
        'postprocessors': [{'key': 'FFmpegVideoConvertor', 'preferedformat': f'{format}'}],
    }
    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
if __name__ == "__main__":
    downloadvid('https://www.youtube.com/watch?v=...', 'mp4', '480')
