def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


if __name__ == "__main__":
    n = int(input("Введите количество чисел: "))
    nums = []

    for _ in range(n):
        nums.append(int(input("Введите число: ")))

    sorted_nums = bubble_sort(nums)
    print("Отсортированный список:", sorted_nums)
