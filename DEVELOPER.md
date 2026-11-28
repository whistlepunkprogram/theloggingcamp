# Developer Documentation - The Logging Camp

Complete technical documentation for developers working on The Logging Camp.

## Table of Contents

1. [Project Architecture](#project-architecture)
2. [File Structure](#file-structure)
3. [Module System](#module-system)
4. [Core API Reference](#core-api-reference)
5. [Adding Features](#adding-features)
6. [Database Schema](#database-schema)
7. [Firebase Integration](#firebase-integration)
8. [Build & Deployment](#build--deployment)
9. [Testing](#testing)
10. [Troubleshooting](#troubleshooting)

---

## Project Architecture

### Technology Stack

- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **UI Framework**: Tailwind CSS
- **Icons**: Lucide Icons
- **QR Codes**: QRCode.js (generation) & jsQR (scanning)
- **Backend**: Firebase Realtime Database (optional)
- **Storage**: LocalStorage, IndexedDB (offline-first)
- **PWA**: Service Workers for offline capability

### Architecture Diagram

```
┌─────────────────────────────────────────┐
│         The Logging Camp                │
│    (index.html + styles.css)            │
├─────────────────────────────────────────┤
│          Module Layer                   │
├──────────┬──────────┬──────────┬────────┤
│  Core    │ Profiles │ Search   │Reactions│
│  Users   │ Badges   │ Full-text│Emojis  │
├──────────┴──────────┴──────────┴────────┤
│      Notifications & Events              │
├─────────────────────────────────────────┤
│        Data Layer (LocalStorage)        │
│      ├─ Posts   ├─ Roster               │
│      ├─ Scouting├─ Calendar            │
│      └─ Events  └─ Logs                 │
├─────────────────────────────────────────┤
│    Firebase (Optional - Cloud Sync)     │
└─────────────────────────────────────────┘
```

---

## File Structure

```
team-camp-forum/
├── index.html              # Main HTML (single-page app)
├── styles.css              # Global styles
├── GETTING_STARTED.md      # User guide
├── DEVELOPER.md            # This file
├── API.md                  # API reference
├── js/
│   ├── core.js            # Core app state & initialization
│   ├── profiles.js        # User profiles & achievements
│   ├── search.js          # Full-text search engine
│   ├── reactions.js       # Post reactions & emojis
│   ├── notifications.js   # Notification system
│   ├── firebase-config.js # Firebase setup (optional)
│   └── utils.js           # Utility functions
└── data/
    └── sample-data.json   # Sample data for testing
```

---

## Module System

### Module Architecture

Each module is an ES6 module that can be:
- Imported into other modules
- Used in the main index.html via `<script type="module">`
- Independently tested

### Module Template

```javascript
/**
 * Module Name
 * Brief description
 */

// Imports
import { AppState } from './core.js';

// Exports
export class MyClass {
    constructor() { }
}

export function myFunction() { }

// Initialize
console.log('✅ Module loaded');
```

### Core Module (`core.js`)

Central state management:

```javascript
export const AppState = {
    currentUser: null,
    posts: [],
    roster: [],
    settings: {},
    notifications: []
};

export function initializeApp() { }
export function saveUserData(user) { }
export function addNotification(message, type) { }
export function applyTheme(theme) { }
```

### User Profiles (`profiles.js`)

```javascript
export class UserProfile {
    constructor(id, name, role, tier) { }
    generateAvatar() { }
    addAchievement(badge) { }
    updateStats(type) { }
}

export const AchievementBadges = {
    FIRST_POST: { ... },
    SCOUT_MASTER: { ... },
    // ...
};

export function createUserProfile(name, role, tier) { }
export function renderUserProfile(user) { }
```

### Search Engine (`search.js`)

```javascript
export class SearchEngine {
    constructor() { }
    buildIndex() { }
    tokenize(text) { }
    search(query, limit) { }
}

export function performSearch(query) { }
export function renderSearchResults(results) { }
```

### Reactions (`reactions.js`)

```javascript
export class PostReaction {
    constructor(postId, emoji) { }
    addUser(userId) { }
    removeUser(userId) { }
    hasUserReacted(userId) { }
}

export function addReactionToPost(postId, emoji, userId) { }
export function getPostReactions(postId) { }
export function renderReactionButtons(postId, currentUserId) { }
```

### Notifications (`notifications.js`)

```javascript
export class NotificationManager {
    subscribe(event, callback) { }
    emit(event, data) { }
    notify(title, message, options) { }
}

export const notificationManager = new NotificationManager();
export function requestNotificationPermission() { }
export function notifyNewPost(author, preview) { }
export function renderNotification(notification) { }
```

---

## Core API Reference

### AppState Object

```javascript
AppState.currentUser        // { id, name, role, tier, ... }
AppState.posts             // Array of posts
AppState.roster            // Array of team members
AppState.settings          // Global settings
AppState.notifications     // Array of notifications
AppState.searchResults     // Latest search results
```

### Core Functions

#### `initializeApp()`
Initialize the application and load offline data.

```javascript
import { initializeApp } from './js/core.js';
initializeApp();
```

#### `saveUserData(user)`
Save user data to localStorage.

```javascript
saveUserData({
    id: 'user_123',
    name: 'John Doe',
    role: 'Programmer',
    tier: 'Student'
});
```

#### `addNotification(message, type, duration)`
Show a notification to the user.

```javascript
addNotification('Post created!', 'success', 3000);
// Types: 'info', 'success', 'error', 'warning'
```

#### `applyTheme(theme)`
Switch between dark and light themes.

```javascript
applyTheme('light');  // or 'dark'
```

---

## Adding Features

### Adding a New Module

1. Create `js/my-feature.js`:

```javascript
/**
 * My Feature
 * Description of what this feature does
 */

import { AppState } from './core.js';

export function myFeatureFunction() {
    // Implementation
}

console.log('✅ My Feature module loaded');
```

2. Import in `index.html` (or in another module):

```html
<script type="module">
    import { myFeatureFunction } from './js/my-feature.js';
    myFeatureFunction();
</script>
```

### Adding a New Achievement Badge

1. Add to `AchievementBadges` in `profiles.js`:

```javascript
export const AchievementBadges = {
    // ... existing badges
    MY_BADGE: {
        id: 'my_badge',
        name: 'My Badge',
        description: 'Description of achievement',
        icon: '🏅',
        color: 'gold'
    }
};
```

2. Award badge in your feature:

```javascript
import { AchievementBadges } from './profiles.js';

user.addAchievement(AchievementBadges.MY_BADGE);
```

### Adding a Reaction Emoji

1. Add to `ReactionEmojis` in `reactions.js`:

```javascript
export const ReactionEmojis = {
    // ... existing reactions
    CLAPPING: '👏',
    TROPHY: '🏆'
};
```

2. Use in post reactions automatically!

### Adding a Notification Event

1. Add to `NotificationEvents` in `notifications.js`:

```javascript
export const NotificationEvents = {
    // ... existing events
    MY_EVENT: 'my_event'
};
```

2. Emit events:

```javascript
notificationManager.emit(NotificationEvents.MY_EVENT, {
    data: 'some data'
});
```

3. Subscribe to events:

```javascript
notificationManager.subscribe(NotificationEvents.MY_EVENT, (data) => {
    console.log('Event triggered:', data);
});
```

---

## Database Schema

### LocalStorage Keys

```javascript
// User data
localStorage['logging_camp_active_user'] = JSON.stringify({
    id: 'user_123',
    name: 'John Doe',
    role: 'Programmer',
    tier: 'Student',
    avatar: 'JD',
    joinDate: '2024-01-15',
    bio: 'Team programmer',
    achievements: [...],
    stats: { postsCount: 10, scoutingCount: 5, reputationScore: 150 }
})

// Settings
localStorage['logging_camp_settings'] = JSON.stringify({
    forumTitle: 'THE LOGGING CAMP',
    forumSubtitle: 'Where Everyone Has A Job To Do.',
    adminPin: '1234',
    theme: 'dark',
    // ... other settings
})

// Scouting data (offline vault)
localStorage['logging_camp_scout_vault'] = JSON.stringify([
    {
        id: 'scout_123',
        team: '4674',
        match: 1,
        data: { ... },
        timestamp: '2024-01-15T10:30:00Z'
    }
])
```

### Firebase Collections (Optional)

```
camp_posts/
├── post_1
│   ├── id: 'post_1'
│   ├── author: 'John Doe'
│   ├── text: 'Post content'
│   ├── timestamp: 1234567890
│   ├── reactions: [...]
│   ├── replies: [...]
│   └── pinned: false

camp_roster/
├── roster_1
│   ├── id: 'roster_1'
│   ├── name: 'John Doe'
│   ├── role: 'Programmer'
│   ├── tier: 'Student'
│   ├── online: true
│   └── lastSeen: 1234567890

camp_scouting/
├── scout_1
│   ├── id: 'scout_1'
│   ├── author: 'Jane Doe'
│   ├── team: '4674'
│   ├── match: 1
│   ├── data: { ... }
│   └── timestamp: 1234567890

camp_calendar/
├── event_1
│   ├── id: 'event_1'
│   ├── title: 'Competition'
│   ├── date: '2024-02-15'
│   ├── description: '...'
│   └── location: 'Arena'
```

---

## Firebase Integration

### Setup Firebase (Optional)

1. Create Firebase project at https://firebase.google.com
2. Create Realtime Database
3. Create `js/firebase-config.js`:

```javascript
import { initializeApp } from "https://www.gstatic.com/firebasejs/9.6.11/firebase-app.js";
import { getDatabase } from "https://www.gstatic.com/firebasejs/9.6.11/firebase-database.js";
import { getAuth } from "https://www.gstatic.com/firebasejs/9.6.11/firebase-auth.js";

const firebaseConfig = {
    apiKey: "YOUR_API_KEY",
    authDomain: "your-project.firebaseapp.com",
    databaseURL: "https://your-project.firebaseio.com",
    projectId: "your-project",
    storageBucket: "your-project.appspot.com",
    messagingSenderId: "123456789",
    appId: "1:123456789:web:abcd1234"
};

export const app = initializeApp(firebaseConfig);
export const fbDb = getDatabase(app);
export const fbAuth = getAuth(app);
```

### Cloud Sync

Data syncs automatically to Firebase when:
- User is authenticated
- Cloud connection is active
- Changes are made locally

---

## Build & Deployment

### Local Development

```bash
# Simple HTTP server
python -m http.server 8000

# Or using Node.js
npx http-server team-camp-forum
```

Visit: `http://localhost:8000/team-camp-forum/`

### GitHub Pages Deployment

1. Push to `main` branch:
```bash
git add team-camp-forum/
git commit -m "Update Team CAMP forum"
git push origin main
```

2. Enable GitHub Pages:
   - Go to repository Settings
   - GitHub Pages → Source: Deploy from a branch
   - Branch: `main` / folder: `/ (root)`
   - Or configure in `_config.yml`

3. Forum available at:
   - `https://whistlepunkprogram.github.io/theloggingcamp/team-camp-forum/`

### Production Checklist

- [ ] Test offline functionality
- [ ] Verify all emojis display correctly
- [ ] Test on mobile devices
- [ ] Check accessibility (WCAG AA)
- [ ] Run lighthouse audit
- [ ] Test QR code generation/scanning
- [ ] Backup existing data
- [ ] Deploy to staging first
- [ ] Monitor error logs
- [ ] Announce to team

---

## Testing

### Manual Testing

```javascript
// Test in browser console

// 1. Load all modules
import { AppState, initializeApp } from './js/core.js';
import { UserProfile, createUserProfile } from './js/profiles.js';
import { SearchEngine } from './js/search.js';

// 2. Initialize
initializeApp();

// 3. Create test user
const user = createUserProfile('Test User', 'Developer', 'Student');
console.log(user);

// 4. Test search
const results = performSearch('post');
console.log(results);
```

### Unit Testing (Future)

```javascript
// jest.config.js
export default {
    testEnvironment: 'jsdom',
    transform: {},
    moduleNameMapper: {
        '^(\\.{1,2}/.*)\\.js$': '$1'
    }
};
```

```bash
npm install --save-dev jest @babel/preset-env @babel/register
npm test
```

---

## Troubleshooting

### Module not loading

**Problem**: `Uncaught SyntaxError: Cannot use import statement outside a module`

**Solution**: Make sure the script tag has `type="module"`:
```html
<script type="module">
    import { myModule } from './js/my-module.js';
</script>
```

### Data not persisting

**Problem**: localStorage data is cleared

**Solution**:
- Check localStorage quota (5-10MB limit)
- Clear browser cache and try again
- Use Chrome DevTools → Application → LocalStorage

### QR code not generating

**Problem**: QR code div is empty

**Solution**:
- Verify QRCode.js script loaded
- Check console for errors
- Ensure valid data passed to QRCode
- Try different data size

### Firebase sync not working

**Problem**: Data not syncing to Firebase

**Solution**:
- Check Firebase config
- Verify authentication
- Check Firebase security rules
- Monitor network tab in DevTools
- Check Firebase console for errors

### Performance issues

**Problem**: Forum is slow

**Solution**:
- Reduce number of rendered posts (pagination)
- Optimize images in profiles
- Use throttling for search
- Clear old data with admin reset
- Monitor memory usage

---

## Contributing

1. Create a feature branch: `git checkout -b feature/my-feature`
2. Make changes following code style
3. Test thoroughly
4. Create pull request with description
5. Request review from team lead
6. Deploy after approval

---

**Last Updated:** November 2026  
**Version:** 2.0.0  
**Maintained by:** RoboJacks Dev Team
