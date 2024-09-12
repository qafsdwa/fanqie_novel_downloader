import threading
from tqdm import tqdm
import requests
import os
import time
import re
from time import sleep
from random import uniform


def download_novel_chapters(item_ids, cookie, path, item_ids_list, progress_bar, lock):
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
        for attempt in range(30):
            try:
                response = requests.get(url, headers=headers, timeout=120)
                if response.status_code == 200:
                    break
            except requests.exceptions.ConnectionError:
                sleep(uniform(0.5, 3))
        with lock:
            progress_bar.update(1)
        with open(f'{save_directory}/{item_ids_list.index(str(item_id))+1}.htm', 'w', encoding='utf-8') as f:
            f.write(response.text)
        time.sleep(uniform(0.5,2))
def extract_canonical_id(html_content):
    pattern = r'<link rel="canonical" href="https://fanqienovel.com/reader/(\d+)"\s*/>'
    match = re.search(pattern, html_content)
    canonical_id = match.group(1) if match else None
    return canonical_id



def update_novel_chapters(item_ids, cookie, path, thread_num):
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
    item_ids_update = [file for file in item_ids if file not in item_ids_update_list]
    # 创建进度条
    progress_bar = tqdm(total=len(item_ids_update))
    # 反转章节ID列表，以便从第一个章节开始下载
    for i in range(len(item_ids_list)):
        item_ids_list[i] = item_ids_list[i].strip('"')
    # 遍历章节ID列表，下载每个章节
    for i, item_id in enumerate(item_ids_update, start=1):
        item_id = int(item_id.strip('"'))
        url = f'https://fanqienovel.com/reader/{item_id}'
        for attempt in range(25):
            try:
                response = requests.get(url, headers=headers, timeout=120)
                if response.status_code == 200:
                    break
            except requests.exceptions.ConnectionError:
                sleep(uniform(0.5, 3))
        with open(f'{save_directory}/{item_ids.index(str(item_id))+1}.htm', 'w', encoding='utf-8') as f:
            f.write(response.text)
        progress_bar.update(1)
        time.sleep(uniform(0.5, 1.5))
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


def thread_downloader(thread_count, item_ids, cookie, path):
    threads = []
    start_time = time.time()
    len_item_ids = len(item_ids)
    chunk_size = len_item_ids // thread_count + (1 if len_item_ids % thread_count != 0 else 0)
    lock = threading.Lock()
    # 创建进度条，总进度为所有item_id的数量
    progress_bar = tqdm(total=len(item_ids))
    for i in range(thread_count):
        start_index = i * chunk_size
        end_index = min((i + 1) * chunk_size, len_item_ids)
        item_id_list = item_ids[start_index:end_index]

        # 创建并启动线程
        thread = threading.Thread(target=download_novel_chapters,
                                  args=(item_id_list, cookie, path, item_ids, progress_bar, lock))
        threads.append(thread)
        thread.start()
    for thread in threads:
        thread.join()
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f'下载完成，总耗时: {int(elapsed_time)}s')
