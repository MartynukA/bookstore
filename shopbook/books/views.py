from decimal import Decimal
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Book, Category, Order, OrderItem  # припускаю ці моделі
from .forms import OrderForm

CART_SESSION_KEY = "cart"

def _get_cart(request):
    return request.session.get(CART_SESSION_KEY, {})

def _save_cart(request, cart):
    request.session[CART_SESSION_KEY] = cart
    request.session.modified = True

def index(request):
    categories = Category.objects.all()
    books = Book.objects.all()
    return render(request, 'books/index.html', {'categories': categories, 'books': books})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/book_detail.html', {'book': book})

def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    # Якщо у Book FK називається інакше — скажіть, виправлю фільтр
    books = Book.objects.filter(category=category)
    return render(request, 'books/category_detail.html', {'category': category, 'books': books})

def cart_add(request, pk):
    if request.method != "POST":
        return redirect('book_detail', pk=pk)
    book = get_object_or_404(Book, pk=pk, is_available=True)
    cart = _get_cart(request)
    qty = int(request.POST.get("quantity", 1))
    if qty < 1:
        qty = 1
    current = cart.get(str(book.pk), 0)
    # Cap by stock
    cart[str(book.pk)] = min(book.stock, current + qty)
    _save_cart(request, cart)
    return redirect('cart_detail')

def cart_remove(request, pk):
    cart = _get_cart(request)
    cart.pop(str(pk), None)
    _save_cart(request, cart)
    return redirect('cart_detail')

def cart_detail(request):
    cart = _get_cart(request)
    items = []
    total = Decimal("0.00")
    for book_id, qty in cart.items():
        book = get_object_or_404(Book, pk=book_id)
        line_total = book.price * qty
        items.append({"book": book, "quantity": qty, "line_total": line_total})
        total += line_total
    return render(request, "books/cart.html", {"items": items, "total": total})

@transaction.atomic
def checkout(request):
    cart = _get_cart(request)
    if not cart:
        return redirect('cart_detail')

    # Build summary for display
    items = []
    total = Decimal("0.00")
    books = {}
    for book_id, qty in cart.items():
        book = get_object_or_404(Book, pk=book_id)
        books[book.pk] = book
        line_total = book.price * qty
        items.append({"book": book, "quantity": qty, "line_total": line_total})
        total += line_total

    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            # Stock validation
            for book_id, qty in cart.items():
                book = books[int(book_id)]
                if not book.is_available or book.stock < qty:
                    form.add_error(None, f"Недостатньо на складі: {book.title}")
                    return render(request, "books/checkout.html", {"form": form, "items": items, "total": total})

            order = Order.objects.create(
                full_name=form.cleaned_data["full_name"],
                phone=form.cleaned_data["phone"],
                email=form.cleaned_data.get("email"),
                address=form.cleaned_data["address"],
            )
            for book_id, qty in cart.items():
                book = books[int(book_id)]
                OrderItem.objects.create(
                    order=order,
                    book=book,
                    quantity=qty,
                    price=book.price,
                )
                # Deduct stock
                book.stock -= qty
                if book.stock <= 0:
                    book.stock = 0
                    book.is_available = False
                book.save()

            # Clear cart
            _save_cart(request, {})
            return redirect('order_success', order_id=order.pk)
    else:
        form = OrderForm()

    return render(request, "books/checkout.html", {"form": form, "items": items, "total": total})

def order_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    return render(request, "books/order_success.html", {"order": order})