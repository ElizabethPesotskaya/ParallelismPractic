import multiprocessing
import time
import requests


def download_file(url):
    response = requests.get(url)


if __name__ == '__main__':
    start_time = time.time()

    url = [
              "https://catalog.onliner.by/videocard?utm_source=google&utm_medium=cpc&utm_campaign=videocard_google_cpc_pmax_minsk_23099524525&utm_content&utm_term&gad_source=1&gad_campaignid=23099519266&gbraid=0AAAABBrMJSl-9V_bDbKdPCL7pDZ3n53Ar&gclid=Cj0KCQiAg63LBhDtARIsAJygHZ645OVf9WfP0kD6sJVMufNTOj95m_C_lP7Noqear6Xg01q3uzK4pY8aAmwXEALw_wcB",
              "https://csl.bas-net.by/proekty/virtualnye-vystavki-biblioteki/istoriya-belorusskoj-gosudarstvennosti/",
              "https://elma365.com/ru/articles/pokazateli-biznes-processov/"
          ] * 10

    process = []

    for url in url:
        p = multiprocessing.Process(target=download_file, args=(url,))
        process.append(p)
        p.start()

    for p in process:
        p.join()

    end_time = time.time()
    print(f"Общее время: {end_time - start_time:} сек")
