import requests
import os
import time
from bs4 import BeautifulSoup
import re
def download_novel_chapters(item_ids, cookie,path,item_ids_list):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.93 Safari/537.36",
        "Cookie": cookie
    }
    save_directory = f'{path}/novels_html'

    item_ids_list = item_ids_list[::-1]
    # 反转章节ID列表，以便从第一个章节开始下载
    for i in range(len(item_ids_list)):
        item_ids_list[i] = item_ids_list[i].strip('"')
    # 遍历章节ID列表，下载每个章节
    for i, item_id in enumerate(item_ids, start=1):
        item_id = int(item_id.strip('"'))
        url = f'https://fanqienovel.com/reader/{item_id}'
        response = requests.get(url, headers=headers)
        # 检查请求是否成功
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            title = soup.title.string
            print(f"成功请求URL: {title[title.find('第'):-13]}")

            with open(f'{save_directory}/{item_ids_list.index(str(item_id))+1}.htm', 'w', encoding='utf-8') as f:
                f.write(response.text)
        else:
            print(f"请求URL失败: {url}, 状态码: {response.status_code}")
def extract_canonical_id(html_content):
    pattern = r'<link rel="canonical" href="https://fanqienovel.com/reader/(\d+)"\s*/>'
    match = re.search(pattern, html_content)
    canonical_id = match.group(1) if match else None
    return canonical_id




def update_novel_chapters(item_ids, cookie, path):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.93 Safari/537.36",
        "Cookie": cookie
    }
    save_directory = f'{path}/novels_html'
    # 确保保存目录存在
    if not os.path.exists(save_directory):
        os.makedirs(save_directory)

    start_time = time.time()

    # 反转章节ID列表，以便从第一个章节开始下载
    item_ids = [item_id.replace("'", "").replace('"', '') for item_id in item_ids]
    item_ids.reverse()
    item_ids_list = sorted([f for f in os.listdir(save_directory) if re.match(r'^\d+', f)], key=lambda x: int(x.split('.')[0]))
    item_ids_update_list = []
    for i in item_ids_list:
        with open(f'{save_directory}/{i}', 'r', encoding='utf-8') as f:
            item_ids_update_list.append(extract_canonical_id(f.read()))
    item_ids_update = list(set(item_ids)-set(item_ids_update_list))

    # 遍历需要更新的章节ID列表，下载每个章节
    for i in item_ids_update:
        url = f'https://fanqienovel.com/reader/{i}'
        response = requests.get(url, headers=headers)

        # 检查请求是否成功
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            title = soup.title.string
            title = title[title.find('章') + 1: -13]
            title = f'第{item_ids.index(i)}章{title}'
            print(f"成功请求URL: {title}")
            with open(f'{save_directory}/{item_ids.index(i)+1}.htm', 'w', encoding='utf-8') as f:
                f.write(response.text)
        else:
            print(f"请求URL失败: {url}, 状态码: {response.status_code}")

    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f'下载完成，总耗时: {int(elapsed_time)}s')


def get_user_identifier(novel_titles):
    while True:
        try:
            user_identifier_update = int(input('请输入对应的序号：'))
            if 0 <= user_identifier_update < len(novel_titles):
                return novel_titles[user_identifier_update]
            else:
                print('无效的序号，请重新输入。')
        except ValueError:
            print('请输入一个有效的索引。')
