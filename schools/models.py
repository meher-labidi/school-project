from django.db import models

class School(models.Model):
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=500)
    student_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

class SchoolDocument(models.Model):
    school = models.ForeignKey(School, related_name="documents", on_delete=models.CASCADE)
    file = models.FileField(upload_to="school_documents/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.school.name} - {self.file.name}"
