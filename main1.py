def bubble_sort(arr, reverse=False):
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if (arr[j] > arr[j + 1] and not reverse) or (arr[j] < arr[j + 1] and reverse):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# метод по возрастанию или убыванию
if __name__ == "__main__":
    n = int(input("Введите количество чисел: "))
    nums = []

    for _ in range(n):
        nums.append(int(input("Введите число: ")))

    direction = input("Сортировать по возрастанию (asc) или по убыванию (desc)? ")

    if direction == "desc":
        sorted_nums = bubble_sort(nums, reverse=True)
    else:
        sorted_nums = bubble_sort(nums, reverse=False)

    print("Отсортированный список:", sorted_nums)
