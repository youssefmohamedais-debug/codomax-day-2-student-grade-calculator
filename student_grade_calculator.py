"""
=========================================
Student Grade Calculator | حاسبة درجات الطلاب
=========================================
مشروع Python بسيط للمبتدئين:
- إضافة طالب ودرجاته في عدة مواد
- حساب المتوسط والتقدير (Grade)
- عرض أعلى وأدنى متوسط
- عرض كل الطلاب
Author: <اكتب اسمك هنا>
"""

# ---------- 1) الدوال الأساسية ----------

def calc_grade(avg):
    """ترجع التقدير بناءً على المتوسط"""
    if avg >= 90:
        return "A (ممتاز)"
    elif avg >= 80:
        return "B (جيد جداً)"
    elif avg >= 70:
        return "C (جيد)"
    elif avg >= 60:
        return "D (مقبول)"
    else:
        return "F (راسب)"


def student_average(grades):
    """تحسب متوسط درجات الطالب"""
    return sum(grades) / len(grades)


# ---------- 2) إضافة طالب جديد ----------

def add_student(students):
    name = input("اسم الطالب: ").strip()
    if not name:
        print("الاسم لا يمكن أن يكون فارغاً!")
        return

    try:
        count = int(input("عدد المواد: "))
        grades = []
        for i in range(count):
            g = float(input(f"درجة المادة {i + 1}: "))
            if not (0 <= g <= 100):
                print("الدرجة يجب أن تكون بين 0 و 100!")
                return
            grades.append(g)
    except ValueError:
        print("من فضلك أدخل أرقاماً صحيحة!")
        return

    avg = student_average(grades)
    students[name] = {"grades": grades, "avg": avg, "grade": calc_grade(avg)}
    print(f"تمت إضافة {name} | المتوسط: {avg:.2f} | التقدير: {calc_grade(avg)}")


# ---------- 3) عرض النتائج ----------

def show_all(students):
    if not students:
        print("لا يوجد طلاب بعد!")
        return
    print("\n===== قائمة الطلاب =====")
    for name, data in students.items():
        print(f"{name}: متوسط {data['avg']:.2f} | {data['grade']}")


def show_top_lowest(students):
    if not students:
        print("لا يوجد طلاب بعد!")
        return
    top = max(students, key=lambda n: students[n]["avg"])
    low = min(students, key=lambda n: students[n]["avg"])
    print(f"أعلى متوسط: {top} ({students[top]['avg']:.2f})")
    print(f"أدنى متوسط: {low} ({students[low]['avg']:.2f})")


# ---------- 4) القائمة الرئيسية ----------

def menu():
    students = {}  # Dictionary: اسم الطالب -> بياناته
    while True:
        print("""
=========== القائمة ===========
1) إضافة طالب
2) عرض جميع الطلاب
3) أعلى وأدنى متوسط
4) خروج
===============================""")
        choice = input("اختر (1-4): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_all(students)
        elif choice == "3":
            show_top_lowest(students)
        elif choice == "4":
            print("مع السلامة! 👋")
            break
        else:
            print("اختيار غير صحيح، حاول مرة أخرى.")


if __name__ == "__main__":
    menu()
