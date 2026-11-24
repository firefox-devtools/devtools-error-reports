# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-08-06 09:50 to 2026-08-30 22:58
**Total Errors**: 322

## Overview

The analysis reveals 322 component (React) errors, with the most common error being 'TypeError' (65.5%). **96.9% occur on release**. Windows users account for 72.4% of all errors.

## Platform Distribution

- **Windows**: 233 errors (72.4%)
- **Linux**: 55 errors (17.1%)
- **Darwin**: 34 errors (10.6%)

## Channel Distribution

- **release**: 312 errors (96.9%)
- **aurora**: 7 errors (2.2%)
- **beta**: 3 errors (0.9%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 92 errors (28.6%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (91), aurora (1)
- Platforms: Windows (79), Linux (12), Darwin (1)

### 2. TypeError in HTMLPreview - 34 errors (10.6%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (34)
- Platforms: Windows (26), Darwin (8)

### 3. TypeError in ConsoleSettings - 25 errors (7.8%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:620:5
```

**Affected:**
- Channels: release (24), beta (1)
- Platforms: Linux (13), Windows (11), Darwin (1)

### 4. NS_ERROR_MALFORMED_URI in HTMLPreview - 15 errors (4.7%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
#updatePreview@resource://devtools/client/netmonitor/src/components/previews/HtmlPreview.js:61:29
```

**Affected:**
- Channels: release (15)
- Platforms: Linux (9), Windows (6)

### 5. InternalError in ResponsePanel - 15 errors (4.7%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (15)
- Platforms: Linux (6), Windows (5), Darwin (4)

### 6. undefined in RequestListContentComponent - 14 errors (4.3%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (13), aurora (1)
- Platforms: Windows (11), Linux (2), Darwin (1)

### 7. TypeError in HTMLPreview - 12 errors (3.7%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@moz-src:///toolkit/components/remotebrowserutils/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (11), aurora (1)
- Platforms: Windows (7), Darwin (5)

### 8. TypeError in MenuButton - 10 errors (3.1%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (10)
- Platforms: Windows (5), Darwin (5)

### 9. TypeError in RequestListColumnWaterfall - 7 errors (2.2%)

**Component:**
- Primary: `RequestListColumnWaterfall`

**Error location:**
```
requestData@resource://devtools/client/netmonitor/src/connector/index.js:531:5
```

**Affected:**
- Channels: release (7)
- Platforms: Darwin (3), Windows (2), Linux (2)

### 10. undefined in ResponsePanel - 7 errors (2.2%)

**Component:**
- Primary: `ResponsePanel`

**Affected:**
- Channels: release (7)
- Platforms: Windows (7)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 92 occurrences (28.6%)
2. **TypeError in HTMLPreview** - 34 occurrences (10.6%)
3. **TypeError in ConsoleSettings** - 25 occurrences (7.8%)
4. **NS_ERROR_MALFORMED_URI in HTMLPreview** - 15 occurrences (4.7%)
5. **InternalError in ResponsePanel** - 15 occurrences (4.7%)
6. **undefined in RequestListContentComponent** - 14 occurrences (4.3%)
7. **TypeError in HTMLPreview** - 12 occurrences (3.7%)
8. **TypeError in MenuButton** - 10 occurrences (3.1%)
9. **TypeError in RequestListColumnWaterfall** - 7 occurrences (2.2%)
10. **undefined in ResponsePanel** - 7 occurrences (2.2%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 28.6% of all errors (92 occurrences)
- 2. **release channel dominance**: 96.9% of errors are from release
- 3. **Platform-specific**: TypeError in ConsoleSettings is predominantly on Windows (79/92 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 28.6% of all errors

**Priority 2: TypeError in HTMLPreview**
  - File location: `gre/modules/RemoteWebNavigation.sys.mjs:41:5`
  - Impact: 10.6% of all errors

**Priority 3: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:620:5`
  - Impact: 7.8% of all errors

**Priority 4: NS_ERROR_MALFORMED_URI in HTMLPreview**
  - File location: `devtools/client/netmonitor/src/components/previews/HtmlPreview.js:61:29`
  - Impact: 4.7% of all errors

**Priority 5: InternalError in ResponsePanel**
  - File location: `devtools/client/netmonitor/src/utils/request-utils.js:719:51`
  - Impact: 4.7% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

322 errors recorded from 2026-08-06 09:50 to 2026-08-30 22:58. Top issues: TypeError in ConsoleSettings (92 errors), TypeError in HTMLPreview (34 errors), TypeError in ConsoleSettings (25 errors). release channel represents 96.9% of errors. Windows accounts for 72.4% of errors.
