# DevTools Toolbox Error Analysis - Component (React) Errors
**Total Errors**: 421

## Overview

The analysis reveals 421 component (React) errors, with the most common error being 'TypeError' (53.7%). **93.8% occur on release**. Windows users account for 76.2% of all errors.

## Platform Distribution

- **Windows**: 321 errors (76.2%)
- **Darwin**: 55 errors (13.1%)
- **Linux**: 45 errors (10.7%)

## Channel Distribution

- **release**: 395 errors (93.8%)
- **aurora**: 11 errors (2.6%)
- **beta**: 8 errors (1.9%)
- **nightly**: 7 errors (1.7%)

## Error Breakdown by Category

### 1. Invariant Violation in AnimationListContainer - 115 errors (27.3%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
invariant@resource://devtools/client/shared/vendor/react-dom.mjs:30:15
```

**Affected:**
- Channels: release (111), nightly (3), aurora (1)
- Platforms: Windows (84), Darwin (20), Linux (11)

### 2. TypeError in ConsoleSettings - 98 errors (23.3%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (96), aurora (2)
- Platforms: Windows (74), Linux (19), Darwin (5)

### 3. TypeError in HTMLPreview - 66 errors (15.7%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (66)
- Platforms: Windows (51), Darwin (15)

### 4. undefined in RequestListContentComponent - 14 errors (3.3%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (14)
- Platforms: Windows (10), Linux (3), Darwin (1)

### 5. TypeError in ToolboxToolbar - 14 errors (3.3%)

**Component:**
- Primary: `ToolboxToolbar`

**Error location:**
```
render@resource://devtools/client/framework/components/ToolboxToolbar.js:548:32
```

**Affected:**
- Channels: release (14)
- Platforms: Darwin (14)

### 6. TypeError in AnimationListContainer - 11 errors (2.6%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
getStr@resource://devtools/client/inspector/animation/utils/l10n.js:49:15
```

**Affected:**
- Channels: beta (8), aurora (3)
- Platforms: Windows (10), Linux (1)

### 7. TypeError in WelcomeBox - 8 errors (1.9%)

**Component:**
- Primary: `WelcomeBox`

**Error location:**
```
stringifyFromElectronKey@resource://devtools/client/shared/key-shortcuts.js:221:5
```

**Affected:**
- Channels: release (8)
- Platforms: Windows (8)

### 8. TypeError in Connect(Outline) - 5 errors (1.2%)

**Component:**
- Primary: `Connect(Outline)`

**Error location:**
```
mapStateToProps@resource://devtools/client/debugger/src/components/PrimaryPanes/Outline.js:517:79
```

**Affected:**
- Channels: nightly (3), release (2)
- Platforms: Windows (3), Linux (2)

### 9. undefined in JSTerm - 5 errors (1.2%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (5)
- Platforms: Windows (5)

### 10. undefined in ResponsePanel - 5 errors (1.2%)

**Component:**
- Primary: `ResponsePanel`

**Affected:**
- Channels: release (5)
- Platforms: Windows (5)

## Top Error Types Summary

1. **Invariant Violation in AnimationListContainer** - 115 occurrences (27.3%)
2. **TypeError in ConsoleSettings** - 98 occurrences (23.3%)
3. **TypeError in HTMLPreview** - 66 occurrences (15.7%)
4. **undefined in RequestListContentComponent** - 14 occurrences (3.3%)
5. **TypeError in ToolboxToolbar** - 14 occurrences (3.3%)
6. **TypeError in AnimationListContainer** - 11 occurrences (2.6%)
7. **TypeError in WelcomeBox** - 8 occurrences (1.9%)
8. **TypeError in Connect(Outline)** - 5 occurrences (1.2%)
9. **undefined in JSTerm** - 5 occurrences (1.2%)
10. **undefined in ResponsePanel** - 5 occurrences (1.2%)

## Actionable Insights

- 1. **Invariant Violation in AnimationListContainer** accounts for 27.3% of all errors (115 occurrences)
- 2. **release channel dominance**: 93.8% of errors are from release
- 3. **Platform-specific**: TypeError in ToolboxToolbar is predominantly on Darwin (14/14 errors)

## Recommendations

**Priority 1: Invariant Violation in AnimationListContainer**
  - File location: `devtools/client/shared/vendor/react-dom.mjs:30:15`
  - Impact: 27.3% of all errors

**Priority 2: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 23.3% of all errors

**Priority 3: TypeError in HTMLPreview**
  - Impact: 15.7% of all errors

**Priority 4: undefined in RequestListContentComponent**
  - Impact: 3.3% of all errors

**Priority 5: TypeError in ToolboxToolbar**
  - File location: `devtools/client/framework/components/ToolboxToolbar.js:548:32`
  - Impact: 3.3% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

421 errors recorded in the last 7 days. Top issues: Invariant Violation in AnimationListContainer (115 errors), TypeError in ConsoleSettings (98 errors), TypeError in HTMLPreview (66 errors). release channel represents 93.8% of errors. Windows accounts for 76.2% of errors.
