from django.db import models

"""класс документ """
class Document(models.Model):
    series = models.CharField(max_length=10)
    number = models.CharField(max_length=20)
    issue_date = models.DateField()
    issued_by = models.CharField(max_length=255)

"""класс гость с внешним ключом Document """
class Guest(models.Model):
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    birth_date = models.DateField()
    document = models.ForeignKey(Document, on_delete=models.CASCADE)
    discount = models.DecimalField(max_digits=5, decimal_places=2)

class Category(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()

class Item(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

"""класс Оснощение с внешними ключами Category, Item"""
class Equipment(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)

"""класс Гость с внешним ключом Документ"""
class Guest(models.Model):
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    birth_date = models.DateField()
    document = models.ForeignKey(Document, on_delete=models.CASCADE)
    discount = models.DecimalField(max_digits=5, decimal_places=2)

"""класс Номер с внешним ключом Category"""
class Room(models.Model):
    floor = models.IntegerField()
    rooms_count = models.IntegerField()
    beds_count = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

"""класс Бронирование с внешними ключами Гость и Номер"""
class Booking(models.Model):
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    total_cost = models.DecimalField(max_digits=10, decimal_places=2)
    is_paid = models.BooleanField(default=False)

class Service(models.Model):
    name = models.CharField(max_length=100)
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()

"""класс ОказаниеУслуг с внешними ключами Бронирование и Услуга"""
class ServiceProvision(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    service_date = models.DateField()



