import numpy as np

# завдання 1
print("Завдання 1")
arr = np.random.randint(0, 51, 20)
print("Масив:", arr)

threshold = int(input("Введіть порогове значення: "))
count = np.sum(arr > threshold)
print("Кількість елементів більших за поріг:", count)

max_val = np.max(arr)
max_pos = np.where(arr == max_val)[0][0]
print("Максимальне значення:", max_val)
print("Позиція першої появи:", max_pos)

sorted_arr = np.sort(arr)[::-1]
print("Відсортований масив:", sorted_arr)


# завдання 2 
print("\nЗавдання 2")
low = int(input("Введіть нижню межу: "))
high = int(input("Введіть верхню межу: "))

matrix = np.random.randint(low, high + 1, (5, 5))
print("Матриця:\n", matrix)

diag = np.diag(matrix)
print("Головна діагональ:", diag)
print("Сума діагоналі:", np.sum(diag))

mod_matrix = matrix.copy()
mod_matrix[np.triu_indices(5, 1)] = 0
print("Змінена матриця:\n", mod_matrix)


# завдання 3 
print("\nЗавдання 3")
start = int(input("Початок діапазону: "))
end = int(input("Кінець діапазону: "))

seq = np.arange(start, end + 1)
matrix_6x5 = seq[:30].reshape(6, 5)
print("Матриця 6x5:\n", matrix_6x5)

row_sums = np.sum(matrix_6x5, axis=1)
print("Суми рядків:", row_sums)

col_max = np.max(matrix_6x5, axis=0)
print("Максимуми стовпців:", col_max)


# завдання 4 
print("\nЗавдання 4")
low = int(input("Нижня межа: "))
high = int(input("Верхня межа: "))

arr = np.random.randint(low, high + 1, 15)
print("Масив:", arr)

negatives = arr[arr < 0]
print("Від’ємні елементи:", negatives)

modified = arr.copy()
modified[modified < 0] = 0
print("Змінений масив:", modified)

zero_count = np.sum(modified == 0)
print("Кількість нулів:", zero_count)


# завдання 5 
print("\nЗавдання 5")
n = int(input("Довжина масивів: "))

a = np.random.randint(0, 11, n)
b = np.random.randint(10, 21, n)
print("Перший масив:", a)
print("Другий масив:", b)

merged = np.concatenate((a, b))
print("Об'єднаний масив:", merged)

print("Сума:", a + b)
print("Різниця:", a - b)


# завдання 6 
print("\nЗавдання 6")
rows = int(input("Кількість рядків: "))
cols = int(input("Кількість стовпців: "))

matrix = np.arange(1, rows * cols + 1).reshape(rows, cols)
print("Вихідна матриця:\n", matrix)

new_r = int(input("Нові рядки: "))
new_c = int(input("Нові стовпці: "))

new_matrix = matrix.reshape(new_r, new_c)
print("Нова матриця:\n", new_matrix)

print("Мінімальні значення рядків:", np.min(new_matrix, axis=1))
print("Максимальні значення рядків:", np.max(new_matrix, axis=1))
print("Загальна сума:", np.sum(new_matrix))
