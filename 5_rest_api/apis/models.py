from django.db import models


class School(models.Model):
    name = models.CharField(max_length=255, unique=True)
    abbreviation = models.CharField(max_length=10)
    address = models.TextField()

    def __str__(self):
        return f"{self.name}"


class Classroom(models.Model):
    school = models.ForeignKey(
        School, on_delete=models.CASCADE, related_name="classrooms"
    )
    year = models.IntegerField()
    section = models.IntegerField()

    def __str__(self):
        return f"{self.year}/{self.section}"


class Teacher(models.Model):
    GENDER_CHOICES = [("M", "Male"), ("F", "Female")]
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    classrooms = models.ManyToManyField(Classroom, related_name="teachers")

    def __str__(self):
        return f"T. {self.first_name}"


class Student(models.Model):
    GENDER_CHOICES = [("M", "Male"), ("F", "Female")]
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    classroom = models.ForeignKey(
        Classroom, on_delete=models.CASCADE, related_name="students"
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
