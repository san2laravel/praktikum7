def input_data():
    data = []
    jumlah = int(input("Jumlah mahasiswa: "))

    for i in range(jumlah):
        nilai = float(input(f"Nilai mahasiswa {i+1}: "))
        data.append(nilai)

    return data


def hitung_nilai(data):
    return data


def insertion_sort(data): 
    count = 0 
 
    for i in range(1, len(data)): 
        key = data[i] 
        j = i - 1 
 
        while j >= 0 and data[j] > key: 
            count += 1 
            data[j + 1] = data[j] 
            j -= 1 
 
        data[j + 1] = key 
 
    return data, count 


def linear_search(data, target):
    for i in range(len(data)):
        if data[i] == target:
            return i

    return -1


def tampilkan_data(data):
    print("Data:", data)


# Program utama
data = input_data()
data = hitung_nilai(data)
data, count = insertion_sort(data)

tampilkan_data(data)

target = float(input("Cari nilai: "))
posisi = linear_search(data, target)

print("Posisi:", posisi)