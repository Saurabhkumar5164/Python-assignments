import threading

pattern = "Python"

def search_segment(lines, start, end):
    for i in range(start, end):
        if pattern in lines[i]:
            print(f"Pattern found at line {i + 1}: {lines[i].strip()}")

with open("sample.txt", "r") as file:
    lines = file.readlines()

num_threads = 4
chunk_size = len(lines) // num_threads

threads = []

for i in range(num_threads):
    start = i * chunk_size

    if i == num_threads - 1:
        end = len(lines)
    else:
        end = (i + 1) * chunk_size

    t = threading.Thread(
        target=search_segment,
        args=(lines, start, end)
    )

    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Search Completed")