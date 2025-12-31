from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'food_ordering_secret_key'

# Mock Data
MENU = {
    'burgers': [
        {'id': 1, 'name': 'Classic Cheese Burger', 'price': 8.99, 'desc': 'Juicy beef patty with cheddar cheese.', 'img': 'images/burger.png'},
        {'id': 2, 'name': 'Double Bacon Deluxe', 'price': 12.99, 'desc': 'Two patties, crispy bacon, and special sauce.', 'img': 'images/burger.png'},
    ],
    'pizzas': [
        {'id': 3, 'name': 'Margherita', 'price': 10.99, 'desc': 'Fresh basil, mozzarella, and tomato sauce.', 'img': 'images/pizza.png'},
        {'id': 4, 'name': 'Pepperoni Feast', 'price': 13.99, 'desc': 'Loaded with spicy pepperoni slices.', 'img': 'images/pizza.png'},
    ],
    'drinks': [
        {'id': 5, 'name': 'Cola', 'price': 2.50, 'desc': 'Ice cold refreshing cola.', 'img': 'images/drink.png'},
        {'id': 6, 'name': 'Lemonade', 'price': 3.00, 'desc': 'Freshly squeezed lemons.', 'img': 'images/drink.png'},
    ]
}

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/menu')
def menu():
    return render_template('menu.html', menu=MENU)

@app.route('/cart')
def cart():
    cart_ids = session.get('cart', [])
    cart_items = []
    total = 0
    
    all_items = []
    for category in MENU.values():
        all_items.extend(category)
        
    for item_id in cart_ids:
        for item in all_items:
            if item['id'] == item_id:
                cart_items.append(item)
                total += item['price']
                break
                
    return render_template('cart.html', cart=cart_items, total=total)

@app.route('/add_to_cart/<int:item_id>')
def add_to_cart(item_id):
    if 'cart' not in session:
        session['cart'] = []
    session['cart'].append(item_id)
    return redirect(url_for('menu'))

@app.route('/clear_cart')
def clear_cart():
    session.pop('cart', None)
    return redirect(url_for('cart'))

@app.route('/checkout')
def checkout():
    session.pop('cart', None)
    return render_template('home.html', checkout_success=True)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
