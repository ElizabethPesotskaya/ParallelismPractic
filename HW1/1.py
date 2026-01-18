import math
import time


def calculate_option(S, K, T, r, sigma, option_name):
    start_time = time.time()

    d1 = (math.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)

    def norm_cdf(x):
        return 0.5 * (1 + math.erf(x / math.sqrt(2)))

    call_price = S * norm_cdf(d1) - K * math.exp(-r * T) * norm_cdf(d2)

    end_time = time.time()

    print(f"{option_name}: цена опциона = {call_price:}$")
    print(f"  Время расчета: {end_time - start_time:} секунд")

    return call_price


print("Последовательный расчет опционов (Формула Блэка-Шоулза)")

N = 3
print(f"Количество расчетов (N): {N}")

total_start = time.time()

results = []
results.append(calculate_option(100, 105, 0.5, 0.03, 0.25, "Опцион 1"))
results.append(calculate_option(150, 140, 1.0, 0.04, 0.30, "Опцион 2"))
results.append(calculate_option(80, 85, 0.25, 0.02, 0.20, "Опцион 3"))

total_end = time.time()

print(f"Общее время {N} расчетов: {total_end - total_start:} секунд")
