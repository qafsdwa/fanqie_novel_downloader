import json
import os


_cookies = None


def _load_cookies_from_file():
    global _cookies
    if os.path.exists('thread.json') and os.path.getsize('thread.json') > 0:
        with open('thread.json', 'r') as f:
            _cookies = f.read()
        _cookies = json.loads(_cookies)['cookie']
    return _cookies


def get_cookies():
    global _cookies
    if _cookies is None:
        _load_cookies_from_file()
        if _cookies is None:
            with open('thread.json', 'w') as f:
                json.dump({'cookie': input('请输入Cookie: '), 'thread_count': 8}, f, ensure_ascii=False, indent=2)
            _load_cookies_from_file()
    return _cookies


def update_cookie():
    global _cookies
    new_cookies = input('请输入新的Cookie: ')
    with open('thread.json', 'r') as f:
        thread_count = json.load(f)
    with open('thread.json', 'w') as f:
        json.dump({'cookie': new_cookies, 'thread_count': thread_count}, f, ensure_ascii=False, indent=2)
    _cookies = new_cookies


def update_thread_count():
    new_thread_count = int(input('请输入新的线程数: '))
    if new_thread_count >= 1:
        confirmation = input('是否确认更改(y/n): ').lower()
        if confirmation == 'y':
            with open('thread.json', 'r') as f:
                thread_count = json.load(f)
            thread_count['thread_count'] = int(new_thread_count)
            with open('thread.json', 'w') as f:
                json.dump(thread_count, f)
            print('线程数更新成功。')
    else:
        print('线程数必须大于或等于1')
