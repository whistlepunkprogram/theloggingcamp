# The Logging Camp — RoboJacks Team Forum

🏕️ **The official team communication platform for FRC Team 4674 (RoboJacks)**

A modern, offline-first web application for team collaboration, discussion, and scouting data management.

[![GitHub](https://img.shields.io/badge/GitHub-whistlepunkprogram-blue?logo=github)](https://github.com/whistlepunkprogram/theloggingcamp)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Version](https://img.shields.io/badge/Version-2.0.0-brightgreen)](CHANGELOG.md)

---

## ✨ Features

### 🗣️ Team Forum
- **Discussion Threads** - Post and reply to team discussions
- **Real-time Reactions** - React with emojis (👍 ❤️ 🔥 🚀 🎉 and more!)
- **Post Management** - Edit, delete, and pin important posts
- **Full-Text Search** - Find posts by content, author, or hashtags
- **Thread Moderation** - Admin tools for content management

### 👥 Team Directory
- **Member Profiles** - View team member details and stats
- **Online Status** - See who's active in real-time
- **Reputation Scoring** - Track contribution and engagement
- **Member Search** - Find teammates quickly
- **Role Management** - Organize by role (Programmer, Mechanic, etc.)

### 🏆 Achievement System
- **Automated Badges** - Earn badges for participation
- **Reputation Points** - Track individual contribution
- **Team Statistics** - View overall engagement metrics
- **Leaderboards** - Celebrate top contributors
- **Progress Tracking** - See your growth over time

### 🔭 Scouting Tools
- **QR Code Generation** - Create QR codes for scouting data offline
- **QR Code Scanning** - Scan codes to load scouting information
- **Offline Capability** - Collect data without internet connection
- **Data Sync** - Automatically sync when connection returns
- **Scouting History** - Track all scouting contributions

### 📱 Modern UX
- **Dark/Light Themes** - Toggle between dark and light modes
- **Responsive Design** - Works on desktop, tablet, and mobile
- **Progressive Web App** - Install and use offline
- **Keyboard Shortcuts** - Quick navigation with hotkeys
- **Accessibility** - WCAG AA compliant

### 📊 Analytics & Insights
- **Activity Dashboard** - Track team engagement
- **Member Stats** - Posts, scouting, reputation
- **Event Calendar** - Upcoming competitions and events
- **Data Export** - Backup and share data
- **Performance Metrics** - Team productivity insights

---

## 🚀 Quick Start

### Online
Visit the live forum: [The Logging Camp](https://whistlepunkprogram.github.io/theloggingcamp/team-camp-forum/)

### Local Development
```bash
# 1. Clone the repository
git clone https://github.com/whistlepunkprogram/theloggingcamp.git
cd theloggingcamp

# 2. Start a local server
python -m http.server 8000

# 3. Open in browser
# Visit: http://localhost:8000/team-camp-forum/
```

### First Time Users
See [**Getting Started Guide**](GETTING_STARTED.md) for detailed instructions.

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| [**GETTING_STARTED.md**](GETTING_STARTED.md) | User guide and feature walkthrough |
| [**DEVELOPER.md**](DEVELOPER.md) | Developer documentation and architecture |
| [**API.md**](API.md) | Complete API reference |
| [**CHANGELOG.md**](CHANGELOG.md) | Version history and updates |

---

## 🛠️ Technical Stack

| Technology | Purpose |
|-----------|---------|
| **HTML5** | Semantic markup and structure |
| **CSS3** | Styling and animations |
| **JavaScript (ES6+)** | Application logic and interactivity |
| **Tailwind CSS** | Utility-first CSS framework |
| **Lucide Icons** | Icon library |
| **QRCode.js** | QR code generation |
| **jsQR** | QR code scanning |
| **Firebase** | Optional cloud synchronization |
| **LocalStorage** | Offline data persistence |

---

## 📁 Project Structure

```
team-camp-forum/
├── index.html              # Main application
├── styles.css              # Global styles
├── GETTING_STARTED.md      # User guide
├── DEVELOPER.md            # Developer docs
├── API.md                  # API reference
├── CHANGELOG.md            # Version history
└── js/
    ├── core.js             # Core state management
    ├── profiles.js         # User profiles & achievements
    ├── search.js           # Full-text search
    ├── reactions.js        # Emoji reactions
    ├── notifications.js    # Notification system
    └── utils.js            # Utility functions
```

---

## 🌐 Browser Support

| Browser | Minimum Version | Status |
|---------|-----------------|--------|
| Chrome | v90+ | ✅ Full Support |
| Firefox | v88+ | ✅ Full Support |
| Safari | v14+ | ✅ Full Support |
| Edge | v90+ | ✅ Full Support |
| Mobile Safari | v14+ | ✅ Full Support |
| Mobile Chrome | v90+ | ✅ Full Support |

---

## 📦 Installation

### As a Web App (PWA)

**On Desktop:**
1. Visit the forum in Chrome or Edge
2. Click the ⊕ icon in the address bar
3. Select "Install app"

**On Mobile:**
1. Visit the forum in Chrome
2. Tap the menu (⋮)
3. Select "Install app"

### Self-Hosted

1. Download the repository
2. Copy `team-camp-forum/` to your web server
3. Configure web server for single-page app (index.html as fallback)
4. Access at your domain

---

## 🔧 Configuration

### Admin Settings

Access admin panel with Foreman PIN to:
- Customize forum branding
- Manage team roster
- Configure scouting settings
- Set up Google Calendar integration
- Manage security and permissions
- Export/import data

### Environment Variables

```javascript
// Optional Firebase configuration
const firebaseConfig = {
    apiKey: "YOUR_API_KEY",
    authDomain: "your-project.firebaseapp.com",
    databaseURL: "https://your-project.firebaseio.com",
    projectId: "your-project"
    // ... etc
};
```

---

## 🤝 Contributing

We welcome contributions! Please see [Contributing Guidelines](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Make your changes
4. Submit a pull request

---

## 💬 Support

### Getting Help
- 📖 Check the [Getting Started Guide](GETTING_STARTED.md)
- 🛠️ See [Developer Docs](DEVELOPER.md)
- 🐛 Report bugs on [GitHub Issues](https://github.com/whistlepunkprogram/theloggingcamp/issues)
- 💡 Suggest features on [GitHub Discussions](https://github.com/whistlepunkprogram/theloggingcamp/discussions)

### Common Issues

**Q: Can I use this offline?**
A: Yes! The forum works completely offline. Changes sync when you reconnect.

**Q: How do I backup my data?**
A: Admins can export JSON backups from Admin Dashboard → Data Management.

**Q: Is my data safe?**
A: All data is stored locally by default. Optionally sync to Firebase with encryption.

---

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details

---

## 🏆 Credits

**Developed for:** FRC Team 4674 - RoboJacks  
**Current Version:** 2.0.0  
**Last Updated:** November 2026

---

## 🚀 Roadmap

### Version 2.1
- [ ] Direct messaging between members
- [ ] Advanced filtering and sorting
- [ ] Team statistics dashboard
- [ ] Mobile app (React Native)

### Version 3.0
- [ ] AI-powered recommendations
- [ ] Integration with TBA API
- [ ] Live collaboration features
- [ ] Video conferencing

---

**[Visit The Logging Camp →](https://whistlepunkprogram.github.io/theloggingcamp/team-camp-forum/)**
