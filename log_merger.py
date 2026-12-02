def heap_push(heap, item):
    heap.append(item)
    i = len(heap) - 1
    while i > 0:
        parent = (i - 1) // 2
        if heap[i] < heap[parent]:
            heap[i], heap[parent] = heap[parent], heap[i]
            i = parent
        else:
            break


def heap_pop(heap):
    top = heap[0]
    last = heap.pop()
    if heap:
        heap[0] = last
        i, n = 0, len(heap)
        while True:
            left, right, smallest = 2 * i + 1, 2 * i + 2, i
            if left < n and heap[left] < heap[smallest]:
                smallest = left
            if right < n and heap[right] < heap[smallest]:
                smallest = right
            if smallest == i:
                break
            heap[i], heap[smallest] = heap[smallest], heap[i]
            i = smallest
    return top


#
def get_time(line):
    return line[:19]


def merge_logs(input_paths, output_path):
    files = [open(p, encoding="utf-8") for p in input_paths]
    heap = []


    for i, f in enumerate(files):
        line = f.readline()
        if line.strip():
            heap_push(heap, (get_time(line), i, line))

    with open(output_path, "w", encoding="utf-8") as out:
        while heap:
            _, i, line = heap_pop(heap)          
            out.write(line if line.endswith("\n") else line + "\n")
            nxt = files[i].readline()            
            if nxt.strip():
                heap_push(heap, (get_time(nxt), i, nxt))

    for f in files:
        f.close()