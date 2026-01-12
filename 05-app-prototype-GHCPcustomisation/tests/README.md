# TaskFlow Tests

This folder contains test artifacts for the TaskFlow todo list application.

## Test Organization

```
tests/
├── TEST_PLAN.md           # Overall test strategy and scope
├── QA_CHECKLIST.md        # 5-minute manual demo readiness checklist
└── README.md              # This file
```

## Test Types

### Manual Smoke Tests (Primary)
Since TaskFlow is a single-file HTML/CSS/JavaScript prototype with no build process, we use **manual smoke tests** for rapid validation.

**2 Critical Tests:**
1. **Task Creation** - Verify users can create tasks with all metadata
2. **Task Completion** - Verify completion toggle works and persists

## How to Run Tests

### Quick Test (5 minutes)

1. **Open the app**
   ```powershell
   Start-Process <POWERSHELL_COMMAND>
   ```

2. **Open browser console** (F12) - Watch for errors

3. **Follow the QA Checklist**
   - Open [QA_CHECKLIST.md](QA_CHECKLIST.md)
   - Execute each test step
   - Check off items as you verify them

4. **Pass/Fail Determination**
   - **PASS**: All checkboxes checked, no console errors
   - **FAIL**: Any checkbox unchecked or console errors present

### Manual Test Steps

#### Test 1: Task Creation (FR-1)
**Goal**: Verify task creation with full metadata

**Steps:**
1. Click "+ Add Task" button
2. Enter task title: "Test task for validation"
3. Enter description: "This is a test description"
4. Select priority: High
5. Select category: Work
6. Set due date: Today's date
7. Click "Save Task"

**Expected Results:**
- ✅ Form closes automatically
- ✅ Task appears in the task list
- ✅ Task shows red "HIGH" badge
- ✅ Task shows "Work" category badge
- ✅ Task shows today's date with "Today" label
- ✅ Stats update: Total = previous + 1, Active = previous + 1
- ✅ No console errors

**Pass Criteria**: All expected results verified

---

#### Test 2: Task Completion Toggle (FR-4)
**Goal**: Verify completion status toggle and visual feedback

**Steps:**
1. Find any active task in the list
2. Note the task title
3. Click the checkbox next to the task
4. Observe visual changes
5. Check stats dashboard
6. Click checkbox again (to uncheck)

**Expected Results:**
- ✅ **On first click (mark complete):**
  - Task title gets strikethrough decoration
  - Task opacity reduces (appears faded)
  - Stats: Completed count increases by 1
  - Stats: Active count decreases by 1
- ✅ **On second click (mark active):**
  - Strikethrough removed
  - Full opacity restored
  - Stats: Active count increases by 1
  - Stats: Completed count decreases by 1
- ✅ No console errors during toggles

**Pass Criteria**: All expected results verified

---

#### Bonus Test: Data Persistence
**Goal**: Verify localStorage integration

**Steps:**
1. Create a new task (any data)
2. Note the task title
3. Refresh the page (F5 or Ctrl+R)
4. Look for the task you created

**Expected Results:**
- ✅ Page reloads successfully
- ✅ Previously created task is still visible
- ✅ Task data is identical (title, priority, category, etc.)
- ✅ Stats are correct
- ✅ No console errors

**Pass Criteria**: All expected results verified

## Common Failures & Fixes

### Issue 1: Task Not Appearing After Creation
**Symptom**: Click "Save Task" but nothing appears in list  
**Check**:
- Console for JavaScript errors
- Title field was filled (required field)
**Fix**:
- Clear localStorage: `localStorage.clear()` in console
- Refresh page and retry

### Issue 2: Tasks Disappear on Refresh
**Symptom**: Tasks not persisting after F5  
**Check**:
- Browser is not in Incognito/Private mode
- localStorage is enabled in browser settings
**Fix**:
- Use normal browsing mode
- Check browser privacy settings

### Issue 3: Checkbox Not Working
**Symptom**: Clicking checkbox does nothing  
**Check**:
- Console for JavaScript errors
- Browser compatibility (use Chrome/Edge)
**Fix**:
- Try a different task
- Clear cache and reload

### Issue 4: Visual Styling Issues
**Symptom**: No colors, broken layout  
**Check**:
- Entire HTML file loaded correctly
- Network tab shows no failed resources
**Fix**:
- Hard refresh: Ctrl+Shift+R
- View page source - verify `<style>` tag exists

## Browser Requirements

**Supported (Tested):**
- ✅ Chrome 120+
- ✅ Edge 120+

**Expected to Work:**
- Firefox 121+
- Safari 17+

**Not Supported:**
- IE11 and below
- Very old browser versions

## Test Environment Setup

**No setup required!** The app is a single HTML file with no dependencies.

**Optional for better testing:**
1. Install browser extension: "Web Developer Tools"
2. Use responsive design mode (F12 → Toggle device toolbar)
3. Clear localStorage before each test run for clean state:
   ```javascript
   localStorage.clear()
   location.reload()
   ```

## Automated Testing (Future)

For post-prototype phase, consider:
- **Playwright** or **Cypress** for E2E tests
- **Jest** for unit testing extracted business logic
- **Lighthouse** for performance/accessibility audits

Current phase: Manual testing is sufficient for demo validation.

## Test Results

After running tests, document results:

**Test Run**: [Date]  
**Tester**: [Name]  
**Browser**: [Chrome/Edge/etc]  
**Results**: PASS / FAIL  
**Issues Found**: [List any issues]  

---

**Questions?** See [BUILD-SUMMARY.md](../BUILD-SUMMARY.md) for technical details.
