# QA Checklist - TaskFlow Demo Readiness

**Duration**: 5 minutes  
**Browser**: Chrome or Edge (latest)  
**Device**: Desktop + Mobile view

---

## Pre-Demo Checklist

### 1. Environment Setup ✓
- [ ] Open `taskflow-app/index.html` in browser
- [ ] Open browser console (F12) - check for errors
- [ ] Verify page loads with gradient background and "TaskFlow" header

### 2. Test 1: Task Creation (2 min)
- [ ] Click "+ Add Task" button
- [ ] Form appears below controls
- [ ] Enter title: "Demo task for presentation"
- [ ] Set priority: High
- [ ] Set category: Work
- [ ] Set due date: Today
- [ ] Click "Save Task"
- [ ] **VERIFY**: Task appears in list with red HIGH badge
- [ ] **VERIFY**: Task shows Work category badge
- [ ] **VERIFY**: Task shows today's date
- [ ] **VERIFY**: Stats show "1 Total Tasks" and "1 Active"

### 3. Test 2: Task Completion (1 min)
- [ ] Find the task created above
- [ ] Click the checkbox next to the task
- [ ] **VERIFY**: Task title gets strikethrough
- [ ] **VERIFY**: Task becomes slightly transparent
- [ ] **VERIFY**: Stats show "1 Completed" and "0 Active"
- [ ] Click checkbox again (uncheck)
- [ ] **VERIFY**: Strikethrough removed
- [ ] **VERIFY**: Stats show "1 Active" again

### 4. Data Persistence (1 min)
- [ ] Refresh the page (F5)
- [ ] **VERIFY**: Your created task is still there
- [ ] **VERIFY**: Task maintains its completion status
- [ ] **VERIFY**: No console errors after refresh

### 5. Quick UI Check (1 min)
- [ ] Resize browser to mobile width (< 768px)
- [ ] **VERIFY**: Layout adapts (buttons stack, form adjusts)
- [ ] Test filter dropdown: Select "Completed"
- [ ] **VERIFY**: Only completed tasks show (if any)
- [ ] Type in search box: "demo"
- [ ] **VERIFY**: Filters to matching tasks

---

## Pass Criteria
✅ All checkboxes above are checked  
✅ No console errors  
✅ App is responsive  

## If Any Test Fails
1. Clear browser localStorage: `localStorage.clear()` in console
2. Refresh page (F5)
3. Retry test
4. If still failing, report issue with console error details
