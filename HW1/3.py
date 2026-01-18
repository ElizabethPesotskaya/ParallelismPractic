import multiprocessing
import time
import math


def calculate_option(data):
    S, K, T, r, sigma, option_num = data

    start_time = time.time()

    d1 = (math.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)

    def norm_cdf(x):
        return 0.5 * (1 + math.erf(x / math.sqrt(2)))

    price = S * norm_cdf(d1) - K * math.exp(-r * T) * norm_cdf(d2)

    end_time = time.time()

    print(f"Расчет опциона {option_num}: {price:}$ (время: {end_time - start_time:} сек)")

    return price


if __name__ == '__main__':
    print("Многопроцессный расчет опционов(Формула Блэка-Шоулза)")

    N = multiprocessing.cpu_count()
    print(f"Количество процессов (N = количество ядер): {N}")

    total_start = time.time()

    inputs = [
        (100, 105, 0.5, 0.03, 0.25, 1),
        (150, 140, 1.0, 0.04, 0.30, 2),
        (80, 85, 0.25, 0.02, 0.20, 3),
    ]

    print(f"Количество задач: {len(inputs)}")

    with multiprocessing.Pool(processes=N) as pool:
        print(f"Запуск {N} процессов...")
        results = pool.map(calculate_option, inputs)

    total_end = time.time()

    print("-" * 40)
    print(f"Общее время: {total_end - total_start:} сек")
