from .models import *

# Avval talaba yaratish (kurs va guruhsiz)
student = Student.objects.create(
    firstname="Ali",
    lastname="Valiyev",
    birth_date="2000-01-01",
    phone="901234567"
)

# Keyin kurs qo'shish
course = Course.objects.get(title="Python")
student.courses.add(course)

# Keyin guruhga qo'shish
group = Group.objects.get(title="PY-101")
student.groups.add(group)
