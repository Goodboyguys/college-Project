from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from .models import Product
from django.contrib.auth.decorators import login_required
import json


# ---------------- PRODUCTS API ----------------

@login_required
def product_list(request):

    if request.method == "GET":

        products = Product.objects.all().values(
            'id', 'name', 'description', 'price', 'image'
        )

        return JsonResponse(list(products), safe=False)

    elif request.method == "POST":

        data = json.loads(request.body)

        product = Product.objects.create(
            name=data['name'],
            description=data['description'],
            price=data['price']
        )

        return JsonResponse({'id': product.id, 'name': product.name})


@login_required
def product_detail(request, pk):

    product = get_object_or_404(Product, pk=pk)

    if request.method == "GET":

        return JsonResponse({
            'id': product.id,
            'name': product.name,
            'description': product.description,
            'price': product.price
        })


# ---------------- AUTH ----------------

def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        first_name = request.POST.get('first_name', '')  # empty string if not entered
        last_name = request.POST.get('last_name', '')
        email = request.POST.get('email', '')

        # Create user
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            email=email
        )
        user.save()
        messages.success(request, "User registered successfully!")
        return redirect('login')  # make sure you have a login page
    return render(request, 'register.html')


def login_view(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            return redirect("base")

        else:
            messages.error(request, "Invalid email or password")

    return render(request, "login.html")


# ---------------- HOME PAGE ----------------

def base(request):

    products = Product.objects.all()

    return render(request, "base.html", {"products": products})


# ---------------- ADD TO CART ----------------

def add_to_cart(request, pk):

    product = Product.objects.get(id=pk)

    cart = request.session.get("cart", [])

    product_found = False

    for item in cart:

        if item["id"] == product.id:

            if "quantity" not in item:
                item["quantity"] = 1

            item["quantity"] += 1
            product_found = True
            break

    if not product_found:

        cart.append({
            "id": product.id,
            "name": product.name,
            "price": float(product.price),
            "image": product.image.url,
            "quantity": 1
        })

    request.session["cart"] = cart

    return redirect("cart")


# ---------------- CART PAGE ----------------

def cart(request):
    cart_items = request.session.get("cart", [])
    return render(request, "cart.html", {"cart_items": cart_items})

# ---------------- REMOVE FROM CART PAGE ----------------


def remove_from_cart(request, pk):

    cart = request.session.get("cart", [])

    for item in cart:

        if item["id"] == pk:

            if "quantity" not in item:
                item["quantity"] = 1

            item["quantity"] -= 1

            if item["quantity"] <= 0:
                cart.remove(item)

            break

    request.session["cart"] = cart

    return redirect("cart")







# ---------------- DELETE FROM CART PAGE ----------------
def delete_from_cart(request, pk):

    cart = request.session.get("cart", [])

    cart = [item for item in cart if item["id"] != pk]

    request.session["cart"] = cart

    return redirect("cart")



# ---------------- SINGUP PAGE ----------------

def signup_view(request):

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)

        return redirect("/")

    return render(request, "signup.html")



# ---------------- LOGIN PAGE ----------------

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("/")
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")


def logout_view(request):
        logout(request)
        return redirect("/")