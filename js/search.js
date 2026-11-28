/**
 * Search Module
 * Full-text search across posts, users, and content
 */

import { AppState } from './core.js';

export class SearchEngine {
    constructor() {
        this.index = new Map();
        this.buildIndex();
    }

    buildIndex() {
        // Index all posts
        AppState.posts.forEach((post, idx) => {
            this.indexContent('post', post.id, post.text, idx);
            if (post.author) {
                this.indexContent('author', post.id, post.author, idx);
            }
        });

        // Index all roster members
        AppState.roster.forEach((member, idx) => {
            this.indexContent('member', member.id, member.name, idx);
            this.indexContent('role', member.id, member.role, idx);
        });
    }

    indexContent(type, id, content, rank) {
        const tokens = this.tokenize(content);
        tokens.forEach(token => {
            if (!this.index.has(token)) {
                this.index.set(token, []);
            }
            this.index.get(token).push({ type, id, rank });
        });
    }

    tokenize(text) {
        return text
            .toLowerCase()
            .split(/\s+/)
            .filter(t => t.length > 2)
            .map(t => t.replace(/[^\w]/g, ''));
    }

    search(query, limit = 20) {
        if (!query || query.length < 2) return [];

        const tokens = this.tokenize(query);
        const results = new Map();

        tokens.forEach(token => {
            const matches = this.index.get(token) || [];
            matches.forEach(match => {
                const key = `${match.type}:${match.id}`;
                if (!results.has(key)) {
                    results.set(key, { ...match, score: 0 });
                }
                results.get(key).score += (tokens.length / matches.length);
            });
        });

        return Array.from(results.values())
            .sort((a, b) => b.score - a.score)
            .slice(0, limit);
    }
}

export function performSearch(query) {
    const engine = new SearchEngine();
    const results = engine.search(query);
    AppState.searchResults = results;
    return results;
}

export function renderSearchResults(results) {
    if (results.length === 0) {
        return '<div class="p-4 text-center text-blue-300">No results found</div>';
    }

    return results.map(result => {
        if (result.type === 'post') {
            const post = AppState.posts.find(p => p.id === result.id);
            return renderPostSearchResult(post);
        } else if (result.type === 'member') {
            const member = AppState.roster.find(m => m.id === result.id);
            return renderMemberSearchResult(member);
        }
        return '';
    }).join('');
}

function renderPostSearchResult(post) {
    if (!post) return '';
    return `
        <div class="search-result-item border-l-4 border-amber-400">
            <div class="font-semibold text-white">${post.author || 'Anonymous'}</div>
            <div class="text-sm text-blue-200 truncate">${post.text.substring(0, 100)}...</div>
            <div class="text-xs text-blue-400 mt-1">Post • ${new Date(post.timestamp).toLocaleDateString()}</div>
        </div>
    `;
}

function renderMemberSearchResult(member) {
    if (!member) return '';
    return `
        <div class="search-result-item border-l-4 border-green-400">
            <div class="font-semibold text-white">${member.name}</div>
            <div class="text-sm text-blue-200">${member.role}</div>
            <div class="text-xs text-blue-400 mt-1">Team Member</div>
        </div>
    `;
}

console.log('✅ Search module loaded');
