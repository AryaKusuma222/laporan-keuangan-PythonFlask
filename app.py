from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_bcrypt import Bcrypt

app = Flask(__name__)
app.config['SECRET_KEY'] = 'kode_rahasia_anda'
# Konfigurasi MySQL (Sesuaikan user & password jika ada)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:@localhost/db_keuangan'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# ==========================================
# DATABASE MODELS
# ==========================================
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    transactions = db.relationship('Transaction', backref='owner', lazy=True)

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    description = db.Column(db.String(200), nullable=False)
    type = db.Column(db.String(20), nullable=False) # 'income' atau 'expense'
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ==========================================
# AUTHENTICATION ROUTES (Login/Register)
# ==========================================
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user_exists = User.query.filter_by(username=username).first()
        if user_exists:
            flash('Username sudah terdaftar!', 'danger')
            return redirect(url_for('register'))

        hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
        new_user = User(username=username, password=hashed_pw)
        db.session.add(new_user)
        db.session.commit()
        
        flash('Akun berhasil dibuat! Silakan login.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        
        if user and bcrypt.check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Login gagal. Periksa username dan password.', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))

# ==========================================
# CORE CRUD ROUTES (Dashboard)
# ==========================================
@app.route('/')
@login_required
def dashboard():
    # Ambil semua transaksi milik user yang sedang login
    transactions = Transaction.query.filter_by(user_id=current_user.id).all()
    
    # Hitung total untuk ringkasan di Dashboard
    total_income = sum(t.amount for t in transactions if t.type == 'income')
    total_expense = sum(t.amount for t in transactions if t.type == 'expense')
    balance = total_income - total_expense
    
    return render_template('dashboard.html', 
                        transactions=transactions, 
                        income=total_income, 
                        expense=total_expense, 
                        balance=balance)

@app.route('/add', methods=['POST'])
@login_required
def add_transaction():
    amount = request.form.get('amount')
    description = request.form.get('description')
    t_type = request.form.get('type') # 'income' atau 'expense'

    if amount and description and t_type:
        new_t = Transaction(
            amount=float(amount),
            description=description,
            type=t_type,
            user_id=current_user.id
        )
        db.session.add(new_t)
        db.session.commit()
        flash('Data berhasil ditambahkan!', 'success')
    
    return redirect(url_for('dashboard'))

@app.route('/delete/<int:id>')
@login_required
def delete_transaction(id):
    transaction = Transaction.query.get_or_404(id)
    
    # Keamanan: Pastikan hanya pemilik yang bisa menghapus
    if transaction.user_id == current_user.id:
        db.session.delete(transaction)
        db.session.commit()
        flash('Data berhasil dihapus!', 'success')
    else:
        flash('Akses ditolak!', 'danger')
        
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all() # Membuat tabel jika belum ada
    app.run(debug=True)