import threading
import time
import novel_html_downloader

threads = []
start_time = time.time()

def thread_downloader(thread_count, item_ids, cookie, path):
    # 计算每个线程应处理的item_id数量
    len_item_ids = len(item_ids)
    chunk_size = len_item_ids // thread_count + (1 if len_item_ids % thread_count != 0 else 0)

    # 分配item_id到每个线程
    for i in range(thread_count):
        start_index = i * chunk_size
        end_index = min((i + 1) * chunk_size, len_item_ids)
        item_id_list = item_ids[start_index:end_index]

        # 创建并启动线程
        thread = threading.Thread(target=novel_html_downloader.download_novel_chapters,
                                  args=(item_id_list, cookie, path,item_ids))
        threads.append(thread)
        thread.start()
    for thread in threads:
        thread.join()
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f'下载完成，总耗时: {int(elapsed_time)}s')
