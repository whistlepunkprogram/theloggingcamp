import sqlite3
import os
from werkzeug.security import generate_password_hash
from datetime import datetime

DATABASE = 'logging_camp.db'

def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Check if database is empty (new installation)
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
    table_exists = cursor.fetchone()
    
    if not table_exists:
        # Users table (team members/admin)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                is_admin BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Settings table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS settings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                logo_path TEXT DEFAULT 'logo.png',
                theme TEXT DEFAULT 'light',
                primary_color TEXT DEFAULT '#1a472a',
                customLogo TEXT DEFAULT '',
                currentTheme TEXT DEFAULT 'dark'
            )
        ''')
        
        # Sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                session_data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Contact submissions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contact_submissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Parent Portal Tables
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS parents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                phone TEXT,
                password TEXT NOT NULL,
                student_name TEXT NOT NULL,
                student_grade INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Events table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                date TEXT NOT NULL,
                time TEXT,
                location TEXT,
                event_type TEXT DEFAULT 'general',
                volunteer_needed BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Volunteer signups
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS volunteer_signups (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                parent_id INTEGER NOT NULL,
                event_id INTEGER NOT NULL,
                role TEXT,
                signup_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (parent_id) REFERENCES parents (id),
                FOREIGN KEY (event_id) REFERENCES events (id)
            )
        ''')
        
        # Fundraisers table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS fundraisers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                goal_amount DECIMAL(10, 2),
                current_amount DECIMAL(10, 2) DEFAULT 0,
                start_date TEXT,
                end_date TEXT,
                active BOOLEAN DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Fundraiser contributions
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS fundraiser_contributions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                parent_id INTEGER NOT NULL,
                fundraiser_id INTEGER NOT NULL,
                amount DECIMAL(10, 2),
                date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (parent_id) REFERENCES parents (id),
                FOREIGN KEY (fundraiser_id) REFERENCES fundraisers (id)
            )
        ''')
        
        # Attendance tracking
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                parent_id INTEGER NOT NULL,
                event_id INTEGER,
                date TEXT NOT NULL,
                hours_volunteered DECIMAL(5, 2),
                notes TEXT,
                FOREIGN KEY (parent_id) REFERENCES parents (id),
                FOREIGN KEY (event_id) REFERENCES events (id)
            )
        ''')
        
        # Announcements
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS announcements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                priority TEXT DEFAULT 'normal',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        
        # Insert default settings
        cursor.execute('INSERT INTO settings (logo_path, theme, primary_color) VALUES (?, ?, ?)',
                      ('logo.png', 'light', '#1a472a'))
        
        # Create default admin user
        admin_password = generate_password_hash('admin123')
        cursor.execute('INSERT INTO users (username, email, password, is_admin) VALUES (?, ?, ?, ?)',
                      ('admin', 'admin@theloggingcamp.com', admin_password, 1))
        
        conn.commit()
        conn.close()
        print("Database initialized successfully!")
    else:
        # Update existing database if needed
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        # Check if parent portal tables exist, if not create them
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='parents'")
        if not cursor.fetchone():
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS parents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    phone TEXT,
                    password TEXT NOT NULL,
                    student_name TEXT NOT NULL,
                    student_grade INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    date TEXT NOT NULL,
                    time TEXT,
                    location TEXT,
                    event_type TEXT DEFAULT 'general',
                    volunteer_needed BOOLEAN DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS volunteer_signups (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    parent_id INTEGER NOT NULL,
                    event_id INTEGER NOT NULL,
                    role TEXT,
                    signup_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (parent_id) REFERENCES parents (id),
                    FOREIGN KEY (event_id) REFERENCES events (id)
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS fundraisers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    goal_amount DECIMAL(10, 2),
                    current_amount DECIMAL(10, 2) DEFAULT 0,
                    start_date TEXT,
                    end_date TEXT,
                    active BOOLEAN DEFAULT 1,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS fundraiser_contributions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    parent_id INTEGER NOT NULL,
                    fundraiser_id INTEGER NOT NULL,
                    amount DECIMAL(10, 2),
                    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (parent_id) REFERENCES parents (id),
                    FOREIGN KEY (fundraiser_id) REFERENCES fundraisers (id)
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS attendance (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    parent_id INTEGER NOT NULL,
                    event_id INTEGER,
                    date TEXT NOT NULL,
                    hours_volunteered DECIMAL(5, 2),
                    notes TEXT,
                    FOREIGN KEY (parent_id) REFERENCES parents (id),
                    FOREIGN KEY (event_id) REFERENCES events (id)
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS announcements (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    priority TEXT DEFAULT 'normal',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            conn.commit()
            print("Parent portal tables added to existing database!")
    
    # Migration: Add missing columns to settings table
    try:
        cursor.execute("ALTER TABLE settings ADD COLUMN customLogo TEXT DEFAULT ''")
    except sqlite3.OperationalError:
        pass  # Column already exists
    
    try:
        cursor.execute("ALTER TABLE settings ADD COLUMN currentTheme TEXT DEFAULT 'dark'")
    except sqlite3.OperationalError:
        pass  # Column already exists
    
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
