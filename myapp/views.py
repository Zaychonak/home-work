from django.shortcuts import render, redirect
from .models import Product,  Category, Likes, Otsiv
from django.db.models import Q

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpResponse
    
from django.core.mail import send_mail
from django.db.models import Q

from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.urls import reverse
from django.conf import settings
from django.contrib.auth.tokens import default_token_generator


def admin_access(func):

    def wrapper(request, *args, **kwargs):
        if request.user.is_staff:
            return func(request, *args, **kwargs)
        return HttpResponse('Permission denider', status=403)
    return wrapper


def register(request):
    if request.method == 'POST':
        data = request.POST

        user = User.objects.filter(username = data['username']).exists()

        if not data['username'] or not data['password1'] or not data['password2']:
            return render(request, 'register.html', {'error' : 'All inputs are required'})
        
        if data['password1'] != data['password2']:
            return render(request, 'register.html', {'error' : 'Password does not match!'})

        if user:
            return render(request, 'register.html', {'error' : 'Username alrady exists'})

        user = User.objects.create_user(
            username=data.get('username'),
            password=data.get('password1'),
            is_active=False,
            # email=data['email']
            )

        # token = default_token_generator.make_token(user)
        # uid = urlsafe_base64_encode(force_bytes(user.id))

        # verification_url = request.build_absolute_uri(
        #     reverse(
        #         'activate',
        #         kwargs={
        #             'uidb64' : uid,
        #             'token' : token
        #         }
        #     )
        # )
        # send_mail(
        #     subject='Email confirmation',
        #     message=(
        #         f'Hello ({user.username})\n\n',
        #         f'Click here {verification_url} in activate your account'
        #     ),
        #     from_email=settings.EMAIL_HOST_USER,
        #     recipient_list=[user.email],
        #     fail_silently=True
        # )

        # return render( request, 'email_sent.html')
    return render(request, 'register.html')

def activate(request, uidb64, token):

    try:
        uid = force_bytes(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except Exception as e:
        print('Error', e)
        user = None

    if user and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        return redirect('login_user')
    return HttpResponse('<h1>Token is not valid </h1>')


def login_user(request):

    if request.method == 'POST':
        data = request.POST

        username = data.get('username', '')
        password = data.get('password', '')



        if not username or not password:
            return render(request, 'login.html', context={'error' : 'Pleas input all!!!'})

        user = authenticate(request, username=username, password=password)


        if user is not None:
            login(request, user=user)
            return redirect('home')
    return render(request, 'login.html')



def logout_user(request):
    logout(request)
    return redirect('login_user')


def home(request):
    product = Product.objects.all()[:8]
    category = Category.objects.all()[:4]
    return render(request, 'home.html', context={'product' : product, 'category' : category})



def create_category(request):
    if request.method == 'POST':
        date = request.POST
        category = Category(
                    name = date['name'],
                    images = request.FILES.get('photo')

                )
        category.save()

        return redirect('home')
    return render(request, 'create_category.html')



def update_category(request, pk):
    category = Category.objects.get(pk=pk)
    if request.method == 'POST':
        date = request.POST
        category.name = date.get('name', ''),
        category.images = request.FILES.get('photo')
        
        category.save()

        return redirect('home')
    return render(request, 'upadate_category.html', context={'category' : category})

@login_required(login_url='login')
def profile(request):

    user_product = Product.objects.filter(user = request.user)

    return render(request, 'profile.html', context={'user_product' : user_product})


# @login_required(login_url='login')
# def create_product(request):
#     if request.method == 'POST':
#         data = request.POST
#         category = Category.objects.get(pk=data.get('category', ''))
#         new = 'new_pro' in data
#         product = Product(
#                     user = request.user,
#                     name = data.get('name', ''),
#                     price = data.get('price', ''),
#                     category = category,
#                     images = request.FILES.get('photo'),
#                     new_pro = new
#                 )
#         product.save()
    
#         return redirect('profile')
#     category_l = Category.objects.all()

#     return render(request, 'create_product.html', context={'category_l': category_l})


from django.views.generic import CreateView
from django.urls import reverse_lazy


class ProductCreateView(CreateView):
    model = Product
    fields = [
        'name',
        'price',
        'images',
        'new_pro'
    ]
    template_name = 'create_product.html'
    success_url = reverse_lazy('home')

@login_required(login_url='login')
def update_product(request, pk):
    product = Product.objects.get(pk=pk)
    if request.method == 'POST':
        data = request.POST
        category = Category.objects.get(pk=data.get('category', ''))
        new = 'new_pro' in data
        product.user = request.user
        product.name = data['name']
        product.price = data['price']
        product.category = category
        product.images = request.FILES.get('photo')
        product.new_pro = new

        if request.FILES.get('photo'):
            product.photo = request.FILES.get('photo')
        product.save()
    
        return redirect('profile')
    category_l = Category.objects.all()
    return render(request, 'update_product.html', context={'category_l': category_l})


@login_required(login_url='login')
def delete_product(request, pk):
    product = Product.objects.get(pk=pk)
    product.delete()
    return redirect('user_products')

def user_products(request):
    products = Product.objects.filter(user = request.user)
    return render(request, 'user_products.html', context={'products': products})




def show_all_categories(request):
    category = Category.objects.all()
    return render(request, 'show_all_categories.html', context={'category' : category})


def show_categories(request, pk):
    category = Category.objects.get(pk=pk)
    products = Product.objects.filter(category=category)
    return render(request, 'show_categories.html', context={'products': products, 'category' : category})


def show_all_products(request):
    products = Product.objects.all()
    return render(request, 'show_all_products.html', context={'products': products})


def see_pro(request, pk):
    products = Product.objects.get(id = pk)
    return render(request, 'show_products.html', context={'products': products})

def product(request, pk):
    category = Category.objects.get(id=pk)
    products = Product.objects.filter(category=category)
    
    return render(request, 'product.html', context={'products': products, 'category': category})

@login_required(login_url='login')
def likes(request, pk):
    if request.method == 'POST':
        data = request.POST
        product = Product.objects.get(id = pk )

        if Likes.objects.filter(user = request.user).exists():
            like_product = Likes.objects.get(user=request.user)
        else:
            like_product = Likes.objects.create(user=request.user)

        if product in like_product.product_like.all():
            like_product.product_like.remove(product)
        else:
            like_product.product_like.add(product)
    return redirect('home')


@login_required(login_url='login')
def show_products(request, pk):
    products = Product.objects.get(id = pk)

    if request.method == 'POST':
        data = request.POST
        name = data.get('name', '')
        comment = data.get('comment', '')
        stars = data.get('stars', '5')

        if name:
            Otsiv.objects.create(
                product = products,
                user = request.user,
                name = name,
                comment = comment,
                stars = int(stars)
            )
        return redirect('show_products', pk=pk)

    otsiv = Otsiv.objects.filter(product = products)


    return render(request, 'show_products.html', context={'products': products, 'otsiv' : otsiv})



def get_product(request):
    query = request.GET.get('q')
    product = Product.objects.all()
    category = Category.objects.all()

    if query:
            product = Product.objects.filter(Q(name__icontains=query))

    return render(request, 'home.html', context={'product' : product, 'category' : category})


