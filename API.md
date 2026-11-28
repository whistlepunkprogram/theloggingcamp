# API Reference - The Logging Camp

Complete API documentation for all modules.

## Core Module (`js/core.js`)

### AppState

Global application state object.

```javascript
{
    currentUser: UserObject | null,
    posts: Post[],
    roster: RosterMember[],
    scoutingRecords: ScoutingRecord[],
    calendarEvents: CalendarEvent[],
    clockoutLogs: ClockoutLog[],
    shoutouts: Shoutout[],
    settings: SettingsObject,
    notifications: Notification[],
    searchResults: SearchResult[]
}
```

### Functions

#### `initializeApp()`
```javascript
initializeApp(): void

// Initializes the app, loads offline data, and renders UI
import { initializeApp } from './js/core.js';
initializeApp();
```

#### `saveUserData(user)`
```javascript
saveUserData(user: UserObject): void

// Saves user data to localStorage
saveUserData({
    id: 'user_123',
    name: 'John Doe',
    role: 'Programmer',
    tier: 'Student'
});
```

#### `clearUserData()`
```javascript
clearUserData(): void

// Clears current user data
clearUserData();
AppState.currentUser; // null
```

#### `addNotification(message, type, duration)`
```javascript
addNotification(
    message: string,
    type?: 'info' | 'success' | 'error' | 'warning',
    duration?: number
): number

// Returns notification ID
const notifId = addNotification('Post created!', 'success', 3000);
```

#### `applyTheme(theme)`
```javascript
applyTheme(theme: 'dark' | 'light'): void

applyTheme('light');
```

#### `openSearchModal()` / `closeSearchModal()`
```javascript
openSearchModal(): void
closeSearchModal(): void
```

---

## User Profiles Module (`js/profiles.js`)

### UserProfile Class

```javascript
class UserProfile {
    id: string
    name: string
    role: string
    tier: string
    avatar: string
    joinDate: Date
    bio: string
    achievements: Achievement[]
    stats: {
        postsCount: number
        scoutingCount: number
        reputationScore: number
    }

    constructor(id, name, role, tier)
    generateAvatar(): string
    addAchievement(badge): void
    updateStats(type): void
    updateReputationScore(): void
    toJSON(): object
}
```

### AchievementBadges

```javascript
{
    FIRST_POST: {
        id: 'first_post',
        name: 'First Post',
        description: 'Made your first post',
        icon: '📝',
        color: 'blue'
    },
    SCOUT_MASTER: { ... },
    TEAM_PLAYER: { ... },
    QUICK_RESPONDER: { ... },
    NIGHT_OWL: { ... },
    MODERATOR: { ... }
}
```

### Functions

#### `createUserProfile(name, role, tier)`
```javascript
createUserProfile(
    name: string,
    role: string,
    tier?: 'Student' | 'Mentor' | 'Lead' | 'Admin'
): UserProfile

const profile = createUserProfile('Jane Doe', 'Mechanical', 'Mentor');
```

#### `renderUserProfile(user)`
```javascript
renderUserProfile(user: UserProfile): HTMLElement

const element = renderUserProfile(user);
document.getElementById('profile-container').appendChild(element);
```

---

## Search Module (`js/search.js`)

### SearchEngine Class

```javascript
class SearchEngine {
    index: Map<string, SearchMatch[]>

    constructor()
    buildIndex(): void
    tokenize(text: string): string[]
    search(query: string, limit?: number): SearchMatch[]
}
```

### Functions

#### `performSearch(query)`
```javascript
performSearch(query: string): SearchMatch[]

const results = performSearch('competition');
// Results stored in AppState.searchResults
```

#### `renderSearchResults(results)`
```javascript
renderSearchResults(results: SearchMatch[]): string

const html = renderSearchResults(results);
document.getElementById('results').innerHTML = html;
```

---

## Reactions Module (`js/reactions.js`)

### PostReaction Class

```javascript
class PostReaction {
    postId: string
    emoji: string
    users: string[]
    timestamp: Date

    constructor(postId, emoji)
    addUser(userId: string): boolean
    removeUser(userId: string): boolean
    hasUserReacted(userId: string): boolean
    getCount(): number
}
```

### ReactionEmojis

```javascript
{
    THUMBS_UP: '👍',
    HEART: '❤️',
    FIRE: '🔥',
    LAUGH: '😂',
    THINKING: '🤔',
    ROCKET: '🚀',
    PARTY: '🎉',
    AWARD: '🏆'
}
```

### Functions

#### `addReactionToPost(postId, emoji, userId)`
```javascript
addReactionToPost(
    postId: string,
    emoji: string,
    userId: string
): boolean

const added = addReactionToPost('post_123', '👍', 'user_456');
```

#### `removeReactionFromPost(postId, emoji, userId)`
```javascript
removeReactionFromPost(
    postId: string,
    emoji: string,
    userId: string
): boolean

const removed = removeReactionFromPost('post_123', '👍', 'user_456');
```

#### `getPostReactions(postId)`
```javascript
getPostReactions(postId: string): PostReaction[]

const reactions = getPostReactions('post_123');
// Returns all reactions on the post
```

#### `renderReactionButtons(postId, currentUserId)`
```javascript
renderReactionButtons(postId: string, currentUserId: string): string

const html = renderReactionButtons('post_123', 'user_456');
```

---

## Notifications Module (`js/notifications.js`)

### NotificationManager Class

```javascript
class NotificationManager {
    subscribers: Map<string, Function[]>
    notificationQueue: Notification[]

    subscribe(event: string, callback: Function): void
    unsubscribe(event: string, callback: Function): void
    emit(event: string, data: any): void
    notify(title: string, message: string, options?: object): Notification
}
```

