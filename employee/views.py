from django.db.models import Q
from django.shortcuts import render,redirect

from employee.forms import EmployeeForm
from employee.models import Employee
from django.views import View


# Create your views here.
# FUNCTION BASED
# def home(request):
#     return render(request, 'home.html')

#CLASS BASED
class Home(View):
    def get(self, request):
        return render(request, 'home.html')


# CLASS BASED
class Addemployee(View):
    def get(self, request):
        form_instance=EmployeeForm()
        context={'form':form_instance}
        return render(request, 'addemployee.html',context)


    # if request.method == 'POST':
    def post(self, request):
        print(request.POST)  #submitted text data
        print(request.FILES)  #submitted FILE data
        form_instance=EmployeeForm(request.POST, request.FILES)  #add request.FILES as well
        if form_instance.is_valid():

            result='Done'
            context={'result':result}

            form_instance.save()

            return render(request, 'addemployee.html', context)



# CODE TO READ ALL RECORDS AND THEN SAVING IT TO CONTEXT
class Viewemployee(View):
    def get(self, request):
        e=Employee.objects.all() #fecthing the data from the model named Book
        context={'employee':e}  #The fetched data is passed to context
        return render(request, 'viewemployee.html',context)

# CODE FOR DETAILS BUTTON
# class Details(View):
#     def get(self, request,i):
#         e=Employee.objects.get(id=i)
#         context={'employee':e}
#         return render(request, 'details.html',context)
#

# # CODE FOR DELETE BUTTON
# class Delete(View):
#     def get(self, request,i):
#         e=Employee.objects.get(id=i)
#         e.delete()
#         return redirect('employee:viewemployee')
#
# class Edit(View):
#     def get(self, request,i):
#         b=Book.objects.get(id=i)
#         form_instance=BookForm(instance=b)
#         context={'form':form_instance}
#         return render(request, 'edit.html',context)
#
#     def post(self, request,i):
#         print(request.POST)  #submitted text data
#         print(request.FILES)  #submitted FILE data
#         b=Book.objects.get(id=i)
#         form_instance=BookForm(request.POST, request.FILES,instance=b)  #add request.FILES as well
#         if form_instance.is_valid():
#             form_instance.save()
#             return redirect('books:viewbooks')
#
# class Search(View):
#     def get(self, request):
#         query=request.GET['q']
#         print(query)
#         b=Book.objects.filter(Q(title__icontains=query) |
#                              Q(author__icontains=query) |
#                              Q(price__icontains=query) |
#                              Q(pages__icontains=query) |
#                              Q(language__icontains=query))
#         context={'books':b}
#         return render(request, 'search.html',context)