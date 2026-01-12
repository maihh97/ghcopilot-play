# Test Plan - TaskFlow Todo List App

## Test Strategy (Prototype-Appropriate)

### Top Risks
1. **Data Loss**: Tasks not persisting to localStorage
2. **Core CRUD Failures**: Unable to create or complete tasks
3. **Browser Compatibility**: localStorage or ES6 features not supported

### Demo-Ready Definition
- ✅ Can create a task and see it in the list
- ✅ Can mark a task as complete and see visual feedback
- ✅ Tasks persist after browser refresh
- ✅ App loads without errors in modern browsers

## Test Scope

### In Scope (Minimal Test Coverage)
1. **Smoke Tests** - Core P0 flows work end-to-end
   - Task creation
   - Task completion toggle
2. **Data Persistence** - localStorage integration works

### Out of Scope (Prototype)
- Performance testing
- Security testing
- Accessibility testing
- Cross-browser matrix (only Chrome/Edge)
- Load testing with large datasets

## Test Types

### 1. Manual Smoke Tests (2 tests)
- **Test 1**: Task Creation Flow (FR-1)
- **Test 2**: Task Completion Flow (FR-4)

### 2. Automated Tests
- Deferred for post-prototype phase

## Exit Criteria

✅ Both smoke tests pass  
✅ No console errors on page load  
✅ Tasks persist after page refresh  
✅ Core UI renders correctly on desktop and mobile  

## Test Execution

**Who**: Developer or QA  
**When**: Before demo  
**Duration**: 5 minutes  
**Environment**: Chrome/Edge latest on Windows
