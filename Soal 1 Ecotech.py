
import json
import os

DATA_FILE = "data_mahasiswa.txt"

students = [
    ["2531001", "Andi", 80, 75, 88, 14],
    ["2531002", "Siti", 90, 85, 92, 13],
    ["2531003", "Budi", 70, 60, 55, 12],
    ["2531004", "Rina", 85, 78, 80, 9],
    ["2531005", "Dewi", 60, 50, 40, 14],
    ["2531006", "Yoga", 75, 82, 70, 11]
]

grade_names = ["A", "A-", "B+", "B", "B-", "C+", "C", "D", "E"]
grade_limits = [85, 80, 75, 70, 65, 60, 55, 45, 0]
grade_count = []


# 1. Save data
def save_data():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
    except OSError:
        print("Gagal menyimpan data.")


# 2. Load data
def load_data():
    global students

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                students = json.load(file)
        except (OSError, json.JSONDecodeError):
            print("File tidak dapat dibaca. Menggunakan data awal.")
    else:
        save_data()


# 3. Input number validation
def get_number(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))

            if minimum <= value <= maximum:
                return value
            else:
                print(f"Masukkan angka {minimum}-{maximum}.")

        except ValueError:
            print("Input harus berupa angka!")
            continue


# 4. Input NPM
def get_npm(prompt="Masukkan NPM: "):
    while True:
        npm = input(prompt).strip()

        if len(npm) == 7 and npm.isdigit():
            return npm

        print("NPM harus terdiri dari 7 digit angka.")


# 5. Find student
def find_student(npm):
    for student in students:
        if student[0] == npm:
            return student

    return None


# 6. Calculate final score
def calculate_final(student):
    score = (
        student[2] * 0.20 +
        student[3] * 0.30 +
        student[4] * 0.50
    )

    return round(score, 2)


# 7. Calculate grade
def calculate_grade(student):
    if student[5] < 11:
        return "E"

    score = calculate_final(student)

    for i in range(len(grade_limits)):
        if score >= grade_limits[i]:
            return grade_names[i]

    return "E"


# 8. Graduation status
def get_status(student):
    grade = calculate_grade(student)

    if grade in ["A", "A-", "B+", "B", "B-", "C+", "C"]:
        return "LULUS"

    return "TIDAK LULUS"


# 9. Display one student
def display_student(student):
    score = calculate_final(student)
    grade = calculate_grade(student)

    if student[5] < 11:
        grade = "E (kehadiran)"

    print(
        f"{student[0]:<10} {student[1]:<12} "
        f"{student[2]:>5} {student[3]:>5} "
        f"{student[4]:>5} {student[5]:>5} "
        f"{score:>8.2f} {grade:<16} {get_status(student)}"
    )


# 10. Display all students
def show_students():
    if not students:
        print("Belum ada data mahasiswa.")
        return

    print("\nDAFTAR NILAI MAHASISWA")
    print("-" * 105)

    print(
        f"{'NPM':<10} {'Nama':<12} {'Tugas':>5} "
        f"{'UTS':>5} {'UAS':>5} {'Hadir':>5} "
        f"{'NA':>8} {'Huruf':<16} Status"
    )

    print("-" * 105)

    for student in students:
        display_student(student)

    print("-" * 105)


# 11. Add student
def add_student():
    print("\nTAMBAH MAHASISWA")

    while True:
        npm = get_npm()

        if find_student(npm):
            print("NPM sudah terdaftar!")
            continue

        break

    while True:
        name = input("Nama mahasiswa: ").strip()

        if name:
            break

        print("Nama tidak boleh kosong!")

    assignment = get_number("Nilai tugas: ", 0, 100)
    midterm = get_number("Nilai UTS: ", 0, 100)
    final_exam = get_number("Nilai UAS: ", 0, 100)
    attendance = get_number("Kehadiran (0-14): ", 0, 14)

    students.append([
        npm, name, assignment,
        midterm, final_exam, attendance
    ])

    save_data()
    print("Mahasiswa berhasil ditambahkan!")


