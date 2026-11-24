# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-09-17 19:52 to 2026-10-04 23:12
**Total Errors**: 282

## Overview

The analysis reveals 282 component (React) errors, with the most common error being 'TypeError' (70.6%). **92.2% occur on release**. Windows users account for 72.7% of all errors.

## Platform Distribution

- **Windows**: 205 errors (72.7%)
- **Linux**: 47 errors (16.7%)
- **Darwin**: 30 errors (10.6%)

## Channel Distribution

- **release**: 260 errors (92.2%)
- **aurora**: 22 errors (7.8%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 119 errors (42.2%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (112), aurora (7)
- Platforms: Windows (93), Linux (17), Darwin (9)

### 2. TypeError in HTMLPreview - 34 errors (12.1%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (31), aurora (3)
- Platforms: Windows (19), Darwin (15)

### 3. undefined in RequestListContentComponent - 16 errors (5.7%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (15), aurora (1)
- Platforms: Windows (13), Linux (3)

### 4. TypeError in WelcomeBox - 15 errors (5.3%)

**Component:**
- Primary: `WelcomeBox`

**Error location:**
```
stringifyFromElectronKey@resource://devtools/client/shared/key-shortcuts.js:228:5
```

**Affected:**
- Channels: release (15)
- Platforms: Linux (13), Windows (2)

### 5. InternalError in ResponsePanel - 7 errors (2.5%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (7)
- Platforms: Windows (4), Linux (3)

### 6. InternalError in Connect(MonitorPanel) - 6 errors (2.1%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Error location:**
```
parseFilters@resource://devtools/client/netmonitor/src/utils/filter-text-utils.js:59:23
```

**Affected:**
- Channels: release (3), aurora (3)
- Platforms: Windows (5), Linux (1)

### 7. NS_ERROR_MALFORMED_URI in HTMLPreview - 6 errors (2.1%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
#updatePreview@resource://devtools/client/netmonitor/src/components/previews/HtmlPreview.js:61:29
```

**Affected:**
- Channels: release (5), aurora (1)
- Platforms: Linux (3), Windows (3)

### 8. undefined in Connect(MonitorPanel) - 6 errors (2.1%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (5), aurora (1)
- Platforms: Windows (6)

### 9. undefined in JSTerm - 5 errors (1.8%)

**Component:**
- Primary: `JSTerm`

**Affected:**
- Channels: release (5)
- Platforms: Windows (5)

### 10. TypeError in ResponsePanel - 5 errors (1.8%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
renderJsonHtmlAndSource@resource://devtools/client/netmonitor/src/components/request-details/ResponsePanel.js:346:9
```

**Affected:**
- Channels: release (5)
- Platforms: Windows (5)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 119 occurrences (42.2%)
2. **TypeError in HTMLPreview** - 34 occurrences (12.1%)
3. **undefined in RequestListContentComponent** - 16 occurrences (5.7%)
4. **TypeError in WelcomeBox** - 15 occurrences (5.3%)
5. **InternalError in ResponsePanel** - 7 occurrences (2.5%)
6. **InternalError in Connect(MonitorPanel)** - 6 occurrences (2.1%)
7. **NS_ERROR_MALFORMED_URI in HTMLPreview** - 6 occurrences (2.1%)
8. **undefined in Connect(MonitorPanel)** - 6 occurrences (2.1%)
9. **undefined in JSTerm** - 5 occurrences (1.8%)
10. **TypeError in ResponsePanel** - 5 occurrences (1.8%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 42.2% of all errors (119 occurrences)
- 2. **release channel dominance**: 92.2% of errors are from release
- 3. **Platform-specific**: undefined in RequestListContentComponent is predominantly on Windows (13/16 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 42.2% of all errors

**Priority 2: TypeError in HTMLPreview**
  - Impact: 12.1% of all errors

**Priority 3: undefined in RequestListContentComponent**
  - Impact: 5.7% of all errors

**Priority 4: TypeError in WelcomeBox**
  - File location: `devtools/client/shared/key-shortcuts.js:228:5`
  - Impact: 5.3% of all errors

**Priority 5: InternalError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/utils/request-utils.js:719:51`
  - Impact: 2.5% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

282 errors recorded from 2026-09-17 19:52 to 2026-10-04 23:12. Top issues: TypeError in ConsoleSettings (119 errors), TypeError in HTMLPreview (34 errors), undefined in RequestListContentComponent (16 errors). release channel represents 92.2% of errors. Windows accounts for 72.7% of errors.
