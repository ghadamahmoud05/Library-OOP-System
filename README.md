<div align="center">

# نظام إدارة المكتبة
### Library Management System

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![OOP](https://img.shields.io/badge/Paradigm-OOP-008080?style=for-the-badge)
![Tests](https://img.shields.io/badge/Unit_Tests-13-238636?style=for-the-badge)

**البرمجة المتقدمة | خريف 2026**

</div>

---

## نبذة عن المشروع

نظام أكاديمي يحاكي إدارة المكتبات باستخدام البرمجة كائنية التوجه (OOP). تنفذ نسخة Python العمليات الأساسية للنظام، بينما تعرض نسخة Java الأصناف الأساسية ومبادئ البرمجة الشيئية للمقارنة بين اللغتين.

## وظائف النظام

- إدارة الكتب والمجلات وأقراص DVD.
- تسجيل الطلاب وأعضاء هيئة التدريس.
- إدارة الإعارة والإرجاع وحساب غرامات التأخير.
- تحديد حدود الإعارة والتحقق من توفر المواد.
- البحث بالعنوان أو المؤلف ومعالجة الاستثناءات.

## مبادئ البرمجة كائنية التوجه

| المبدأ | التطبيق |
|---|---|
| التغليف (Encapsulation) | حماية الخصائص الخاصة |
| الوراثة (Inheritance) | اشتقاق أصناف المواد والأعضاء |
| تعدد الأشكال (Polymorphism) | اختلاف مدد الإعارة والغرامات |
| التجريد (Abstraction) | الأصناف المجردة LibraryItem وMember |

## مخطط الأصناف (UML)

```mermaid
classDiagram
    LibraryItem <|-- Book
    LibraryItem <|-- Magazine
    LibraryItem <|-- DVD
    Member <|-- Student
    Member <|-- Teacher
    Library *-- Catalog
    Catalog o-- LibraryItem
    Library o-- Member
    Loan --> LibraryItem
    Loan --> Member
```

## قواعد الإعارة

| المادة | مدة الإعارة | الغرامة اليومية |
|---|---:|---:|
| الكتاب | 14 يومًا | 0.50 |
| المجلة | 7 أيام | 0.25 |
| DVD | 3 أيام | 2.00 |

الحد الأقصى لغرامة DVD هو 20.00.

| العضو | حد الإعارات | معامل الغرامة |
|---|---:|---:|
| الطالب | 3 | 100% |
| عضو هيئة التدريس | 5 | 50% |

## هيكل المشروع

```text
Library-OOP-System/
├── Library_py+java/
│   ├── Documentation/
│   ├── Java/
│   │   └── Main.java
│   └── Python/
│       ├── library_system.py
│       └── test_library.py
└── README.md
```

## طريقة التشغيل

### Python

```bash
cd "Library_py+java/Python"
python library_system.py
```

### الاختبارات

من داخل مجلد Python:

```bash
python test_library.py
```

يتضمن المشروع 13 اختبارًا آليًا تغطي التجريد والتغليف والغرامات والإعارة والإرجاع والبحث والاستثناءات.

### Java (JDK 11+)

من المجلد الرئيسي:

```bash
cd "Library_py+java/Java"
java Main.java
```

## ملفات المشروع والتوثيق

| الملف | الرابط |
|---|---|
| تنفيذ Python | [عرض الكود](Library_py%2Bjava/Python/library_system.py) |
| الاختبارات | [عرض الاختبارات](Library_py%2Bjava/Python/test_library.py) |
| تنفيذ Java | [عرض الكود](Library_py%2Bjava/Java/Main.java) |
| التوثيق الأكاديمي | [عرض التوثيق](Library_py%2Bjava/Documentation/) |

## إعداد المشروع

- غادة محمود الهمالي
- تقوى عزالدين الهمالي

**المقرر:** البرمجة المتقدمة — خريف 2026

---

<div align="center">

مشروع أكاديمي في البرمجة كائنية التوجه — 2026

</div>
