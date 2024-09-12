import os.path
import novel_catalog_scraper
import configuration
import folder_creator
import novel_html_downloader
import novel_text_processor
import json
import shutil

while True:
    if not os.path.exists('thread.json'):
        cookies = configuration.get_cookies()
    print('1.下载小说 2.更新小说 3.管理小说 4.处理/合并小说 5.管理Cookie/设置线程数')
    user_identifier = input('请输入对应的序号: ')
    if user_identifier == '1':
        novel_id = input('请输入小说ID: ')
        name = novel_catalog_scraper.initialize_first_run(novel_id)
        if not name is None:
            folder_creator.folder_creator(name)
            novel_catalog_scraper.fetch_novel_directory(novel_id, name)
            path = f'novel/{name}'
            with open(f'{path}/data.json', 'r', encoding='utf-8') as f:
                data = f.read()
            data = json.loads(data)
            with open(f'{path}/novel_directory_ids.txt', 'r', encoding='utf-8') as f:
                directory = f.read().split(',')
            print(f"作者为：{data['author']} 小说名为：{data['title'][:-1]} 最后更新时间为：{data['latest_update']} 一共{len(directory)}章")
            if input('是否下载(y/n) ') == 'y':
                cookies = configuration._load_cookies_from_file()
                with open(f'thread.json', 'r', encoding='utf-8') as f:
                    thread_num = json.load(f)['thread_count']
                novel_html_downloader.thread_downloader(thread_num, directory, cookies, path)
            else:
                shutil.rmtree(path)
        else:
            print('无法获取目录')
    elif user_identifier == '2':
        novel_titles = os.listdir('novel')
        if not novel_titles:
            print('没有可更新的小说 ')
            break
        for novel_title in novel_titles:
            print(f'{novel_titles.index(novel_title)}. {novel_title}')
        user_identifier_update = novel_html_downloader.get_user_identifier(novel_titles)
        name = user_identifier_update
        folder_creator.folder_creator(name)
        path = f'novel/{name}'
        with open(f'{path}/data.json', 'r', encoding='utf-8') as f:
            data = f.read()
        data = json.loads(data)
        novel_id = data['novel_id']
        novel_catalog_scraper.fetch_novel_directory(novel_id, name)
        with open(f'{path}/novel_directory_ids.txt', 'r', encoding='utf-8') as f:
            directory = f.read().split(',')
        if len(directory)-len(os.listdir(f'novel/{name}/novels_html')):
            la = len(os.listdir(f'novel/{name}/novels_html'))
            print(f"作者为：{data['author']} 小说名为：{data['title'][:-1]} 最后更新时间为：{data['latest_update']} 一共需要更新{len(directory) - len(os.listdir(f'novel/{name}/novels_html'))}章")
            if input('是否更新(y/n) ') == 'y':
                cookies = configuration._load_cookies_from_file()
                with open(f'thread.json', 'r', encoding='utf-8') as f:
                    thread_num = json.load(f)['thread_count']
                novel_html_downloader.update_novel_chapters(directory, cookies, path, thread_num)
        else:
            print('不需要更新')
    elif user_identifier == '3':
        novel_titles = os.listdir('novel')
        if not novel_titles:
            print('没有小说 ')
            break
        for novel_title in novel_titles:
            print(f'{novel_titles.index(novel_title)}. {novel_title}')
        user_identifier_update = novel_html_downloader.get_user_identifier(novel_titles)
        name = user_identifier_update
        path = f'novel/{name}'
        with open(f'{path}/data.json', 'r', encoding='utf-8') as f:
            data = f.read()
        data = json.loads(data)
        novel_id = data['novel_id']
        user_identifier_update = input('输入 1 删除,输入 2 退出 ')
        if user_identifier_update == '1':
            if input('是否删除(y/n)') == 'y':
                shutil.rmtree(path)
    elif user_identifier == '4':
        novel_titles = os.listdir('novel')
        if not novel_titles:
            print('没有小说 ')
            break
        for novel_title in novel_titles:
            print(f'{novel_titles.index(novel_title)}. {novel_title}')
        user_identifier_update = novel_html_downloader.get_user_identifier(novel_titles)
        name = user_identifier_update
        path = f'novel/{name}'
        with open(f'{path}/data.json', 'r', encoding='utf-8') as f:
            data = f.read()
        data = json.loads(data)
        novel_id = data['novel_id']
        with open('character_map.json', 'r', encoding='utf-8') as f:
            character_map = json.load(f)
        novel_text_processor.extract_text_from_novel(path)
        novel_text_processor.process_text(path, character_map)
        novel_text_processor.combine_texts(path, name)
        print('已完成')
        # os.rmdir(f'{path}/novels_done')
        # os.rmdir(f'{path}/novels_pending')
    elif user_identifier == '5':
        user_identifier_update = input('1.管理Cookie 2.设置线程数 ')
        if user_identifier_update == '1':
            user_identifier_update = input('1.更新Cookie 2. 显示Cookie ')
            if user_identifier_update == '1':
                configuration.update_cookie()
                print('已更新')
            if user_identifier_update == '2':
                print(configuration._load_cookies_from_file())
        elif user_identifier_update == '2':
            user_identifier_update = input('1.查看当前线程数 2.更改线程数 ')
            if user_identifier_update == '1':
                with open('thread.json', 'r', encoding='utf-8') as f:
                    threads = json.loads(f.read())
                print(f'当前线程数为：{threads["thread_count"]}')
            elif user_identifier_update == '2':
                configuration.update_thread_count()
            else:
                print('输入的序号无效')
