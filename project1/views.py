from django.http import HttpResponse,HttpResponseRedirect
from django.shortcuts import render
from product.models import Pdata


def home(request):
    return render(request,'home.html')
def about(request):
    x={
        "num1":[10,20,30,40,50],
        "name":"tom",
        "ans":1,
        "num2":55,
        "name2":["mark","mathew","luke"]
        }
    context = { 
        'title': 'About Us',
        'team_members': ['Alice', 'Bob', 'Charlie','Shain'],
        'description': 'We are a team of passionate developers building awesome web applications using Django.'
    }
    return render(request,'about.html',context)
def page1(request):
    return render(request,'home.html')

def contact(request):
    firstname = request.POST.get('firstName', '')  # from name="firstName"
    lastname = request.POST.get('lastName', '')   # from name="lastName"
    gender = request.POST.get('gender')
    full_name = firstname + " " + lastname
    data = {
        'firstname': firstname,
        'lastname': lastname,
        'full_name': full_name,
        'gender': gender
    }
    return render(request, 'contact.html', data)
def login(request):
    fullname= None
    firstName=request.GET.get('firstName')
    lastName=request.GET.get('lastName')
    gender=request.GET.get('gender')
    # fullname= firstName +" "+lastName
    if firstName and lastName:
        fullname = firstName + " " + lastName
    data1={
        "firstName":firstName,
        "lastName":lastName,
        "fullname":fullname,
        "gender":gender,
    }
    return render(request,'login.html',data1)
def blog(request):
    return render(request,'blog.html')
# def review(request):
#     return render(request,)
def data(request):
    form= Pdata.objects.all()
    datas={
        'fdata':form
    }
    return render(request,'data.html',datas)
def form1(request):
    if request.method == 'POST':
        cname = (request.POST['cname'])
        pname = (request.POST['pname'])
        sname = (request.POST['sname'])
        
        form = Pdata(cname=cname,pname=pname,sname=sname)
        form.save()
    return render(request,'form.html')
def edit(request,id):
    editData= Pdata.objects.get(id=id)
    if request.method == 'POST':
        editData= Pdata.objects.get(id=id)
        editData.cname = (request.POST['cname'])
        editData.pname = (request.POST['pname'])
        editData.sname = (request.POST['sname'])
        editData.save()
        return HttpResponseRedirect('/data?result=update succesfull')
    else:
        return render(request,'edit.html',{'id':id,'cname':editData.cname,'pname':editData.pname,'sname':editData.sname})
# def editform(request):
#     return render(request,'editform.html')     

#  this function will delete
def delete(request,id):
    # if request.method == 'POST':
        di = Pdata.objects.get(id=id)
        di.delete()
        return HttpResponseRedirect('/data?result=delete succesfull')