import threading
import time
import requests


def thread_download():
    start_time = time.time()

    def download_file(url):
        response = requests.get(url)

    url = [
              "https://catalog.onliner.by/videocard?utm_source=google&utm_medium=cpc&utm_campaign=videocard_google_cpc_pmax_minsk_23099524525&utm_content&utm_term&gad_source=1&gad_campaignid=23099519266&gbraid=0AAAABBrMJSl-9V_bDbKdPCL7pDZ3n53Ar&gclid=Cj0KCQiAg63LBhDtARIsAJygHZ645OVf9WfP0kD6sJVMufNTOj95m_C_lP7Noqear6Xg01q3uzK4pY8aAmwXEALw_wcB",
              "https://csl.bas-net.by/proekty/virtualnye-vystavki-biblioteki/istoriya-belorusskoj-gosudarstvennosti/",
              "https://elma365.com/ru/articles/pokazateli-biznes-processov/"
          ] * 10

    threads = []
    for url in url:
        t = threading.Thread(target=download_file, args=(url,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()

    end_time = time.time()
    print(f"Общее время: {end_time - start_time:} сек")


if __name__ == '__main__':
    thread_download()
