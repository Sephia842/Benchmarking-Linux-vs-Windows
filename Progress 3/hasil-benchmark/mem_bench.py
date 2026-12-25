import time

n = 256 * 1024 * 1024
src = bytearray(b"\x01") * n
dst = bytearray(n)

ms = memoryview(src)
md = memoryview(dst)

t = []

for _ in range(5):
    s = time.perf_counter()
    md[:] = ms
    t.append(time.perf_counter() - s)

print(round((n / 1048576) / (sum(t) / len(t)), 2))
