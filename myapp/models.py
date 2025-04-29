from django.db import models

# Create your models here.


class Person(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()

    def __str__(self):
        return self.name

# one to one relation
class PersonDetail(models.Model):
    person = models.OneToOneField(Person, on_delete=models.CASCADE)
    address = models.CharField(max_length=200)

    def __str__(self):
        return self.person.name

# one to many relation
class Car(models.Model):
    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    price = models.IntegerField()

    def __str__(self):
        return self.person.name