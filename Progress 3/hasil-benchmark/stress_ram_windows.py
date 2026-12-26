import time

size = 1024 * 1024 * 1024
block_size = 1024 * 1024
buffer = bytearray(size)
view = memoryview(buffer)
block = bytes(block_size)

count = 0
start = time.perf_counter()
end = start + 60

while time.perf_counter() < end:
    for offset in range(0, size, block_size):
        view[offset:offset + block_size] = block
        count += 1

elapsed = time.perf_counter() - start

print("Jenis: RAM")
print("Worker: 1")
print("Alokasi memori: 1 GB")
print("Operasi blok:", count)
print("Operasi per detik:", round(count / elapsed, 2))
print("Waktu:", round(elapsed, 2), "detik")
