from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import sqlite3
import os
import json
from datetime import datetime, timedelta
from functools import wraps
from database import init_db

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'

# Initialize database on app startup
init_db()
UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Custom JSON filter for Jinja2
def dict_from_row(row):
    """Convert sqlite3.Row to dict"""
    if row is None:
        return None
    return dict(row)

app.jinja_env.filters['todict'] = dict_from_row

# Database helper functions
def get_db_connection():
    conn = sqlite3.connect('logging_camp.db')
    conn.row_factory = sqlite3.Row
    return conn

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
        conn.close()
        if not user or not user['is_admin']:
            return redirect(url_for('home'))
        return f(*args, **kwargs)
    return decorated_function

def parent_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'parent_id' not in session:
            return redirect(url_for('parent_login'))
        return f(*args, **kwargs)
    return decorated_function

# Initialize database
from database import init_db
init_db()

# Routes
@app.route('/')
def home():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    conn.close()
    settings_dict = dict(settings) if settings else {
        'logo_path': '/static/uploads/logo.png',
        'theme': 'light',
        'primary_color': '#1a472a',
        'customLogo': ''
    }
    return render_template('index.html', settings=settings_dict)

@app.route('/services')
def services():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    conn.close()
    return render_template('services.html', settings=settings)

@app.route('/about')
def about():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    conn.close()
    return render_template('about.html', settings=settings)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        conn.execute('INSERT INTO contact_submissions (name, email, message) VALUES (?, ?, ?)',
                     (name, email, message))
        conn.commit()
        flash('Thank you for your message! We will get back to you soon.', 'success')
        conn.close()
        return redirect(url_for('contact'))
    conn.close()
    return render_template('contact.html', settings=settings)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        account_type = request.form.get('account_type', 'student')
        email = request.form.get('email')
        password = request.form.get('password')
        
        conn = get_db_connection()
        
        if account_type == 'student':
            username = request.form.get('username')
            existing_user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
            
            if existing_user:
                flash('Username already exists', 'error')
            else:
                hashed_password = generate_password_hash(password)
                conn.execute('INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                             (username, email, hashed_password))
                conn.commit()
                flash('Registration successful! Please log in.', 'success')
                conn.close()
                return redirect(url_for('login'))
        else:  # parent
            name = request.form.get('name')
            phone = request.form.get('phone')
            student_name = request.form.get('student_name')
            
            existing_parent = conn.execute('SELECT * FROM parents WHERE email = ?', (email,)).fetchone()
            
            if existing_parent:
                flash('Email already registered', 'error')
            else:
                hashed_password = generate_password_hash(password)
                conn.execute('INSERT INTO parents (name, email, phone, password, student_name) VALUES (?, ?, ?, ?, ?)',
                             (name, email, phone, hashed_password, student_name))
                conn.commit()
                flash('Registration successful! Please log in.', 'success')
                conn.close()
                return redirect(url_for('login'))
        
        conn.close()
    
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    conn.close()
    return render_template('register.html', settings=settings)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        login_type = request.form.get('login_type', 'student')
        password = request.form.get('password')
        
        conn = get_db_connection()
        
        if login_type == 'student':
            username = request.form.get('username')
            user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
            
            if user and check_password_hash(user['password'], password):
                session['user_id'] = user['id']
                session['username'] = user['username']
                session['is_admin'] = user['is_admin']
                conn.close()
                flash(f'Welcome back, {username}!', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid username or password', 'error')
        else:  # parent
            email = request.form.get('email')
            parent = conn.execute('SELECT * FROM parents WHERE email = ?', (email,)).fetchone()
            
            if parent and check_password_hash(parent['password'], password):
                session['parent_id'] = parent['id']
                session['parent_name'] = parent['name']
                conn.close()
                flash(f'Welcome back, {parent["name"]}!', 'success')
                return redirect(url_for('parent_dashboard'))
            else:
                flash('Invalid email or password', 'error')
        
        conn.close()
    
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    conn.close()
    return render_template('login.html', settings=settings)

@app.route('/dashboard')
@login_required
def dashboard():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    conn.close()
    return render_template('dashboard.html', user=user, settings=settings)

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out', 'success')
    return redirect(url_for('home'))

@app.route('/foreman-office')
@admin_required
def foreman_office():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    conn.close()
    return render_template('foreman_office.html', settings=settings)

@app.route('/api/update-logo', methods=['POST'])
@admin_required
def update_logo():
    if 'logo' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['logo']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file:
        filename = secure_filename('logo_' + datetime.now().strftime('%Y%m%d_%H%M%S') + '.png')
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        conn = get_db_connection()
        conn.execute('UPDATE settings SET logo_path = ?', (filename,))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'logo_path': filename})
    
    return jsonify({'error': 'File upload failed'}), 400

@app.route('/api/update-theme', methods=['POST'])
@admin_required
def update_theme():
    data = request.json
    theme = data.get('theme', 'light')
    primary_color = data.get('primary_color', '#1a472a')
    
    conn = get_db_connection()
    conn.execute('UPDATE settings SET theme = ?, primary_color = ?', (theme, primary_color))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

