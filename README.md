نظام إدارة المكتبة
Library Management System
مشروع البرمجة كائنية التوجه (OOP)
Python
Java
OOP
Tests
مقرر البرمجة المتقدمة | خريف 2026
01 | نبذة عن المشروع
نظام برمجي لإدارة المكتبات، صُمم بهدف تطبيق
المفاهيم الأساسية للبرمجة كائنية التوجه
(Object-Oriented Programming)، باستخدام
لغتي Python وJava.
يحاكي النظام العمليات الأساسية داخل المكتبة،
بما يشمل إدارة المواد والأعضاء والإعارة
والإرجاع وحساب غرامات التأخير.
02 | أهداف المشروع
تطبيق المبادئ الأربعة للبرمجة كائنية التوجه.
تصميم نظام قابل للتوسع والصيانة.
تنظيم العلاقات بين الأصناف البرمجية.
معالجة الأخطاء والاستثناءات.
المقارنة بين تطبيق المفاهيم في Python وJava.
التحقق من صحة النظام باستخدام الاختبارات الآلية.
03 | وظائف النظام
إدارة الكتب والمجلات وأقراص DVD.
تسجيل الطلاب وأعضاء هيئة التدريس.
إدارة عمليات الإعارة والإرجاع.
حساب غرامات التأخير تلقائيًا.
تحديد الحد الأقصى للإعارات لكل عضو.
البحث عن المواد بالعنوان أو المؤلف.
التحقق من توفر المواد.
معالجة الاستثناءات البرمجية.
04 | مفاهيم البرمجة كائنية التوجه
المفهوم التطبيق داخل المشروع
التغليف (Encapsulation) حماية البيانات باستخدام الخصائص الخاصة
الوراثة (Inheritance) اشتقاق أصناف المواد والأعضاء
تعدد الأشكال (Polymorphism) اختلاف مدة الإعارة وحساب الغرامات
التجريد (Abstraction) استخدام الأصناف المجردة LibraryItem وMember
05 | مخطط الأصناف (UML)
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

    class LibraryItem {
        <<abstract>>
        +describe()
        +calculate_fine()
        +loan_period_days()
        +daily_fine()
    }

    class Member {
        <<abstract>>
        +can_borrow()
        +max_loans()
        +fine_factor()
    }

    class Library {
        +add_item()
        +register_member()
        +borrow_item()
        +return_item()
        +search()
    }

    class Catalog {
        +add()
        +find_by_id()
        +search()
    }

    class Loan {
        +days_late()
        +close()
    }
06 | العلاقات بين الأصناف
العلاقة الأصناف المرتبطة
الوراثة (Inheritance) المواد والأعضاء مع الأصناف الأساسية
التركيب (Composition) Library وCatalog
التجميع (Aggregation) Catalog وLibraryItem
التجميع (Aggregation) Library وMember
الارتباط (Association) Loan مع Member وLibraryItem
07 | قواعد الإعارة والغرامات
أنواع المواد
نوع المادة مدة الإعارة الغرامة اليومية
الكتاب 14 يومًا 0.50
المجلة 7 أيام 0.25
DVD 3 أيام 2.00
الحد الأقصى لغرامة DVD هو 20.00.
أنواع الأعضاء
نوع العضو الحد الأقصى للإعارات نسبة الغرامة
الطالب 3 100%
عضو هيئة التدريس 5 50%
08 | التقنيات المستخدمة
التقنية الاستخدام
Python التنفيذ الأساسي للنظام
Java تطبيق الأصناف الأساسية ومقارنة مفاهيم OOP
unittest الاختبارات الآلية
UML نمذجة الأصناف والعلاقات
GitHub إدارة ملفات المشروع وعرضها
09 | هيكل المشروع
Library-OOP-System/
│
├── Library_py+java/
│   ├── Documentation/
│   │   └── README.md
│   │
│   ├── Java/
│   │   └── Main.java
│   │
│   └── Python/
│       ├── library_system.py
│       └── test_library.py
│
└── README.md
10 | طريقة التشغيل
تشغيل نسخة Python
cd "Library_py+java/Python"
python library_system.py
تشغيل الاختبارات
من داخل مجلد Python:
python test_library.py
تشغيل نسخة Java
يتطلب التشغيل JDK 11 أو أحدث.
cd "Library_py+java/Java"
java Main.java
11 | الاختبارات البرمجية
يتضمن المشروع 13 اختبارًا آليًا بلغة Python،
تغطي مجموعة من الحالات، منها:
التحقق من الأصناف المجردة.
حماية البيانات والتغليف.
حساب غرامات التأخير.
التحقق من توفر المواد.
حدود الإعارة للطلاب والمدرسين.
عمليات الإرجاع.
البحث عن المواد.
معالجة الاستثناءات.
12 | ملفات المشروع
الملف الرابط
كود Python عرض الكود
اختبارات Python عرض الاختبارات
كود Java عرض الكود
التوثيق عرض المجلد
13 | إعداد المشروع
اسم الطالبة الرقم الدراسي
غادة محمود الهمالي 23142013
تقوى عزالدين الهمالي 23142014
المقرر الدراسي: البرمجة المتقدمة
الفصل الدراسي: خريف 2026
مشروع أكاديمي في البرمجة كائنية التوجه
Library Management System — 2026
