def bubble_sort(arr):
    a = arr.copy()
    comparisons = 0
    swaps = 0

    n = len(a)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            comparisons += 1

            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True

        # Optimized Bubble Sort
        if not swapped:
            break

    return a, comparisons, swaps


def insertion_sort(arr):
    a = arr.copy()
    comparisons = 0
    shifts = 0

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        # Compare existing element with key
        while j >= 0:
            comparisons += 1

            if a[j] > key:
                a[j + 1] = a[j]
                shifts += 1
                j -= 1
            else:
                break

        a[j + 1] = key

    return a, comparisons, shifts


def display_report(dataset_name, arr):
    bubble_result, bubble_comparisons, bubble_swaps = bubble_sort(arr)
    insertion_result, insertion_comparisons, insertion_shifts = insertion_sort(arr)

    print("\n" + dataset_name)

    print("Bubble Sort Result:", *bubble_result)
    print("Comparisons:", bubble_comparisons)
    print("Swaps:", bubble_swaps)

    print("Insertion Sort Result:", *insertion_result)
    print("Comparisons:", insertion_comparisons)
    print("Shifts:", insertion_shifts)

    if bubble_comparisons < insertion_comparisons:
        print("Better Algorithm: Bubble Sort")
    elif insertion_comparisons < bubble_comparisons:
        print("Better Algorithm: Insertion Sort")
    else:
        print("Better Algorithm: Both Equal")


# ---------------- Main Program ----------------

n = int(input())

random_dataset = list(map(int, input().split()))
sorted_dataset = list(map(int, input().split()))
reverse_dataset = list(map(int, input().split()))

print("Sorting Performance Report")

display_report("Random Dataset", random_dataset)
display_report("Sorted Dataset", sorted_dataset)
display_report("Reverse Dataset", reverse_dataset)