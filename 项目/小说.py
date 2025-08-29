#导入库
import requests
from seaborn.external.docscrape import header
from lxml import etree
url = 'https://www.577ff.cfd/book/58732/1.html'
#伪装自己
end_url = "https://www.577ff.cfd/book/58732/"
while True:


    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0'}
    #发送请求
    resp = requests.get(url,headers = headers)
    resp.encodings = 'utf-8'
    # print(resp.text)
    #准备提取
    e = etree.HTML(resp.text)
    #开始提取
    info = [text.strip().replace('\u3000\u3000', '').replace('\r\n', '').replace('\t', '').replace('，', '\n') for text in e.xpath('//*[@id="chaptercontent"]/text()') if text.strip()]

    title = e.xpath('//h1[@class="wap_none"]/text()')[0]
    print(info)
    print(title)
    #保存
    with open('修仙传.txt','a',encoding='utf-8')  as f:
        f.write(title+'\n\n'+'\n'.join(info)+'\n\n')

    next_page = e.xpath("//a[@class='Readpage_down js_page_down']/@href")

    url = "https://www.577ff.cfd" + next_page[0]


    if url == end_url:
        break