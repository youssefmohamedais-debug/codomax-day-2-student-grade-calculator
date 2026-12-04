# 🎓 Student Grade Calculator | حاسبة درجات الطلاب

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Level](https://img.shields.io/badge/Level-Beginner-brightgreen)
![License](https://img.shields.io/badge/License-MIT-green)

مشروع Python مصغّر للمبتدئين — برنامج يدير درجات الطلاب ويحسب المتوسط والتقدير.

---

## ✨ المميزات

- ➕ إضافة طالب مع درجاته في عدة مواد
- 📊 حساب المتوسط وتحويله إلى تقدير (A / B / C / D / F)
- 🏆 عرض أعلى وأدنى متوسط بين الطلاب
- 📋 عرض قائمة بجميع الطلاب ونتائجهم
- 🛡️ التحقق من صحة المدخلات (أرقام فقط، درجات بين 0 و 100)

## 🧠 المفاهيم المطبّقة

| المفهوم | أين استُخدم |
|---|---|
| المتغيرات | تخزين الأسماء والدرجات |
| الشروط (`if/elif/else`) | تحديد التقدير بناءً على المتوسط |
| الحلقات (`while`, `for`) | القائمة الرئيسية + إدخال المواد |
| الدوال | `calc_grade`, `student_average`, `add_student`... |
| القوائم (`list`) | تخزين درجات المواد |
| القواميس (`dict`) | ربط كل طالب ببياناته |

---

## 🚀 التشغيل على Google Colab

1. افتح [colab.research.google.com](https://colab.research.google.com)
2. **File ← Upload notebook** واختر `student_grade_calculator_colab.ipynb`
3. **Runtime ← Run all** ثم اتبع القائمة في الأسفل

## 💻 التشغيل محلياً

```bash
python student_grade_calculator.py
```

---

## 📸 مثال على التشغيل

```
=========== القائمة ===========
1) إضافة طالب
2) عرض جميع الطلاب
3) أعلى وأدنى متوسط
4) خروج
===============================
اختر (1-4): 1
اسم الطالب: سارة
عدد المواد: 3
درجة المادة 1: 90
درجة المادة 2: 85
درجة المادة 3: 95
تمت إضافة سارة | المتوسط: 90.00 | التقدير: A (ممتاز)
```

---

## 📄 الرخصة

هذا المشروع متاح تحت رخصة [MIT](LICENSE).

---
<div align="center">صُنع بـ ❤️ لأغراض تعليمية 🚀</div>
