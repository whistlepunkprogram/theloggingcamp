# The Logging Camp - Parent Portal Implementation

## 🎉 What's New

The site now includes a **unified registration and login system** that supports both students and parents!

## ✨ Features

### Registration/Login
- **Single unified page** for both student and parent accounts
- Toggle between "Student" and "Parent" tabs during registration
- Simple, clean interface

### Student Account
- Username/Password authentication
- Access to student dashboard
- Admin can access Foreman's Office

### Parent Portal (NEW!)
Complete parent engagement platform with:

#### 📅 **Events & Calendar**
- View all team events
- See event details (date, time, location)
- Identify volunteer opportunities
- Filter by event type

#### 🤝 **Volunteer Management**
- Browse volunteer opportunities
- Sign up for specific roles (Setup, Logistics, Support, Other)
- Track your volunteer commitments
- See upcoming volunteer needs

#### 💰 **Fundraising**
- View active fundraising campaigns
- Track campaign progress with visual bars
- See your contribution history
- Total contribution tracking

#### 👤 **Student Profile**
- View student's team information
- Track attendance records (ready for data)
- View achievements and recognitions
- See student roles and responsibilities

## 🔗 Access URLs

### Public Pages
- Home: `http://localhost:5000/`
- Services: `http://localhost:5000/services`
- About: `http://localhost:5000/about`
- Contact: `http://localhost:5000/contact`

### Authentication
- Register: `http://localhost:5000/register`
- Login: `http://localhost:5000/login`

### Parent Portal
- Dashboard: `http://localhost:5000/parent-dashboard`
- Events: `http://localhost:5000/parent-events`
- Volunteer: `http://localhost:5000/parent-volunteer`
- Fundraising: `http://localhost:5000/parent-fundraising`
- Student Info: `http://localhost:5000/parent-student-info`

### Admin
- Foreman's Office (Logo & Theme): `http://localhost:5000/foreman-office`

## 🧪 Test Accounts

### Admin (Student Account)
- Username: `admin`
- Password: `admin123`

### Create Test Parent Account
1. Go to `http://localhost:5000/register`
2. Click the "Parent" tab
3. Fill in:
   - Your Name: John Doe
   - Email: parent@test.com
   - Phone: 555-123-4567
   - Student Name: Jane Doe
   - Password: password123
4. Click "Create Account"
5. Log in at `http://localhost:5000/login` with:
   - Email: parent@test.com
   - Password: password123

## 📊 Sample Data Included

The database comes pre-populated with:
- 3 team events (Meeting, Competition, Kickoff)
- 1 active fundraising campaign ($5,000 goal, $1,250 raised)
- Volunteer opportunities

## 🛠️ Admin Features

### Foreman's Office (`/foreman-office`)
- 📸 Upload/change site logo
- 🎨 Toggle light/dark theme
- 🎯 Change primary brand color
- Changes apply instantly across the site

## 🚀 Running the Application

```bash
# Install dependencies
pip install -r requirements.txt

# Initialize database (if not already done)
python database.py

# Run the server
python app.py
```

The app will be available at `http://localhost:5000`

## 📁 Database Schema

**Parents Table**
- id, name, email, phone, password, student_name, student_grade, created_at

**Events Table**
- id, title, description, date, time, location, event_type, volunteer_needed, created_at

**Volunteer Signups Table**
- id, parent_id, event_id, role, signup_date

**Fundraisers Table**
- id, title, description, goal_amount, current_amount, start_date, end_date, active, created_at

**Fundraiser Contributions Table**
- id, parent_id, fundraiser_id, amount, date

**Attendance Table**
- id, parent_id, event_id, date, hours_volunteered, notes

## 🎨 Customization

### Colors & Theme
Edit the admin panel to change:
- Site logo
- Light/Dark theme
- Primary color (default: #1a472a - Logging Camp green)

### Database Management
Modify database.py to change schema or add new tables

## 🔐 Security Notes

- Passwords are hashed with bcrypt
- Change the `app.secret_key` before production
- Implement CSRF protection for production
- Consider adding email verification

## 📝 Next Steps

Potential enhancements:
- Add admin panel to manage events, fundraisers, volunteers
- Parent contribution payment integration
- Email notifications for events
- Student team assignments
- Attendance tracking
- Photo gallery for team events
- Achievement badges

Enjoy your new parent portal! 🎉
