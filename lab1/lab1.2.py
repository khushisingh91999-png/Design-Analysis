def compare_search_algorithms(arr, target):
    # ---------- Linear Search ----------
    linear_index = -1
    linear_comparisons = 0
    for i in range(len(arr)):
        linear_comparisons += 1
        if arr[i] == target:
            linear_index = i
            break

    # ---------- Binary Search (first occurrence) ----------
    binary_index = -1
    binary_comparisons = 0
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        binary_comparisons += 1
        if arr[mid] == target:
            binary_index = mid
            high = mid - 1
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    # ---------- Build report ----------
    result = []
    result.append("Search Comparison Report")
    result.append("Linear Search")
    result.append(f"Index: {linear_index}")
    result.append(f"Comparisons: {linear_comparisons}")
    result.append("Binary Search")
    result.append(f"Index: {binary_index}")
    result.append(f"Comparisons: {binary_comparisons}")

    if linear_comparisons < binary_comparisons:
        better = "Linear Search"
    elif binary_comparisons < linear_comparisons:
        better = "Binary Search"
    else:
        better = "Both Equal"

    result.append(f"Better Algorithm: {better}")

    return result