tasks = []

while True:
    print("\n=== TO DO LIST ===")
    print("1. Lihat Tugas")
    print("2. Tambah Tugas")
    print("3. Hapus Tugas")
    print("4. Keluar")

    choice = input("Pilih menu: ")

    if choice == "1":
        if len(tasks) == 0:
            print("Belum ada tugas.")
        else:
            print("\nDaftar Tugas:")
            for i, task in enumerate(tasks):
                print(f"{i + 1}. {task}")

    elif choice == "2":
        task = input("Masukkan tugas baru: ")
        tasks.append(task)
        print("Tugas berhasil ditambahkan!")

    elif choice == "3":
        if len(tasks) == 0:
            print("Tidak ada tugas untuk dihapus.")
        else:
            for i, task in enumerate(tasks):
                print(f"{i + 1}. {task}")

            delete = int(input("Pilih nomor tugas yang dihapus: "))
            tasks.pop(delete - 1)
            print("Tugas berhasil dihapus!")

    elif choice == "4":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")