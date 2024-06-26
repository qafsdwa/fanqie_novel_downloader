import os

def folder_creator(name):
    # 检查novel目录是否存在，如果不存在则创建
    if not os.path.exists('novel'):
        os.makedirs('novel', exist_ok=True)
        print('正在创建目录文件夹：novel')
    # 检查novel/name目录是否存在，如果不存在则创建
    novel_dir = os.path.join('novel', name)
    if not os.path.exists(novel_dir):
        os.makedirs(novel_dir, exist_ok=True)
        print(f'正在创建小说文件夹：{novel_dir}')


    # 创建其他子目录
    sub_dirs = ['novels_html', 'novels_pending', 'novels_done']
    for sub_dir in sub_dirs:
        sub_dir_path = os.path.join(novel_dir, sub_dir)
        if not os.path.exists(sub_dir_path):
            try:
                os.makedirs(sub_dir_path, exist_ok=True)
                print(f"正在创建子目录：{sub_dir_path}")
            except OSError as e:
                print(f"创建子目录时出现错误：{e}")
