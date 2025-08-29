# import requests
# from lxml import etree
#
# url = 'https://www.manhuagui.com/comic/991/8644.html#p=18'
# headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'}
#
# resp = requests.get(url, headers=headers)
#
# # e = etree.HTML(resp.text)
# # img_urls = e.xpath('//div[@id="mangaBox"]//img[@id="mangaFile"]/@src')
# # # //img[@id="mangaFile"]
# #
# # print(img_urls)
# if resp.status_code == 200:
#     with open('downloaded_image.webp', 'wb') as f:
#         f.write(resp.content)
#     print("图片已保存为 downloaded_image.webp")
# else:
#     print("下载失败，HTTP 状态码：", resp.status_code)



import os
import requests

# 图片链接示例
img_url = "https://eu.hamreus.com/ps1/g/gugaozhiren/03/seemh-010-34aab.png.webp?e=1755360000&m=91NxBzL5dsHGCdRvsVsWeA"

# 创建保存目录（如果不存在）
save_dir = "mangaimg"
os.makedirs(save_dir, exist_ok=True)

# 从 URL 中截取文件名（去除参数部分）
filename = img_url.split("/")[-1].split("?")[0]  # 'seemh-013-f31fb.png.webp'

# 拼接完整保存路径
file_path = os.path.join(save_dir, filename)

# 设置请求头，防止防盗链
headers = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://www.manhuagui.com/"
}

# 发送请求下载图片
resp = requests.get(img_url, headers=headers)
if resp.status_code == 200:
    with open(file_path, "wb") as f:
        f.write(resp.content)
    print(f"图片保存成功: {file_path}")
else:
    print(f"图片下载失败，状态码：{resp.status_code}")
