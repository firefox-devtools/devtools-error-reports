# DevTools Toolbox Error Analysis - Component (React) Errors
**Total Errors**: 512

## Overview

The analysis reveals 512 component (React) errors, with the most common error being 'TypeError' (52.5%). **93.4% occur on release**. Windows users account for 80.1% of all errors.

## Platform Distribution

- **Windows**: 410 errors (80.1%)
- **Linux**: 59 errors (11.5%)
- **Darwin**: 43 errors (8.4%)

## Channel Distribution

- **release**: 478 errors (93.4%)
- **aurora**: 15 errors (2.9%)
- **beta**: 14 errors (2.7%)
- **nightly**: 3 errors (0.6%)
- **default**: 2 errors (0.4%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 199 errors (38.9%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (192), aurora (5), beta (1), default (1)
- Platforms: Windows (164), Linux (29), Darwin (6)

### 2. Invariant Violation in AnimationListContainer - 131 errors (25.6%)

**Component:**
- Primary: `AnimationListContainer`

**Error location:**
```
invariant@resource://devtools/client/shared/vendor/react-dom.mjs:30:15
```

**Affected:**
- Channels: release (114), beta (13), aurora (2), nightly (2)
- Platforms: Windows (107), Darwin (15), Linux (9)

### 3. TypeError in HTMLPreview - 20 errors (3.9%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (20)
- Platforms: Windows (12), Darwin (8)

### 4. undefined in RequestListContentComponent - 19 errors (3.7%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (17), aurora (2)
- Platforms: Windows (18), Linux (1)

### 5. undefined in JSTerm - 9 errors (1.8%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (9)
- Platforms: Windows (9)

### 6. undefined in Connect(MonitorPanel) - 8 errors (1.6%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (8)
- Platforms: Windows (8)

### 7. undefined in ResponsePanel - 8 errors (1.6%)

**Component:**
- Primary: `ResponsePanel`

**Affected:**
- Channels: release (8)
- Platforms: Windows (8)

### 8. TypeError in KeyframesProgressBar - 6 errors (1.2%)

**Component:**
- Primary: `KeyframesProgressBar`

**Error location:**
```
simulateAnimationForKeyframesProgressBar@resource://devtools/client/inspector/animation/animation.js:725:7
```

**Affected:**
- Channels: release (6)
- Platforms: Darwin (3), Windows (2), Linux (1)

### 9. TypeError in RequestListColumnWaterfall - 5 errors (1.0%)

**Component:**
- Primary: `RequestListColumnWaterfall`

**Error location:**
```
requestData@resource://devtools/client/netmonitor/src/connector/index.js:531:5
```

**Affected:**
- Channels: release (5)
- Platforms: Windows (4), Darwin (1)

### 10. TypeError in WelcomeBox - 5 errors (1.0%)

**Component:**
- Primary: `WelcomeBox`

**Error location:**
```
stringifyFromElectronKey@resource://devtools/client/shared/key-shortcuts.js:221:5
```

**Affected:**
- Channels: release (5)
- Platforms: Windows (3), Linux (2)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 199 occurrences (38.9%)
2. **Invariant Violation in AnimationListContainer** - 131 occurrences (25.6%)
3. **TypeError in HTMLPreview** - 20 occurrences (3.9%)
4. **undefined in RequestListContentComponent** - 19 occurrences (3.7%)
5. **undefined in JSTerm** - 9 occurrences (1.8%)
6. **undefined in Connect(MonitorPanel)** - 8 occurrences (1.6%)
7. **undefined in ResponsePanel** - 8 occurrences (1.6%)
8. **TypeError in KeyframesProgressBar** - 6 occurrences (1.2%)
9. **TypeError in RequestListColumnWaterfall** - 5 occurrences (1.0%)
10. **TypeError in WelcomeBox** - 5 occurrences (1.0%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 38.9% of all errors (199 occurrences)
- 2. **release channel dominance**: 93.4% of errors are from release
- 3. **Platform-specific**: TypeError in ConsoleSettings is predominantly on Windows (164/199 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 38.9% of all errors

**Priority 2: Invariant Violation in AnimationListContainer**
  - File location: `devtools/client/shared/vendor/react-dom.mjs:30:15`
  - Impact: 25.6% of all errors

**Priority 3: TypeError in HTMLPreview**
  - Impact: 3.9% of all errors

**Priority 4: undefined in RequestListContentComponent**
  - Impact: 3.7% of all errors

**Priority 5: undefined in JSTerm**
  - Impact: 1.8% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

512 errors recorded in the last 7 days. Top issues: TypeError in ConsoleSettings (199 errors), Invariant Violation in AnimationListContainer (131 errors), TypeError in HTMLPreview (20 errors). release channel represents 93.4% of errors. Windows accounts for 80.1% of errors.
