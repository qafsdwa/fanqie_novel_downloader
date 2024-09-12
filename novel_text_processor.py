import os
import re
from bs4 import BeautifulSoup


def process_text(path, character_map):
    for i in range(1, len(os.listdir(f'{path}/novels_pending'))):
        with open(f'{path}/novels_pending/{i}.txt', 'r', encoding='utf-8') as f:
            text_text = f.read()
        text_text = decompile_text(text_text, character_map)
        text_text = text_text.split('</p><p>')
        with open(f'{path}/novels_done/{i}.txt', 'w', encoding='utf-8') as f:
            for j in text_text:
                f.write(f'{j}\n')


def combine_texts(path, name):
    with open(f'{name}.txt', 'w', encoding='utf-8') as f:
        f.write('')
    file_list = os.listdir(f'{path}/novels_done')
    sorted_file_list = sorted(file_list, key=lambda x: int(re.search(r'\d+', x).group()) if re.search(r'\d+', x) else 0)
    for i in sorted_file_list:
        with open(f'{path}/novels_done/{i}', 'r', encoding='utf-8') as f:
            txt = f.read()
        with open(f'{name}.txt', 'a', encoding='utf-8') as f:
            f.write(txt)


def extract_text_from_novel(path):
    for i in range(1, len(os.listdir(f'{path}/novels_html'))-1):
        with open(f'{path}/novels_html/{i}.htm', 'r', encoding='utf-8') as f:
            text = f.read()
        res = re.compile(r'><div><p>(?P<txt>.*?)</p></div><p></p></div><div', re.S)
        res_txt = res.findall(text)
        soup = BeautifulSoup(text, 'html.parser')
        title = soup.title.string
        with open(f'{path}/novels_pending/{i}.txt', 'w', encoding='utf-8') as f_out:
            f_out.write(title[title.find('第'):len(title) - 13] + '</p><p>')
            for match in res_txt:
                f_out.write(match.strip() + '\n')
        name = title[:title.find('第')]
        with open(f'name.txt', 'w', encoding='utf-8') as f_out:
            f_out.write(name)


def decompile_text(text, character_map):
    decrypted_text = []
    for char in text:
        if char in character_map:
            decrypted_text.append(character_map[char])
        else:
            decrypted_text.append(char)
    return ''.join(decrypted_text)
