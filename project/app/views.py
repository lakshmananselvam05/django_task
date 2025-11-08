from django.shortcuts import render,redirect,HttpResponse # pyright: ignore[reportMissingModuleSource]
from .models import *

# Create your views here.

def employee_display(request):
    Employee_data=Employee.objects.all()
    if request.method=="POST":
        name=request.POST.get('name')
        age=request.POST.get('age')
        emiladdress=request.POST.get('mail')
        dataofjoin=request.POST.get('dob')
        Employee.objects.create( Employee_name=name,age=age, Email_address=emiladdress, Date_of_join= dataofjoin)
    return render(request,'employe.html',{'emp_data':Employee_data})

def employee_delete(request,em_id):
    em=Employee.objects.get(id=em_id)
    print(em)
    em.delete()
    return redirect('emp')
def employe_edit(request,em_id):
    em=Employee.objects.get(id=em_id)
    if request.method=="POST":
        em.Employee_name=request.POST.get('name')
        em.age=request.POST.get('age')
        em.Email_address=request.POST.get('mail')
        em.Date_of_join=request.POST.get('dob')
        em.save()
        return redirect('emp')
    return render(request,'employe_edit.html',{'emp_data':em})


#----------------------------------------------------------------------------------
def prodcut_details(request):
    prodcut_data=Product.objects.all()
    if request.method=="POST":
       pro_name=request.POST.get('name')
       brand_name=request.POST.get('brand')
       Price=request.POST.get('price')
       manufacdata=request.POST.get('mdata')
       Product.objects.create(Product_Name=pro_name, Brand_Name = brand_name, Price=Price,Manufacturing_Date= manufacdata)
    return render(request,'prodcut.html',{'prod':prodcut_data})

def prodcut_delete(request,pro_id):
    pro=Product.objects.get(id=pro_id)
    print(pro)
    pro.delete()
    return redirect('pro')

def prodcut_edit(request,em_id):
    pro=Product.objects.get(id=em_id)
    if request.method=="POST":
        pro.Product_Name=request.POST.get('name')
        pro.Brand_Name=request.POST.get('brand')
        pro.Price=request.POST.get('price')
        pro.Manufacturing_Date=request.POST.get('mdata')
        pro.save()
        return redirect('pro')
    return render(request,'prodcut_edit.html',{'prod':pro})

#------------------------------------------------------------------------------------>

def Book_details(request):
    Book_data=Book.objects.all()
    if request.method=="POST":
        booktitle=request.POST.get('title')
        author=request.POST.get('authorname')
        ganre=request.POST.get('ganre')
        publ_year=request.POST.get('year')
        Book.objects.create(Book_Title= booktitle,Author_Name= author,Genre=ganre,Published_Year=publ_year)
    return render(request,'book.html',{'books':Book_data})
#------------------------------------------------------------------------------------>

def movie_details(request):
    movie_data=Movie.objects.all()
    if request.method=="POST":
        MovieTitle=request.POST.get('title')
        Directorname=request.POST.get('name')
        date=request.POST.get('date')
        langu=request.POST.get('langu')
        Movie.objects.create( Movie_Title= MovieTitle,Director_Name= Directorname, Date=date, Language=langu)
    return render(request,'movie.html',{'movies':movie_data})

#------------------------------------------------------------------------------------>

def studend_details(request):
    student_data=Student.objects.all()
    if request.method=="POST":
        stud_name=request.POST.get('name')
        age=request.POST.get('age')
        Email=request.POST.get('mail')
        dob=request.POST.get('dob')
        Student.objects.create(name= stud_name, age=age, Email_Address=Email,Date_of_Birth= dob)
    return render(request,'student.html',{'students':student_data})



