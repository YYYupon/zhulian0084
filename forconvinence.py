import requests
from lxml import etree

url = 'https://lol.qq.com/guides/hero.shtml?ADTAG=cooperation.glzx.web'
#伪装
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'}
resp = requests.get(url, headers=headers)

# 自动检测编码或手动设置正确的编码
resp.encoding = resp.apparent_encoding  # 自动检测编码
# 或者手动指定编码（根据网页实际情况选择）
# resp.encoding = 'utf-8'
# resp.encoding = 'gbk'

e = etree.HTML(resp.text)

hero_name = e.xpath('//div//a//span[@class="hero-name"]')
print(hero_name)
