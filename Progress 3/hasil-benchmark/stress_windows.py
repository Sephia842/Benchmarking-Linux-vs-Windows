import multiprocessing
import time
import sys

def cpu_worker(duration, result):
    end = time.perf_counter() + duration
    count = 0

    while time.perf_counter() < end:
        count += 1

    result.put(count)

def cpu_test():
    result = multiprocessing.Queue()
    processes = []

    start = time.perf_counter()

    for _ in range(2):
        p = multiprocessing.Process(
            target=cpu_worker,
            args=(60, result)
        )
        p.start()
        processes.append(p)

    for p in processes:
        p.join()

    elapsed = time.perf_counter() - start
    total = sum(result.get() for _ in processes)

    print("Jenis: CPU")
    print("Worker: 2")
    print("Operasi:", total)
    print("Operasi per detik:", round(total / elapsed, 2))
    print("Waktu:", round(elapsed, 2), "detik")

if __name__ == "__main__":
    cpu_test()
