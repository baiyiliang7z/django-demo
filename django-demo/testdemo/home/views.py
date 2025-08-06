from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, template_name="index.html")
def baidu(request):
        username = 'bai'
        book = 'python'
        books = [
            {'name':'python','price':100},
            {'name':'java','price':200},
            {'name':'c++','price':300},
        ]
        class Person:
              def __init__(self,name,age):
                    self.name = name
                    self.age = age
        
        context = {'username':username,
                'book': book,
                'books':books,
                'person':Person('bai',18),
        }
        
        return render(request, template_name="baidu.html",context=context)