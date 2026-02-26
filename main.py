from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = 'bookstore_secret_key_2024'

# Oddiy foydalanuvchilar bazasi (demo uchun)
users = {}

books = [
    {"id": 1, "title": "O'tkan kunlar", "author": "Abdulla Qodiriy", "price": 25000, "category": "Roman", "img": "📖"},
    {"id": 2, "title": "Mehrobdan chayon", "author": "Abdulla Qodiriy", "price": 22000, "category": "Roman", "img": "📚"},
    {"id": 3, "title": "Sariq devni minib", "author": "Xurshid Davron", "price": 18000, "category": "She'riyat", "img": "📕"},
    {"id": 4, "title": "1984", "author": "George Orwell", "price": 30000, "category": "Fantastika", "img": "📗"},
    {"id": 5, "title": "Kichkina shahzoda", "author": "Antoine de Saint-Exupéry", "price": 15000, "category": "Bolalar", "img": "📘"},
    {"id": 6, "title": "Harry Potter", "author": "J.K. Rowling", "price": 35000, "category": "Fantastika", "img": "📙"},
]

@app.route('/')
def index():
    return render_template('index.html', books=books[:4])

@app.route('/books')
def books_page():
    category = request.args.get('category', 'Barchasi')
    if category == 'Barchasi':
        filtered = books
    else:
        filtered = [b for b in books if b['category'] == category]
    categories = ['Barchasi', 'Roman', 'She\'riyat', 'Fantastika', 'Bolalar']
    return render_template('books.html', books=filtered, categories=categories, active=category)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        flash('Xabaringiz yuborildi! Tez orada javob beramiz.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username] == password:
            session['user'] = username
            flash(f'Xush kelibsiz, {username}!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Login yoki parol noto\'g\'ri!', 'danger')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        confirm = request.form['confirm']
        if username in users:
            flash('Bu foydalanuvchi nomi band!', 'danger')
        elif password != confirm:
            flash('Parollar mos kelmadi!', 'danger')
        else:
            users[username] = password
            flash('Ro\'yxatdan o\'tdingiz! Endi kiring.', 'success')
            return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('Tizimdan chiqdingiz.', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
