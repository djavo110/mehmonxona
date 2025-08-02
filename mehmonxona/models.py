from django.db import models

# Create your models here.
class room_type(models.Model):
    title = models.CharField(max_length=60)

    def __str__(self):
        return self.title


class room_size(models.Model):
    title = models.CharField(max_length=60)
    dic = models.TextField()

    def __str__(self):
        return self.title
    
class employee(models.Model):
    name = models.CharField(max_length=40)
    surname = models.CharField(max_length=40)
    seria_id = models.CharField(max_length=10)
    address = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    phone = models.CharField(max_length=13)

    def __str__(self):
        return self.name
    

class rooms(models.Model):
    title = models.CharField(max_length=60)
    room_size = models.ForeignKey(room_size, on_delete=models.CASCADE)
    price = models.IntegerField()
    room_type = models.ForeignKey(room_type, on_delete=models.CASCADE)
    employee = models.ForeignKey(employee, on_delete=models.CASCADE)
    is_activ = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    
class users(models.Model):
    name = models.CharField(max_length=50)
    surname = models.CharField(max_length=30)
    seria_id = models.CharField(max_length=10, unique=True)
    phone = models.CharField(max_length=13)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
class deal(models.Model):
    user = models.ForeignKey(users, on_delete=models.CASCADE)
    room = models.ForeignKey(rooms, on_delete=models.CASCADE)
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.user} - {self.room} ({self.start_time} - {self.end_time})"
