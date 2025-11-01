import time

# Binary Search menggunakan Divide and Conquer
def binary_search(arr, target, low, high):
    if low > high:
        return -1  # Basis: elemen tidak ditemukan

    mid = (low + high) // 2  # Divide: memeriksa elemen tengah
    # Conquer: cek elemen tengah dan rekursif ke setengah array yang relevan
    if arr[mid] == target:   # Elemen ketemu
        return mid
    elif arr[mid] > target:  # Elemen target lebih kecil → cari di kiri
        return binary_search(arr, target, low, mid-1)
    else:                     # Elemen target lebih besar → cari di kanan
        return binary_search(arr, target, mid+1, high)

# =========================
# DATA KECIL
# =========================
small_data = [2, 9, 15, 22, 35, 11, 13, 15, 17, 19]
small_target = 22

start = time.time()
small_index = binary_search(small_data, small_target, 0, len(small_data)-1)
end = time.time()
print("=== Data Kecil ===")
print(f"Target {small_target} ditemukan di indeks:", small_index)
print("Waktu eksekusi:", end - start, "detik\n")

# =========================
# DATA BESAR
# =========================
large_data = list(range(1, 1000001))  # 1 juta elemen
large_target = 998999

start = time.time()
large_index = binary_search(large_data, large_target, 0, len(large_data)-1)
end = time.time()
print("=== Data Besar ===")
print(f"Target {large_target} ditemukan di indeks:", large_index)
print("Waktu eksekusi:", end - start, "detik")