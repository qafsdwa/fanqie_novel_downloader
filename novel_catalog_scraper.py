import requests
import re
from bs4 import BeautifulSoup
import json


def fetch_novel_directory(novel_id,name):
    novel_url = f'https://fanqienovel.com/page/{novel_id}'
    response = requests.get(novel_url)
    if response.status_code == 200:
        html_content = response.text
        novel_info = extract_novel_info(html_content,novel_id)
        directory_pattern = r'"followStatus":0,"itemIds":(\[.*?\]),"hasFetchDirectory"'
        matches = re.findall(directory_pattern, html_content, re.S)
        if matches:
            directory_item_ids = matches[0]
            with open(f'novel/{name}/novel_directory_ids.txt', 'w') as f:
                f.write(directory_item_ids[1:len(directory_item_ids)-1])
            with open(f'novel/{name}/data.json', 'w', encoding='utf-8') as f:
                json.dump(novel_info, f, ensure_ascii=False, indent=4)

            return None
        else:
            print("没有找到匹配的内容")
            return None
    else:
        print(f"请求页面失败，状态码：{response.status_code}")
        return None


def extract_jsonld(soup):
    jsonld_data = {}
    for script in soup.find_all('script', type='application/ld+json'):
        try:
            data = json.loads(script.string)
            if isinstance(data, dict):
                jsonld_data.update(data)
        except json.JSONDecodeError:
            pass
    return jsonld_data


def extract_novel_info(html_content,novel_id):
    soup = BeautifulSoup(html_content, 'html.parser')
    jsonld_data = extract_jsonld(soup)
    author = jsonld_data.get('author', [{}])[0].get('name')
    title = jsonld_data.get('headline')[:jsonld_data.get('headline').find('完')+1]
    latest_update = jsonld_data.get('dateModified')
    return {
        'author': author,
        'title': title,
        'latest_update': latest_update,
        'novel_id':novel_id
    }
def initialize_first_run(novel_id):
    novel_url = f'https://fanqienovel.com/page/{novel_id}'
    response = requests.get(novel_url)
    if response.status_code == 200:
        html_content = response.text
        novel_info = extract_novel_info(html_content,novel_id)
        return novel_info['title'][:novel_info['title'].find('完')]
    else:
        return None