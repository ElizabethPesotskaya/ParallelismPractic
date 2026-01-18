import threading
import math
import time


class OptionThread(threading.Thread):
    def __init__(self, thread_name, S, K, T, r, sigma):
        super().__init__()
        self.thread_name = thread_name
        self.S = S
        self.K = K
        self.T = T
        self.r = r
        self.sigma = sigma

    def run(self):
        start_time = time.time()

        d1 = (math.log(self.S / self.K) + (self.r + 0.5 * self.sigma ** 2) * self.T) / (self.sigma * math.sqrt(self.T))
        d2 = d1 - self.sigma * math.sqrt(self.T)

        def norm_cdf(x):
            return 0.5 * (1 + math.erf(x / math.sqrt(2)))

        call_price = self.S * norm_cdf(d1) - self.K * math.exp(-self.r * self.T) * norm_cdf(d2)

        end_time = time.time()

        print(f"{self.thread_name}: цена опциона = {call_price:}$")
        print(f"  Время расчета: {end_time - start_time:} секунд")


print("Многопоточный расчет опционов(Формула Блэка-Шоулза)")
N = 3
print(f"Количество потоков (N): {N}")

thread1 = OptionThread("Поток 1", 100, 105, 0.5, 0.03, 0.25)
thread2 = OptionThread("Поток 2", 150, 140, 1.0, 0.04, 0.30)
thread3 = OptionThread("Поток 3", 80, 85, 0.25, 0.02, 0.20)

total_start = time.time()

thread1.start()
thread2.start()
thread3.start()

thread1.join()
thread2.join()
thread3.join()

total_end = time.time()

print(f"\nОбщее время {N} потоков: {total_end - total_start:} секунд")
