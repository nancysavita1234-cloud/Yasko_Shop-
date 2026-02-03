from django.shortcuts import render, redirect,get_object_or_404
from .models import Inverter, Contract, Product, Cart, Order

def home(request):
    return render(request, 'home.html')


def inverter(request):
    inverters = Inverter.objects.all()
    success = False

    if request.method == "POST":
        Contract.objects.create(
            name=request.POST.get('name'),
            phone=request.POST.get('phone'),
            message=request.POST.get('message')
        )
        success = True


    return render(request, 'inverter.html', {
        'inverters': inverters,
        'success': success
    })










def shop(request):
    category = request.GET.get('category')

    if category:
        products = Product.objects.filter(category=category)
    else:
        products = Product.objects.all()

    cart_items = Cart.objects.all()
    total = sum(item.product.price * item.quantity for item in cart_items)

    # POST request check ke andar hi order create aur delete krenga
    if request.method == "POST":
        Order.objects.create(
            name=request.POST['name'],
            phone=request.POST['phone'],
            address=request.POST['address'],
            total_amount=total
        )
        Cart.objects.all().delete()  # cart clear
        return redirect('/shop/')  # page reload


    return render(request, 'Shop.html', {
        'products': products,
        'cart_items': cart_items,
        'total': total
    })





def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)
    cart, created = Cart.objects.get_or_create(product=product)
    cart.quantity += 1
    cart.save()
    return redirect('/shop/')


def minus_cart(request, id):
    product = get_object_or_404(Product, id=id)
    cart = Cart.objects.get(product=product)

    if cart.quantity > 1:
        cart.quantity -= 1
        cart.save()
    else:
        cart.delete()

    return redirect('/shop/')



def contract(request):
    success = False

    if request.method == "POST":
        Contract.objects.create(
            name=request.POST.get('name'),
            phone=request.POST.get('phone'),
            message=request.POST.get('message')
        )
        success = True

    return render(request, 'contract.html', {'success': success})


