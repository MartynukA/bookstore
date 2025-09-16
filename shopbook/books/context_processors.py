def cart_context(request):
    cart = request.session.get("cart", {})
    total_qty = sum(int(q) for q in cart.values())
    return {"cart_total_quantity": total_qty}