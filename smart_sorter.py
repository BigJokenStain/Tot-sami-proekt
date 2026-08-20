import random
import time
import sys

# key aware sorting algorithms

def insertion_sort(arr, key=lambda x: x):
    
    res = arr.copy()
    for i in range(1, len(res)):
        current = res[i]
        k_val = key(current)
        j = i - 1
        while j >= 0 and key(res[j]) > k_val:
            res[j + 1] = res[j]
            j -= 1
        res[j + 1] = current
    return res

def counting_sort(arr, key=lambda x: x):
    
    if not arr: return []
    keys = [key(x) for x in arr]
    min_k, max_k = min(keys), max(keys)
    
    # creating buckets for counting sort
    bucket_count = max_k - min_k + 1
    buckets = [[] for _ in range(bucket_count)]
    
    for item in arr:
        buckets[key(item) - min_k].append(item)
        
    result = []
    for b in buckets:
        result.extend(b)
    return result

def tim_sort(arr, key=lambda x: x):
    
    return sorted(arr, key=key)


# smart_sort with key support

def smart_sort(data, key=lambda x: x):
    if not data:
        return []
    
    n = len(data)
    
    # choosing sorting algorithm based on size and key type
    if n <= 50:
        print(f"[{n:,} эл.] -> Выбран Insertion Sort")
        return insertion_sort(data, key=key)
    
    # trying type of key for counting sort
    sample_key = key(data[0])
    is_int_key = isinstance(sample_key, int) and not isinstance(sample_key, bool)
    
    
    if is_int_key and all(isinstance(key(x), int) for x in data[:100]): # fast check
        min_k = min(key(x) for x in data)
        max_k = max(key(x) for x in data)
        range_k = max_k - min_k + 1
        
        # protecting against too large ranges
        if range_k <= 10_000_000 and range_k <= n * 20:
            print(f"[{n:,} эл.] -> Выбран Counting Sort (диапазон значений: {range_k:,})")
            return counting_sort(data, key=key)

    
    print(f"[{n:,} эл.] -> Выбран Timsort (высокая производительность C-уровня)")
    return tim_sort(data, key=key)


#  benchmarking and testing
if __name__ == "__main__":
    print("--- ТЕСТИРОВАНИЕ НА БОЛЬШИХ ОБЪЕМАХ ---\n")
    
    # test 1: 50,000 user objects with 'age' key
    print("1. Генерация 50,000 объектов пользователей...")
    users_50k = [{"id": i, "age": random.randint(18, 90)} for i in range(50_000)]
    
    t0 = time.perf_counter()
    sorted_users = smart_sort(users_50k, key=lambda u: u["age"])
    t1 = time.perf_counter()
    print(f"Время выполнения: {t1 - t0:.4f} сек.\n")

    # test 2: 1,000,000 integer numbers (small range)
    print("2. Генерация 1,000,000 целых чисел...")
    ints_1m = [random.randint(1, 1_000) for _ in range(1_000_000)]
    
    t0 = time.perf_counter()
    sorted_ints = smart_sort(ints_1m)
    t1 = time.perf_counter()
    print(f"Время выполнения: {t1 - t0:.4f} сек.\n")

    # test 3: 1,000,000 float numbers (large range)
    print("3. Генерация 1,000,000 float чисел...")
    floats_1m = [random.uniform(0.0, 1000.0) for _ in range(1_000_000)]
    
    t0 = time.perf_counter()
    sorted_floats = smart_sort(floats_1m)
    t1 = time.perf_counter()
    print(f"Время выполнения: {t1 - t0:.4f} сек.\n")