# 12. Update student
def update_student():
    npm = get_npm("Masukkan NPM yang ingin diubah: ")
    student = find_student(npm)

    if student is None:
        print("Mahasiswa tidak ditemukan.")
        return

    print("\n1. Nilai Tugas")
    print("2. Nilai UTS")
    print("3. Nilai UAS")
    print("4. Kehadiran")
    print("0. Batal")

    choice = get_number("Pilih komponen: ", 0, 4)

    if choice == 0:
        return
    elif choice == 1:
        student[2] = get_number("Nilai tugas baru: ", 0, 100)
    elif choice == 2:
        student[3] = get_number("Nilai UTS baru: ", 0, 100)
    elif choice == 3:
        student[4] = get_number("Nilai UAS baru: ", 0, 100)
    elif choice == 4:
        student[5] = get_number("Kehadiran baru: ", 0, 14)

    save_data()
    print("Data berhasil diperbarui!")


# 13. Search student
def search_student():
    keyword = input("Masukkan NPM atau nama: ").strip().lower()

    found = False

    for student in students:
        if keyword in student[0].lower() or keyword in student[1].lower():
            if not found:
                print("\nHASIL PENCARIAN")
                print("-" * 105)

            display_student(student)
            found = True

    if not found:
        print("Mahasiswa tidak ditemukan.")


# 14. Class statistics
def show_statistics():
    global grade_count

    if not students:
        print("Belum ada data mahasiswa.")
        return

    grade_count = [0] * len(grade_names)

    total = 0
    passed = 0
    failed = 0

    highest = students[0]
    lowest = students[0]

    for student in students:
        score = calculate_final(student)
        total += score

        if score > calculate_final(highest):
            highest = student

        if score < calculate_final(lowest):
            lowest = student

        grade = calculate_grade(student)

        for i in range(len(grade_names)):
            if grade == grade_names[i]:
                grade_count[i] += 1
                break

        if get_status(student) == "LULUS":
            passed += 1
        else:
            failed += 1

    average = total / len(students)

    print("\nSTATISTIK KELAS")
    print("-" * 40)
    print("Jumlah mahasiswa :", len(students))
    print(f"Rata-rata kelas  : {average:.2f}")
    print(f"Tertinggi        : {highest[1]} ({calculate_final(highest):.2f})")
    print(f"Terendah         : {lowest[1]} ({calculate_final(lowest):.2f})")
    print("Lulus            :", passed)
    print("Tidak lulus      :", failed)

    print("Distribusi       :", end=" ")

    for i in range(len(grade_names)):
        if grade_count[i] > 0:
            print(f"{grade_names[i]}={grade_count[i]}", end=" ")

    print()


# 15. Top three ranking
def show_top_three():
    candidates = []

    for student in students:
        if calculate_grade(student) != "E":
            candidates.append(student)

    if not candidates:
        print("Belum ada mahasiswa yang memenuhi syarat.")
        return

    print("\nPERINGKAT 3 BESAR")

    rank = 1

    while rank <= 3 and candidates:
        highest_index = 0

        for i in range(1, len(candidates)):
            if calculate_final(candidates[i]) > calculate_final(candidates[highest_index]):
                highest_index = i

        winner = candidates.pop(highest_index)

        print(
            f"{rank}. {winner[1]} - "
            f"{calculate_final(winner):.2f}"
        )

        rank += 1


# 16. Main menu
def show_menu():
    print("\n====================================")
    print(" SISTEM PENGOLAHAN NILAI MAHASISWA")
    print("====================================")
    print("1. Lihat daftar nilai")
    print("2. Tambah mahasiswa")
    print("3. Ubah nilai mahasiswa")
    print("4. Cari mahasiswa")
    print("5. Statistik kelas")
    print("6. Peringkat 3 besar")
    print("0. Keluar")
    print("====================================")


# 17. Main program
def main():
    load_data()

    while True:
        show_menu()

        choice = get_number("Pilih menu: ", 0, 6)

        if choice == 1:
            show_students()

        elif choice == 2:
            add_student()

        elif choice == 3:
            update_student()

        elif choice == 4:
            search_student()

        elif choice == 5:
            show_statistics()

        elif choice == 6:
            show_top_three()

        elif choice == 0:
            save_data()
            print("Terima kasih. Program selesai.")
            break


if __name__ == "__main__":
    main()
