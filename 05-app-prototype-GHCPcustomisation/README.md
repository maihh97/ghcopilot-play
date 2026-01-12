# TaskFlow - Todo List App Prototype

Complete end-to-end demonstration of building an app from a Product Requirements Document (PRD) using GitHub Copilot.

## 📋 What's Inside

This folder demonstrates a complete app development workflow:

1. **PRD Creation** ([generated-prd/PRD.md](generated-prd/PRD.md))
   - Generated using prompt template: `.github/prompts/pocstep1-createappspecPRD.prompt.md`
   - Complete product requirements with user stories, acceptance criteria, and technical specs

2. **Working Application** ([taskflow-app/index.html](taskflow-app/index.html))
   - Built using prompt template: `.github/prompts/pocstep2-buildapp.prompt.md`
   - Single-file HTML/CSS/JavaScript application
   - No build tools or dependencies required

## 🚀 Run the App

### Option 1: Double-Click (Simplest)
1. Navigate to `taskflow-app/`
2. Double-click `index.html`
3. App opens in your default browser

### Option 2: Local Server (Recommended)

**Python:**
```bash
cd taskflow-app
python -m http.server 8000
```
Open: http://localhost:8000

**PowerShell:**
```powershell
cd taskflow-app
Start-Process index.html
```

**VS Code Live Server:**
- Right-click `index.html` → "Open with Live Server"

## ✨ Features Implemented

✅ Create, edit, delete tasks  
✅ Mark tasks complete/incomplete  
✅ Priority levels (High, Medium, Low)  
✅ Categories (Work, Personal, Shopping)  
✅ Due dates with overdue indicators  
✅ Filter by status and category  
✅ Sort by date, priority, or due date  
✅ Real-time search  
✅ Responsive design (mobile + desktop)  
✅ localStorage persistence  

## 📐 Architecture

**Stack:** Pure HTML + CSS + JavaScript (no frameworks)

**Why Single-File?**
- Zero setup friction
- Runs anywhere
- Perfect for prototyping
- Easy to share and demo

**Data Model:**
```javascript
Task {
  id: string
  title: string
  description: string
  status: 'active' | 'completed'
  priority: 'high' | 'medium' | 'low'
  categoryId: string
  dueDate: ISO date string
  createdAt: ISO timestamp
}
```

## 🎯 Learning Objectives

This prototype demonstrates:

1. **PRD-Driven Development**: Starting with clear requirements
2. **Rapid Prototyping**: From spec to working app quickly
3. **Minimal Viable Product**: Focus on core features (P0 only)
4. **GitHub Copilot Workflows**: Using prompt templates for consistency
5. **No-Build Architecture**: Simplicity over tooling complexity

## 📝 How This Was Built

### Step 1: Generate PRD
```
Prompt: "Follow pocstep1-createappspecPRD.prompt.md for a todo list app"
Result: generated-prd/PRD.md (15 functional requirements, data model, milestones)
```

### Step 2: Build App
```
Prompt: "Follow pocstep2-buildapp.prompt.md using the PRD"
Result: taskflow-app/index.html (single-file working prototype)
```

### Step 3: Test & Iterate
- Manual testing in browser
- Verify P0 requirements from PRD
- Polish UI/UX

## 🔧 Customization

### Add New Categories
Edit the `categories` array in the JavaScript:
```javascript
let categories = [
    { id: 'work', name: 'Work', color: '#667eea' },
    { id: 'personal', name: 'Personal', color: '#f093fb' },
    { id: 'yourcat', name: 'Your Category', color: '#ff6b6b' }
];
```

### Change Color Scheme
Modify the CSS gradient in the `<style>` section:
```css
body {
    background: linear-gradient(135deg, #yourcolor1 0%, #yourcolor2 100%);
}
```

### Add Sample Tasks
Edit the `loadFromStorage()` function to add default tasks.

## 🐛 Known Limitations

- localStorage only (data not synced across devices)
- Single user (no authentication)
- No recurring tasks
- No subtasks or task dependencies
- Limited to ~1000 tasks before performance degrades

See [PRD Section 6](generated-prd/PRD.md#6-out-of-scope-non-goals) for full list of non-goals.

## 📚 Next Steps

Want to extend this app? Try these exercises:

1. **Add Dark Mode**: Toggle between light/dark themes
2. **Export Data**: Add JSON export/import functionality
3. **Add Tests**: Use `/tests` to generate unit tests
4. **PWA Support**: Make it installable as a Progressive Web App
5. **Backend Integration**: Connect to Firebase or Supabase

Or follow the prompt: `/plan Add dark mode toggle to TaskFlow app`

## 📖 Files

```
05-app-prototype/
├── README.md                    # This file
├── generated-prd/
│   └── PRD.md                   # Product Requirements Document
└── taskflow-app/
    └── index.html               # Complete application (~20KB)
```
---

**Built with GitHub Copilot** | See [main README](../README.md) for more exercises