### NotificationEvents

```javascript
{
    NEW_POST: 'new_post',
    NEW_REPLY: 'new_reply',
    NEW_MESSAGE: 'new_message',
    MEMBER_JOINED: 'member_joined',
    MEMBER_LEFT: 'member_left',
    POST_LIKED: 'post_liked',
    POST_PINNED: 'post_pinned',
    ACHIEVEMENT_EARNED: 'achievement_earned',
    ALERT: 'alert'
}
```

### Manager Instance

```javascript
export const notificationManager = new NotificationManager();

// Subscribe to events
notificationManager.subscribe('new_post', (data) => {
    console.log('New post:', data);
});

// Emit events
notificationManager.emit('new_post', {
    author: 'John Doe',
    text: 'Post content'
});

// Show notifications
notificationManager.notify('Title', 'Message', {
    type: 'success',
    duration: 3000
});
```

### Functions

#### `requestNotificationPermission()`
```javascript
requestNotificationPermission(): void

// Request browser notification permission
requestNotificationPermission();
```

#### `notifyNewPost(author, preview)`
```javascript
notifyNewPost(author: string, preview: string): Notification

notifyNewPost('Jane Doe', 'Check out this new feature...');
```

#### `notifyNewReply(author, preview)`
```javascript
notifyNewReply(author: string, preview: string): Notification

notifyNewReply('John Doe', 'Great idea!');
```

#### `notifyMemberActivity(member, action)`
```javascript
notifyMemberActivity(
    member: string,
    action: 'joined' | 'left' | 'online' | 'offline'
): Notification

notifyMemberActivity('Jane Doe', 'joined');
```

#### `notifyAchievementEarned(user, badge)`
```javascript
notifyAchievementEarned(user: string, badge: Badge): Notification

notifyAchievementEarned('John Doe', AchievementBadges.SCOUT_MASTER);
```

#### `notifyAlert(title, message, options)`
```javascript
notifyAlert(
    title: string,
    message: string,
    options?: object
): Notification

notifyAlert('Warning', 'Important announcement!', { duration: 5000 });
```

#### `renderNotification(notification)`
```javascript
renderNotification(notification: Notification): string

const html = renderNotification(notification);
```

---

## Type Definitions

### UserObject
```typescript
{
    id: string
    name: string
    role: string
    tier: 'Student' | 'Mentor' | 'Lead' | 'Admin'
    avatar: string
    joinDate: Date
    bio?: string
    achievements: Achievement[]
    stats: {
        postsCount: number
        scoutingCount: number
        reputationScore: number
    }
}
```

### Post
```typescript
{
    id: string
    author: string
    text: string
    timestamp: number
    reactions?: PostReaction[]
    replies?: Reply[]
    pinned?: boolean
    engagementScore?: number
}
```

### RosterMember
```typescript
{
    id: string
    name: string
    role: string
    tier: 'Student' | 'Mentor' | 'Lead' | 'Admin'
    online: boolean
    lastSeen: number
}
```

### Achievement
```typescript
{
    id: string
    name: string
    description: string
    icon: string
    color: string
    earnedAt: Date
}
```

### Notification
```typescript
{
    id: number
    title: string
    message: string
    type: 'info' | 'success' | 'error' | 'warning'
    timestamp: Date
    icon?: string
    clickAction?: Function
}
```

### SearchMatch
```typescript
{
    type: 'post' | 'member' | 'author' | 'role'
    id: string
    score: number
    rank: number
}
```

---

## Events

### Global Events

```javascript
// Listen for new posts
notificationManager.subscribe('new_post', (post) => {
    console.log('New post:', post);
});

// Listen for member activity
notificationManager.subscribe('member_joined', (member) => {
    console.log('Member joined:', member);
});

// Listen for achievements
notificationManager.subscribe('achievement_earned', (data) => {
    console.log('Achievement unlocked:', data);
});
```

### Keyboard Events

```javascript
// ESC - Close modals
// CMD+K / CTRL+K - Open search
// CTRL+Enter - Submit post
// Alt+T - Toggle theme
```

---

## LocalStorage API

### Key Constants

```javascript
// Keys for data storage
ACTIVE_LOCAL_USER_KEY: 'logging_camp_active_user'
OFFLINE_SCOUT_VAULT: 'logging_camp_scout_vault'
SETTINGS_KEY: 'logging_camp_settings'
```

### Usage

```javascript
// Save
localStorage.setItem('key', JSON.stringify(data));

// Load
const data = JSON.parse(localStorage.getItem('key'));

// Delete
localStorage.removeItem('key');

// Clear all
localStorage.clear();
```

---

## Best Practices

### Error Handling

```javascript
try {
    const result = performSearch(query);
} catch (error) {
    console.error('Search failed:', error);
    addNotification('Search error', 'error');
}
```

### Async Operations

```javascript
// Use async/await for Firebase
async function savePost(post) {
    try {
        await updateDoc(ref(fbDb, `posts/${post.id}`), post);
    } catch (error) {
        addNotification('Failed to save', 'error');
    }
}
```

### Performance

```javascript
// Debounce search
let searchTimeout;
function handleSearch(query) {
    clearTimeout(searchTimeout);
    searchTimeout = setTimeout(() => {
        performSearch(query);
    }, 300);
}

// Throttle scroll events
let lastScroll = 0;
function handleScroll() {
    const now = Date.now();
    if (now - lastScroll > 100) {
        // Do something
        lastScroll = now;
    }
}
```

---

**Last Updated:** November 2026  
**Version:** 2.0.0
