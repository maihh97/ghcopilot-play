# GitHub Copilot Demo Repository - AI Agent Instructions

## Repository Purpose
This is a **learning/demonstration repository** designed to teach developers how to effectively use GitHub Copilot. It contains progressive exercises (numbered 01-07+) that demonstrate different Copilot capabilities through hands-on practice.

## Architecture & Structure

### Exercise Progression Pattern
Each numbered folder (`01-code-generation-js`, `02-function-implementation-python`, etc.) follows this structure:
- **README.md**: Exercise instructions, learning objectives, and expected outcomes
- **Code files**: Practice files with TODO comments and partially implemented code
- **Pattern**: Intentionally incomplete code designed for Copilot completion

### Key Directories
- `01-code-generation-js/`: JavaScript basics - simple function completions
- `02-function-implementation-python/`: Python - implementing from docstrings
- `03-test-generation/`: Automated test creation with pytest
- `04-algorithms/`: Classic algorithms (binary search, quicksort, etc.)
- `docs/`: GitHub Copilot tips and command reference
- `examples/`: Additional practice patterns (regex, algorithms)

## Critical Developer Workflows

### When Creating New Exercises
1. **Naming Convention**: Use format `NN-description` where NN is sequential number
2. **Required Files**: Each exercise needs README.md with Goal, Instructions, Tips, Expected Outcome
3. **Code Pattern**: Include:
   - Descriptive docstrings/comments (this is what Copilot learns from)
   - TODO comments to guide learner
   - `pass` statements in Python or empty function bodies in JS/TS
   - Type hints in Python, JSDoc in JavaScript

### Testing Pattern
- Tests use pytest (Python) or jest (JavaScript)
- Test files located in `03-test-generation/` demonstrate the `/tests` command
- Example: `test_calculator.py` imports from `02-function-implementation-python/calculator.py`

## Project-Specific Conventions

### Documentation Style for Copilot Training
**Python docstrings** must include:
```python
"""
Brief description.

Args:
    param: Description
    
Returns:
    Description
    
Raises:
    ExceptionType: When it's raised
"""
```

**JavaScript comments** pattern:
```javascript
/**
 * Function description
 * @param {type} name - Description
 * @returns {type} Description
 */
```

### Intentional Incompleteness
- Code files are **deliberately incomplete** - this is by design
- `pass`, `// TODO`, and empty implementations signal "Copilot practice here"
- Don't "fix" incomplete code - learners complete it using Copilot

### Cross-File References
- Test files import from previous exercises (e.g., `from ..02-function-implementation-python.calculator import Calculator`)
- Each exercise builds conceptually on previous ones but files are independent

## What NOT to Do

❌ **Don't implement TODO sections** - they're learning exercises
❌ **Don't remove `pass` statements** - learners delete these while practicing
❌ **Don't add full implementations** - defeats the teaching purpose
❌ **Don't reorganize folder numbering** without updating all cross-references

## AI Agent Guidance

### When Adding New Exercises
1. Find the highest numbered folder (e.g., `07-regex-patterns`)
2. Create new folder as next number: `08-new-exercise/`
3. Include README.md with standard sections (Goal, Instructions, Tips, Expected Outcome)
4. Add practice files with TODO comments and docstrings
5. Update main README.md to list the new exercise

### When Modifying Existing Exercises
- Preserve the TODO/incomplete pattern
- Enhance docstrings to make them more descriptive (helps Copilot)
- Add comments explaining the "why" behind patterns
- Update README.md if learning objectives change

### When Creating Code Examples
- Prioritize **clear docstrings** over implementation
- Use **type hints** (Python) and **JSDoc** (JavaScript) 
- Add **comments explaining concepts**, not just what code does
- Include **error handling patterns** in docstrings (e.g., "Raise ValueError if...")

## Quick Reference

**File locations for common tasks:**
- Copilot tips/shortcuts: `docs/copilot-tips.md`
- Main learning path: Root `README.md`
- Test patterns: `03-test-generation/test_calculator.py`
- Algorithm examples: `04-algorithms/sorting-searching.py`