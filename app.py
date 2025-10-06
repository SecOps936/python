from flask import Flask, render_template, request, redirect, session
import mysql.connector
import os

app = Flask(__name__)
app.secret_key = "your_secret_key"

UPLOAD_FOLDER = 'uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# Home page
@app.route('/')
def index():
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    return render_template('index.html', products=products)

# Customer registration
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        location = request.form['location']
        cursor.execute("INSERT INTO users (name,email,password,location) VALUES (%s,%s,%s,%s)",
                       (name,email,password,location))
        db.commit()
        return redirect('/login')
    return render_template('register.html')

# Customer login
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        cursor.execute("SELECT * FROM users WHERE email=%s AND password=%s", (email,password))
        user = cursor.fetchone()
        if user:
            session['user_id'] = user[0]
            session['role'] = user[4]
            return redirect('/')
    return render_template('login.html')

# Admin upload product
@app.route('/admin/upload', methods=['GET','POST'])
def upload_product():
    if 'role' in session and session['role']=='admin':
        if request.method == 'POST':
            name = request.form['name']
            description = request.form['description']
            price = request.form['price']
            image = request.files['image']
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], image.filename)
            image.save(image_path)
            cursor.execute("INSERT INTO products (name, description, price, image) VALUES (%s,%s,%s,%s)",
                           (name, description, price, image_path))
            db.commit()
            return redirect('/admin/dashboard')
        return render_template('admin/upload_product.html')
    return "Access denied"

if __name__ == "__main__":
    app.run(debug=True)
