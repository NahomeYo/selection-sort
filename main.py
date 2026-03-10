def selection_sort(values):
    items = values[:]

    for start in range(len(items)):
        minimum_index = start
        for index in range(start + 1, len(items)):
            if items[index] < items[minimum_index]:
                minimum_index = index
        items[start], items[minimum_index] = items[minimum_index], items[start]

    return items


if __name__ == "__main__":
    sample = [29, 10, 14, 37, 13]
    print("Original:", sample)
    print("Sorted:", selection_sort(sample))
