import requests
import difflib
from app import app,db,bcrypt
from app.models import User,UserCart
from flask_login import login_user,current_user,logout_user,login_required
from flask import render_template,url_for,request,redirect,flash
from app.forms import RegisterForm,LoginForm

@app.route("/")
def home():
    response = requests.get('https://dummyjson.com/products')
    products = response.json()
    return render_template('home.html',products=products)

@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password,form.password.data):
            login_user(user,remember=form.remember.data)
            return redirect(url_for('home'))
        else:
            flash('Invalid email or password','danger')
    return render_template('login.html',form=form)

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('home'))


@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = RegisterForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user = User(username=form.username.data,email=form.email.data,
                    password=hashed_password)
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('register.html',form=form)

@app.route('/products')
@app.route("/products/<string:category>", methods=["GET", "POST"])
def products(category=None):
    response = requests.get('https://dummyjson.com/products')
    products = response.json()
    return render_template('products.html',products=products,category=category)



@app.route('/search-items',methods=['POST'])
def search_products():
    response = requests.get('https://dummyjson.com/products')
    products = response.json()
    search_query = request.form.get('product_name')
    product_lst = []
    for product in products['products']:
        similarity = difflib.SequenceMatcher(None, search_query, product['title']).ratio()
        if similarity >= 0.50:
            product_lst.append(product)
    return render_template('search_products.html',products=product_lst)


@app.route('/cart')
@app.route('/cart/<int:product_id>',methods=['GET','POST'])
@login_required
def add_to_cart(product_id=None):
    if product_id:
        response = requests.get('https://dummyjson.com/products')
        products = response.json()
        cart_item = UserCart.query.filter_by(user_id=current_user.id,product_id=product_id).first()
        if cart_item:
            cart_item.product_quantity += 1
            db.session.commit()
        else:
            response = requests.get(f'https://dummyjson.com/products/{product_id}')
            product = response.json()
            cart = UserCart(product_id=product_id,product_name=product['title'],
                            product_desc=product['description'],product_price=(product['price']*85),
                            user_id=current_user.id)
            db.session.add(cart)
            db.session.commit()
    response = requests.get('https://dummyjson.com/products')
    products = response.json()
    cart_items = UserCart.query.filter_by(user_id=current_user.id).all()
    return render_template('cart.html',cart_items=cart_items,products=products)

@app.route('/decrease-qty/<int:product_id>',methods=['GET','POST'])
@login_required
def decrease_qty(product_id):
    cart_item = UserCart.query.filter_by(user_id=current_user.id,product_id=product_id).first()
    if cart_item.product_quantity == 1:
        db.session.delete(cart_item)
        db.session.commit()
    cart_item.product_quantity -= 1
    db.session.commit()
    return redirect(url_for('add_to_cart'))


@app.route('/increase-qty/<int:product_id>',methods=['GET','POST'])
@login_required
def increase_qty(product_id):
    cart_item = UserCart.query.filter_by(user_id=current_user.id,product_id=product_id).first()
    cart_item.product_quantity += 1
    db.session.commit()
    return redirect(url_for('add_to_cart'))


@app.route('/delete/<int:product_id>')
@login_required
def delete_product(product_id):
    cart_item = UserCart.query.filter_by(user_id=current_user.id,product_id=product_id).first()
    if cart_item:
        db.session.delete(cart_item)
        db.session.commit()
    return redirect(url_for('add_to_cart'))







