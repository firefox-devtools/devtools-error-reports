# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-07-10 14:56 to 2026-07-26 22:37
**Total Errors**: 384

## Overview

The analysis reveals 384 component (React) errors, with the most common error being 'TypeError' (67.7%). **93.0% occur on release**. Windows users account for 78.6% of all errors.

## Platform Distribution

- **Windows**: 302 errors (78.6%)
- **Linux**: 44 errors (11.5%)
- **Darwin**: 38 errors (9.9%)

## Channel Distribution

- **release**: 357 errors (93.0%)
- **aurora**: 13 errors (3.4%)
- **beta**: 10 errors (2.6%)
- **default**: 3 errors (0.8%)
- **nightly**: 1 errors (0.3%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 90 errors (23.4%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:616:5
```

**Affected:**
- Channels: release (90)
- Platforms: Windows (70), Linux (17), Darwin (3)

### 2. TypeError in ConsoleSettings - 70 errors (18.2%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:620:5
```

**Affected:**
- Channels: release (56), beta (10), aurora (4)
- Platforms: Windows (63), Linux (4), Darwin (3)

### 3. TypeError in MenuButton - 32 errors (8.3%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (32)
- Platforms: Windows (25), Linux (4), Darwin (3)

### 4. TypeError in HTMLPreview - 31 errors (8.1%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (31)
- Platforms: Darwin (17), Windows (14)

### 5. InternalError in ResponsePanel - 23 errors (6.0%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (22), aurora (1)
- Platforms: Windows (13), Linux (6), Darwin (4)

### 6. undefined in RequestListContentComponent - 15 errors (3.9%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (15)
- Platforms: Windows (11), Linux (3), Darwin (1)

### 7. undefined in Connect(MonitorPanel) - 9 errors (2.3%)

**Component:**
- Primary: `Connect(MonitorPanel)`

**Affected:**
- Channels: release (8), aurora (1)
- Platforms: Windows (9)

### 8. NS_ERROR_MALFORMED_URI in HTMLPreview - 9 errors (2.3%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
#updatePreview@resource://devtools/client/netmonitor/src/components/previews/HtmlPreview.js:61:29
```

**Affected:**
- Channels: release (9)
- Platforms: Windows (6), Linux (2), Darwin (1)

### 9. TypeError in ResponsePanel - 7 errors (1.8%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
renderJsonHtmlAndSource@resource://devtools/client/netmonitor/src/components/request-details/ResponsePanel.js:346:9
```

**Affected:**
- Channels: release (7)
- Platforms: Darwin (4), Windows (3)

### 10. TypeError in WelcomeBox - 6 errors (1.6%)

**Component:**
- Primary: `WelcomeBox`

**Error location:**
```
stringifyFromElectronKey@resource://devtools/client/shared/key-shortcuts.js:228:5
```

**Affected:**
- Channels: release (6)
- Platforms: Windows (6)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 90 occurrences (23.4%)
2. **TypeError in ConsoleSettings** - 70 occurrences (18.2%)
3. **TypeError in MenuButton** - 32 occurrences (8.3%)
4. **TypeError in HTMLPreview** - 31 occurrences (8.1%)
5. **InternalError in ResponsePanel** - 23 occurrences (6.0%)
6. **undefined in RequestListContentComponent** - 15 occurrences (3.9%)
7. **undefined in Connect(MonitorPanel)** - 9 occurrences (2.3%)
8. **NS_ERROR_MALFORMED_URI in HTMLPreview** - 9 occurrences (2.3%)
9. **TypeError in ResponsePanel** - 7 occurrences (1.8%)
10. **TypeError in WelcomeBox** - 6 occurrences (1.6%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 23.4% of all errors (90 occurrences)
- 2. **release channel dominance**: 93.0% of errors are from release
- 3. **Platform-specific**: TypeError in ConsoleSettings is predominantly on Windows (63/70 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:616:5`
  - Impact: 23.4% of all errors

**Priority 2: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:620:5`
  - Impact: 18.2% of all errors

**Priority 3: TypeError in MenuButton**
  - File location: `devtools/client/shared/components/menu/MenuButton.js:135:17`
  - Impact: 8.3% of all errors

**Priority 4: TypeError in HTMLPreview**
  - File location: `gre/modules/RemoteWebNavigation.sys.mjs:41:5`
  - Impact: 8.1% of all errors

**Priority 5: InternalError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/utils/request-utils.js:719:51`
  - Impact: 6.0% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

384 errors recorded from 2026-07-10 14:56 to 2026-07-26 22:37. Top issues: TypeError in ConsoleSettings (90 errors), TypeError in ConsoleSettings (70 errors), TypeError in MenuButton (32 errors). release channel represents 93.0% of errors. Windows accounts for 78.6% of errors.
