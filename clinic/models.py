from django.db import models

# Models based on provided ERD

class Patient(models.Model):
    # patient_id is implicit AutoField primary key
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    sex = models.CharField(max_length=10)
    phone_number = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} ({self.id})"


class Doctor(models.Model):
    # doctor_id implicit
    name = models.CharField(max_length=100)
    speciality = models.CharField(max_length=100)

    def __str__(self):
        return f"Dr. {self.name} - {self.speciality}"


class Appointment(models.Model):
    # appointment_id implicit
    date = models.DateField()
    time = models.CharField(max_length=20)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')

    def __str__(self):
        return f"Appointment {self.id} on {self.date} at {self.time}"
