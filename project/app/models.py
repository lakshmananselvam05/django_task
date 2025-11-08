from django.db import models

# Create your models here.
#orm query

class Employee(models.Model):
    Employee_name = models.CharField()
    age = models.IntegerField()
    Email_address = models.CharField(unique=True)
    Date_of_join = models.DateField()

    def __str__(self):
        return self.Employee_name
    
class Product(models.Model):
   Product_Name = models.CharField()
   Brand_Name = models.CharField(choices=[('mobile','vivo'),('sliper','vkc'),('bike','bmw')])
   Price=models.PositiveIntegerField()
   Manufacturing_Date=models.DateField(auto_now_add=True)

   def __str__(self):
       return self.Product_Name
   
class Book(models.Model):
    Book_Title = models.CharField()
    Author_Name =models.CharField()
    Genre =models.CharField(choices=[('g','Advaenture'),('g','Dystopins fiction'),('g','tragedy')])
    Published_Year= models.IntegerField()

    def __str__(self):
        return self.Book_Title
    
class Movie(models.Model):
     Movie_Title = models.CharField()
     Director_Name = models.CharField()
     Date = models.DateField(null=True,blank=True)
     Language = models.CharField(default='English')

     def __str__(self):
        return self.Movie_Title

class Student(models.Model):
       name =models.CharField()
       age = models.PositiveIntegerField()
       Email_Address = models.CharField()
       Date_of_Birth = models.DateField()

       def __str__(self):
         return self.name




