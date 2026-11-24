# DevTools Toolbox Error Analysis - Component (React) Errors
**Period**: 2026-07-10 01:01 to 2026-08-23 22:27
**Total Errors**: 424

## Overview

The analysis reveals 424 component (React) errors, with the most common error being 'TypeError' (76.9%). **96.7% occur on release**. Windows users account for 70.5% of all errors.

## Platform Distribution

- **Windows**: 299 errors (70.5%)
- **Linux**: 64 errors (15.1%)
- **Darwin**: 60 errors (14.2%)
- **OpenBSD**: 1 errors (0.2%)

## Channel Distribution

- **release**: 410 errors (96.7%)
- **aurora**: 9 errors (2.1%)
- **nightly**: 3 errors (0.7%)
- **default**: 1 errors (0.2%)
- **beta**: 1 errors (0.2%)

## Error Breakdown by Category

### 1. TypeError in ConsoleSettings - 110 errors (25.9%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:620:5
```

**Affected:**
- Channels: release (110)
- Platforms: Windows (76), Linux (32), Darwin (2)

### 2. TypeError in HTMLPreview - 96 errors (22.6%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
maybeCancelContentJSExecution@resource://gre/modules/RemoteWebNavigation.sys.mjs:41:5
```

**Affected:**
- Channels: release (96)
- Platforms: Windows (76), Darwin (18), Linux (2)

### 3. TypeError in ConsoleSettings - 27 errors (6.4%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:630:5
```

**Affected:**
- Channels: release (24), aurora (2), beta (1)
- Platforms: Windows (25), Darwin (1), Linux (1)

### 4. undefined in RequestListContentComponent - 18 errors (4.2%)

**Component:**
- Primary: `RequestListContentComponent`

**Affected:**
- Channels: release (16), default (1), aurora (1)
- Platforms: Windows (12), Linux (5), OpenBSD (1)

### 5. TypeError in HighlightLine - 14 errors (3.3%)

**Component:**
- Primary: `HighlightLine`

**Error location:**
```
lineInner@resource://devtools/client/shared/sourceeditor/codemirror6/codemirror6.bundle.mjs:1:4051
```

**Affected:**
- Channels: release (14)
- Platforms: Darwin (14)

### 6. TypeError in MenuButton - 13 errors (3.1%)

**Component:**
- Primary: `MenuButton`

**Error location:**
```
UNSAFE_componentWillReceiveProps@resource://devtools/client/shared/components/menu/MenuButton.js:135:17
```

**Affected:**
- Channels: release (12), aurora (1)
- Platforms: Windows (12), Darwin (1)

### 7. InternalError in ResponsePanel - 13 errors (3.1%)

**Component:**
- Primary: `ResponsePanel`

**Error location:**
```
parseJSON@resource://devtools/client/netmonitor/src/utils/request-utils.js:719:51
```

**Affected:**
- Channels: release (13)
- Platforms: Windows (6), Linux (5), Darwin (2)

### 8. TypeError in ToolboxToolbar - 11 errors (2.6%)

**Component:**
- Primary: `ToolboxToolbar`

**Error location:**
```
render@resource://devtools/client/framework/components/ToolboxToolbar.js:548:32
```

**Affected:**
- Channels: release (11)
- Platforms: Windows (11)

### 9. TypeError in ConsoleSettings - 10 errors (2.4%)

**Component:**
- Primary: `ConsoleSettings`

**Error location:**
```
get doc@resource://devtools/client/framework/toolbox.js:616:5
```

**Affected:**
- Channels: release (10)
- Platforms: Linux (7), Windows (3)

### 10. InternalError in HTMLPreview - 7 errors (1.7%)

**Component:**
- Primary: `HTMLPreview`

**Error location:**
```
#updatePreview@resource://devtools/client/netmonitor/src/components/previews/HtmlPreview.js:62:41
```

**Affected:**
- Channels: release (6), aurora (1)
- Platforms: Linux (3), Darwin (3), Windows (1)

## Top Error Types Summary

1. **TypeError in ConsoleSettings** - 110 occurrences (25.9%)
2. **TypeError in HTMLPreview** - 96 occurrences (22.6%)
3. **TypeError in ConsoleSettings** - 27 occurrences (6.4%)
4. **undefined in RequestListContentComponent** - 18 occurrences (4.2%)
5. **TypeError in HighlightLine** - 14 occurrences (3.3%)
6. **TypeError in MenuButton** - 13 occurrences (3.1%)
7. **InternalError in ResponsePanel** - 13 occurrences (3.1%)
8. **TypeError in ToolboxToolbar** - 11 occurrences (2.6%)
9. **TypeError in ConsoleSettings** - 10 occurrences (2.4%)
10. **InternalError in HTMLPreview** - 7 occurrences (1.7%)

## Actionable Insights

- 1. **TypeError in ConsoleSettings** accounts for 25.9% of all errors (110 occurrences)
- 2. **release channel dominance**: 96.7% of errors are from release
- 3. **Platform-specific**: TypeError in ConsoleSettings is predominantly on Windows (25/27 errors)

## Recommendations

**Priority 1: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:620:5`
  - Impact: 25.9% of all errors

**Priority 2: TypeError in HTMLPreview**
  - File location: `gre/modules/RemoteWebNavigation.sys.mjs:41:5`
  - Impact: 22.6% of all errors

**Priority 3: TypeError in ConsoleSettings**
  - File location: `devtools/client/framework/toolbox.js:630:5`
  - Impact: 6.4% of all errors

**Priority 4: undefined in RequestListContentComponent**
  - Impact: 4.2% of all errors

**Priority 5: TypeError in HighlightLine**
  - File location: `devtools/client/shared/sourceeditor/codemirror6/codemirror6.bundle.mjs:1:4051`
  - Impact: 3.3% of all errors

---

## DevTools Toolbox Component (React) Errors (7-day analysis)

424 errors recorded from 2026-07-10 01:01 to 2026-08-23 22:27. Top issues: TypeError in ConsoleSettings (110 errors), TypeError in HTMLPreview (96 errors), TypeError in ConsoleSettings (27 errors). release channel represents 96.7% of errors. Windows accounts for 70.5% of errors.
