import numpy

# 1. Baca nilai N (baris) dan M (kolom)
n, m = map(int, input().split())

# 2. Baca baris-baris matriks dan masukkan ke dalam list
storage = []
for _ in range(n):
    row = list(map(int, input().split()))
    storage.append(row)

# 3. Ubah list menjadi NumPy array
my_array = numpy.array(storage)

# 4. Print hasil Transpose
print(numpy.transpose(my_array))

# 5. Print hasil Flatten
print(my_array.flatten())
