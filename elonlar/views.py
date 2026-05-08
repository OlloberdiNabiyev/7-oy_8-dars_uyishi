from django.contrib import messages
from django.http import HttpRequest
from django.shortcuts import redirect, render,get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ElonForm, CategoryForm,CommentForm
from .models import Elon, Category,Comment,ElonMark
from django.core.paginator import Paginator


def home(request):
    categories = Category.objects.all()

    if request.GET.get('elons'):
        elons = []
        elonmarks = ElonMark.objects.filter(user=request.user)
        for elonmark in elonmarks:
            elons.append(elonmark.elon)
    else:
        elons = Elon.objects.all()
        if request.user.is_authenticated:
            for elon in elons:
                res = elon.elonmarks.filter(user=request.user).exists()
                if res:
                    elon.like = True

    paginator = Paginator(elons, 1)
    page = paginator.get_page(request.GET.get('page',1))

    context = {
        'categories':categories,
        'page':page
    }

    return render(request, 'index.html',context)

def detail_elon(request, id):
    elon = Elon.objects.get(id=id)
    comments = elon.comment_set.all().order_by('-id')

    context = {
        'elon':elon,
        'comments':comments
    }

    return render(request, 'detail_elon.html',context)

def filter_category(request,category_id):
    categories = Category.objects.all()
    elons = Elon.objects.filter(category_id=category_id)

    context = {
        'elons':elons,
        'categories':categories,
    }

    return render(request,'index.html',context)

def add_category(request: HttpRequest):
    if request.user.is_staff:

        if request.method == 'POST':
            form = CategoryForm(data=request.POST)
            if form.is_valid():
                form.save()
                messages.success(request,'Category muvaffaqiyatli qoshildi')
                return redirect('home')
        form = CategoryForm()
        context = {
            'form':form,
        }
    else:
        return redirect('home')

    return render(request,'add.html',context)

def add_elon(request:HttpRequest):
    if request.user.is_staff:

        if request.method == 'POST':
            form = ElonForm(data=request.POST,files=request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request,'Elon muvaffaqiyatli qoshildi')
                return redirect('home')
        form = ElonForm()
        context = {
            'form':form,
        }
    else:
        return redirect('home')

    return render(request,'add.html',context)

def update_elon(request:HttpRequest,id:int):
    if request.user.is_staff:

        elon = Elon.objects.get(id=id)
        if request.method == 'POST':
            form = ElonForm(data=request.POST,files=request.FILES,instance=elon)
            if form.is_valid():
                form.save()
                messages.success(request,'Elon muvaffaqiyatli yangilandi')
                return redirect('detail', id=elon.id)
            
        else:
            form = ElonForm(instance=elon)
        context = {
            'form':form,
        }

    else:
        return redirect('home')
    return render(request,'add.html',context)

def delete_elon(request,id:int):
    if request.user.is_staff:

        elon = Elon.objects.get(id=id)
        if request.method == 'POST':
            elon.delete()
            messages.success(request,'Elon muvaffaqiyatli ochirildi')
            return redirect('home')
        
    else:
        return redirect('home')
    return render(request,'confirm.html',{'elon':elon})

def category_list(request):
    categories = Category.objects.all()
    context = {
        'categories':categories,
    }
    return render(request,'category_list.html',context)

def category_update(request:HttpRequest,id:int):
    if request.user.is_staff:
        category = Category.objects.get(id=id)
        if request.method == 'POST':
            form = CategoryForm(data=request.POST,instance=category)
            if form.is_valid():
                category = form.save()
                messages.success(request,'Category muvaffaqiyatli yangilandi')
                return redirect('category_list')
            
        else:
            form = CategoryForm(instance=category)
        context = {
            'form':form,
        }

    else:
        return redirect('home')
    return render(request,'add.html',context)

def category_delete(request,id:int):
    if request.user.is_staff:
        category = Category.objects.get(id=id)
        if request.method == 'POST':
            category.delete()
            messages.warning(request,'Category muvaffaqiyatli ochirildi')
            return redirect('category_list')
        
    else:
        return redirect('home')
    return render(request,'confirm_category.html',{'category':category})

@login_required(login_url='home')
def add_comment(request:HttpRequest):
    if request.user.is_superuser:
        if request.method == 'POST':
            form = CommentForm(data=request.POST)
            if form.is_valid():
                form.save()
                messages.success(request,'Comment muvaffaqiyatli qoshildi')
                return redirect('home')
    else:
        return redirect('home')
    
    return render(request,'detail_elon.html')

@login_required(login_url='home')
def delete_comment(request,id:int):
    comment = get_object_or_404(Comment,id=id)

    if comment.user == request.user or request.user.is_superuser:
        comment.delete()
        messages.warning(request,'Comment muvaffaqiyatli ochirildi')
    return redirect('home')

@login_required(login_url='home')
def update_comment(request: HttpRequest,id:int):
    comment = get_object_or_404(Comment,id=id)

    if comment.user == request.user:
        if request.method == 'POST':
            form = CommentForm(data=request.POST,instance=comment)
            if form.is_valid():
                comment.save()
                messages.success(request,'Comment muvaffaqiyatli yangilandi')
                return redirect('detail',id=comment.elon.id)
            
        else:
            form = CommentForm(instance=comment)
        context = {
            'form':form
        }
    else:
        return redirect('home')
    
    return render(request,'add.html',context)

@login_required(login_url='home')
def save_elon(request,id):
    elon = get_object_or_404(Elon,id=id)
    elonmark,created = ElonMark.objects.get_or_create(elon=elon,user=request.user)

    if created:
        messages.success(request,'Elon muvaffaqiyatli saqlandi')
    if not created:
        elonmark.delete()
        messages.warning(request,'Elon saqlashdan ochirildi')
    return redirect('home')
