# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-09-20 17:45 to 2026-10-11 23:44
**Total Errors**: 303

## Overview

The analysis reveals 303 component (React) errors, with the most common error being 'TypeError' (68.0%). **92.7% occur on release**. Windows users account for 69.0% of all errors.

## Platform Distribution

- **Windows**: 209 errors (69.0%)
- **Darwin**: 48 errors (15.8%)
- **Linux**: 46 errors (15.2%)

## Channel Distribution

- **release**: 281 errors (92.7%)
- **aurora**: 11 errors (3.6%)
- **default**: 8 errors (2.6%)
- **nightly**: 3 errors (1.0%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 127 errors (41.9%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (126), nightly (1)
- Platforms: Windows (98), Linux (19), Darwin (10)

### 2. TypeError in HTMLPreview - 22 errors (7.3%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (19), aurora (3)
- Platforms: Darwin (19), Windows (3)

### 3. undefined in RequestListContentComponent - 19 errors (6.3%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (19)
- Platforms: Windows (11), Linux (7), Darwin (1)

### 4. TypeError in MenuButton - 10 errors (3.3%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (10)
- Platforms: Windows (9), Darwin (1)

### 5. TypeError in Editor - 8 errors (2.6%)

**Component:**
- Primary: `Editor`

**Error location:**
```
zr@resource://devtools/client/shared/sourceeditor/codemirror6/codemirror6.bundle.mjs:1:157386
```

**Affected:**
- Channels: release (4), aurora (3), nightly (1)
- Platforms: Windows (5), Darwin (3)

### 6. InternalError in RequestListColumnInitiator - 8 errors (2.6%)

**Component:**
- Primary: `RequestListColumnInitiator`

**Error location:**
```
getUrlBaseName@resource://devtools/client/netmonitor/src/utils/request-utils.js:254:37
```

**Affected:**
- Channels: release (8)
- Platforms: Windows (8)

### 7. TypeError in KeyframesProgressBar - 7 errors (2.3%)

**Component:**
- Primary: `KeyframesProgressBar`

**Error location:**
```
simulateAnimationForKeyframesProgressBar@resource://devtools/client/inspector/animation/animation.js:725:7
```

**Affected:**
- Channels: default (7)
- Platforms: Darwin (7)

### 8. undefined in RequestListColumnFile - 6 errors (2.0%)

**Component:**
- Primary: `RequestListColumnFile`

**Affected:**
- Channels: release (6)
- Platforms: Windows (6)

### 9. undefined in Connect(MonitorPanel) - 6 errors (2.0%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (6)
- Platforms: Windows (6)

### 10. TypeError in RequestListColumnWaterfall - 6 errors (2.0%)

**Component:**
- Primary: `RequestListColumnWaterfall`

**Error location:**
```
requestData@resource://devtools/client/netmonitor/src/connector/index.js:531:5
```

**Affected:**
- Channels: release (6)
- Platforms: Windows (5), Linux (1)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 127 occurrences (41.9%)
2. **TypeError in HTMLPreview** - 22 occurrences (7.3%)
3. **undefined in RequestListContentComponent** - 19 occurrences (6.3%)
4. **TypeError in MenuButton** - 10 occurrences (3.3%)
5. **TypeError in Editor** - 8 occurrences (2.6%)
6. **InternalError in RequestListColumnInitiator** - 8 occurrences (2.6%)
7. **TypeError in KeyframesProgressBar** - 7 occurrences (2.3%)
8. **undefined in RequestListColumnFile** - 6 occurrences (2.0%)
9. **undefined in Connect(MonitorPanel)** - 6 occurrences (2.0%)
10. **TypeError in RequestListColumnWaterfall** - 6 occurrences (2.0%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 41.9% of all errors (127 occurrences)
- 2. **release channel dominance**: 92.7% of errors are from release
- 3. **Platform-specific**: TypeError in HTMLPreview is predominantly on Darwin (19/22 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 41.9% of all errors

**Priority 2: TypeError in HTMLPreview**
  - Impact: 7.3% of all errors

**Priority 3: undefined in RequestListContentComponent**
  - Impact: 6.3% of all errors

**Priority 4: TypeError in MenuButton**
  - File location: `devtools/client/shared/components/menu/MenuButton.js:135:17`
  - Impact: 3.3% of all errors

**Priority 5: TypeError in Editor**
  - File location: `devtools/client/shared/sourceeditor/codemirror6/codemirror6.bundle.mjs:1:157386`
  - Impact: 2.6% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

303 errors recorded from 2026-09-20 17:45 to 2026-10-11 23:44. Top issues: TypeError in ConsoleSettings (127 errors), TypeError in HTMLPreview (22 errors), undefined in RequestListContentComponent (19 errors). release channel represents 92.7% of errors. Windows accounts for 69.0% of errors.
