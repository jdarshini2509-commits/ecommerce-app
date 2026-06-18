from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route('/')
def login():
    return render_template('login.html')
@app.route('/register')
def register():
    return render_template('register.html')
@app.route('/products')
def products():
    return render_template('products.html')

@app.route('/cart')
def cart():
    return render_template('cart.html')

@app.route('/checkout')
def checkout():
    return render_template('checkout.html')
@app.route('/api/products')
def api_products():
    return jsonify([
        {"name": "Laptop", "price": 50000},
        {"name": "Mobile Phone", "price": 20000}
    ])
if __name__ == '__main__':
    app.run(debug=True)