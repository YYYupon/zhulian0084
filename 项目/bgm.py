import requests

url = "https://wsaudio2bssdlbig.kugou.com/202508281314/393c12467daf191b1d14b462084d06cf/bss/extname/wsaudio/275ba8ae094268b1cd0d9b30e7c4b850.mp3"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
}
resp = requests.get(url, headers=headers)

with open("伴奏.mp3", "wb") as f:
    f.write(resp.content)

print("下载完成！")