# Parent Portal Routes - Dashboard and child pages only
@app.route('/parent-dashboard')
@parent_required
def parent_dashboard():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    parent = conn.execute('SELECT * FROM parents WHERE id = ?', (session['parent_id'],)).fetchone()
    
    # Get upcoming events
    upcoming_events = conn.execute(
        'SELECT * FROM events WHERE date >= date("now") ORDER BY date LIMIT 5'
    ).fetchall()
    
    # Get active fundraisers
    fundraisers = conn.execute('SELECT * FROM fundraisers WHERE active = 1').fetchall()
    
    conn.close()
    return render_template('parent_dashboard.html', parent=parent, settings=settings, 
                         events=upcoming_events, fundraisers=fundraisers)

@app.route('/parent-events')
@parent_required
def parent_events():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    parent = conn.execute('SELECT * FROM parents WHERE id = ?', (session['parent_id'],)).fetchone()
    
    # Get all events organized by month
    all_events = conn.execute('SELECT * FROM events ORDER BY date').fetchall()
    
    conn.close()
    return render_template('parent_events.html', parent=parent, settings=settings, events=all_events)

@app.route('/parent-volunteer', methods=['GET', 'POST'])
@parent_required
def parent_volunteer():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    parent = conn.execute('SELECT * FROM parents WHERE id = ?', (session['parent_id'],)).fetchone()
    
    if request.method == 'POST':
        event_id = request.form.get('event_id')
        role = request.form.get('role')
        
        # Check if already signed up
        existing = conn.execute(
            'SELECT * FROM volunteer_signups WHERE parent_id = ? AND event_id = ?',
            (session['parent_id'], event_id)
        ).fetchone()
        
        if not existing:
            conn.execute(
                'INSERT INTO volunteer_signups (parent_id, event_id, role, signup_date) VALUES (?, ?, ?, ?)',
                (session['parent_id'], event_id, role, datetime.now())
            )
            conn.commit()
            flash('You have been signed up! Thank you for volunteering.', 'success')
        else:
            flash('You are already signed up for this event', 'info')
    
    # Get volunteer opportunities
    volunteer_needs = conn.execute('SELECT * FROM events WHERE volunteer_needed = 1 ORDER BY date').fetchall()
    
    # Get parent's current signups
    parent_signups = conn.execute(
        'SELECT e.*, vs.role FROM volunteer_signups vs JOIN events e ON vs.event_id = e.id WHERE vs.parent_id = ? ORDER BY e.date',
        (session['parent_id'],)
    ).fetchall()
    
    conn.close()
    return render_template('parent_volunteer.html', parent=parent, settings=settings, 
                         volunteer_needs=volunteer_needs, signups=parent_signups)

@app.route('/parent-fundraising')
@parent_required
def parent_fundraising():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    parent = conn.execute('SELECT * FROM parents WHERE id = ?', (session['parent_id'],)).fetchone()
    
    # Get all fundraisers
    fundraisers = conn.execute('SELECT * FROM fundraisers ORDER BY end_date DESC').fetchall()
    
    # Get parent's contributions
    contributions = conn.execute(
        'SELECT * FROM fundraiser_contributions WHERE parent_id = ? ORDER BY date DESC',
        (session['parent_id'],)
    ).fetchall()
    
    conn.close()
    return render_template('parent_fundraising.html', parent=parent, settings=settings, 
                         fundraisers=fundraisers, contributions=contributions)

@app.route('/parent-student-info')
@parent_required
def parent_student_info():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    parent = conn.execute('SELECT * FROM parents WHERE id = ?', (session['parent_id'],)).fetchone()
    conn.close()
    return render_template('parent_student_info.html', parent=parent, settings=settings)

@app.route('/parent-logout')
def parent_logout():
    session.clear()
    flash('You have been logged out', 'success')
    return redirect(url_for('home'))

@app.route('/api/parent-attendance')
@parent_required
def get_parent_attendance():
    conn = get_db_connection()
    attendance = conn.execute(
        'SELECT * FROM attendance WHERE parent_id = ? ORDER BY date DESC',
        (session['parent_id'],)
    ).fetchall()
    conn.close()
    return jsonify([dict(row) for row in attendance])

@app.route('/api/settings', methods=['GET'])
def get_settings():
    conn = get_db_connection()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    conn.close()
    if settings:
        return jsonify(dict(settings))
    return jsonify({
        'customLogo': '',
        'currentTheme': 'dark',
        'primary_color': '#1a472a'
    })

@app.route('/api/settings', methods=['POST'])
def update_settings():
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    
    if not user or not user['is_admin']:
        conn.close()
        return jsonify({'error': 'Not admin'}), 403
    
    data = request.get_json()
    
    # Update settings
    conn.execute('''
        UPDATE settings SET 
        customLogo = ?,
        currentTheme = ?
        WHERE id = 1
    ''', (
        data.get('customLogo', ''),
        data.get('currentTheme', 'dark')
    ))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
