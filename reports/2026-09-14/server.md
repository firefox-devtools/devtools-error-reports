# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-07-28 07:02 to 2026-09-13 23:54
**Total Errors**: 4749

## Overview

The analysis reveals 4749 server protocol errors, with the most common error type being 'Error @ Front.js' (21.0%). **95.5% occur on release**. Windows users account for 81.4% of all errors.

## Platform Distribution

- **Windows**: 3868 errors (81.4%)
- **Linux**: 501 errors (10.5%)
- **Darwin**: 380 errors (8.0%)

## Channel Distribution

- **release**: 4535 errors (95.5%)
- **aurora**: 139 errors (2.9%)
- **beta**: 23 errors (0.5%)
- **default**: 21 errors (0.4%)
- **nightly**: 21 errors (0.4%)
- **esr**: 8 errors (0.2%)
- ****: 2 errors (0.0%)

## Error Breakdown by Category

### 1. Error @ Front.js: Error: (undefined) - 945 errors (19.9%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:119:23
```

**Affected:**
- Channels: release (930), aurora (13), beta (1), default (1)
- Platforms: Windows (820), Linux (85), Darwin (40)
- Targets: undefined (945)

### 2. TypeError @ WeakMapMap.js: TypeError: (undefined) - 856 errors (18.0%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (804), aurora (29), beta (13), default (4), nightly (4),  (2)
- Platforms: Windows (746), Darwin (56), Linux (54)
- Targets: undefined (856)

### 3. SecurityError @ document-events.js: Error: (watchResources) - 762 errors (16.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (726), aurora (30), nightly (4), beta (2)
- Platforms: Windows (619), Darwin (87), Linux (56)
- Targets: server0.conn0.watcher3 (654), server0.conn1.watcher3 (31), server0.conn2.watcher3 (24)

### 4. TypeError @ inspector.js: TypeError: (undefined) - 342 errors (7.2%)

**Error location:**
```
#getDefaultNodeForSelection/defaultNodeSelectors<@resource://devtools/client/inspector/inspector.js:729:13
```

**Affected:**
- Channels: release (322), aurora (17), default (1), beta (1), nightly (1)
- Platforms: Windows (256), Linux (49), Darwin (37)
- Targets: undefined (342)

### 5. TypeError @ node.js: Error: (documentElement) - 315 errors (6.6%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (307), aurora (5), default (1), beta (1), nightly (1)
- Platforms: Windows (257), Linux (42), Darwin (16)
- Targets: server0.conn0.watcher2.process7//domwalker21 (82), server0.conn0.watcher2.process7//domwalker22 (20), server0.conn0.watcher2.process6//domwalker21 (7)

### 6. TypeError @ window-global.js: Error: (watchTargets) - 300 errors (6.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18
```

**Affected:**
- Channels: release (300)
- Platforms: Windows (300)
- Targets: server0.conn0.watcher3 (300)

### 7. TypeError @ console-messages.js: Error: (watchResources) - 166 errors (3.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (165), nightly (1)
- Platforms: Windows (150), Linux (9), Darwin (7)
- Targets: server0.conn0.watcher3 (157), server0.conn1.watcher3 (4), server0.conn2.watcher3 (2)

### 8. out of memory @ unknown: Error: (watchTargets) - 109 errors (2.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (96), aurora (10), nightly (2), default (1)
- Platforms: Windows (72), Darwin (19), Linux (18)
- Targets: server0.conn0.watcher3 (81), server0.conn1.watcher3 (10), server0.conn2.watcher3 (6)

### 9. SecurityError @ document-events.js: Error: (watchResources) - 109 errors (2.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18
```

**Affected:**
- Channels: release (107), aurora (1), default (1)
- Platforms: Windows (56), Linux (38), Darwin (15)
- Targets: server0.conn0.watcher3 (82), server0.conn1.watcher3 (6), server0.conn3.watcher3 (4)

### 10. TypeError @ event-collector.js: Error: (querySelector) - 96 errors (2.0%)

**Error location:**
```
getDOMListeners@resource://devtools/server/actors/inspector/event-collector.js:278:21
```

**Affected:**
- Channels: release (65), aurora (26), esr (2), default (2), nightly (1)
- Platforms: Linux (47), Windows (36), Darwin (13)
- Targets: server0.conn0.watcher2.process51//domwalker39 (9), server0.conn0.watcher2.process33//domwalker39 (7), server0.conn0.watcher2.process1108//domwalker93 (6)

## Top Error Types Summary

1. **Error @ Front.js: baseFrontClassDestroy** - 945 occurrences (19.9%)
2. **TypeError @ WeakMapMap.js: set** - 856 occurrences (18.0%)
3. **SecurityError @ document-events.js: sendQuery/<** - 762 occurrences (16.0%)
4. **TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<** - 342 occurrences (7.2%)
5. **TypeError @ node.js: get isScrollable** - 315 occurrences (6.6%)
6. **TypeError @ window-global.js: sendQuery/<** - 300 occurrences (6.3%)
7. **TypeError @ console-messages.js: sendQuery/<** - 166 occurrences (3.5%)
8. **out of memory @ unknown: sendQuery/<** - 109 occurrences (2.3%)
9. **SecurityError @ document-events.js: sendQuery/<** - 109 occurrences (2.3%)
10. **TypeError @ event-collector.js: getDOMListeners** - 96 occurrences (2.0%)

## Actionable Insights

- 1. **Error @ Front.js: baseFrontClassDestroy** accounts for 19.9% of all errors (945 occurrences)
- 2. **release channel dominance**: 95.5% of errors are from release
- 3. **Platform-specific**: Error @ Front.js: baseFrontClassDestroy is predominantly on Windows (820/945 errors)

## Recommendations

**Priority 1: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:119:23`
  - Impact: 19.9% of all errors

**Priority 2: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 18.0% of all errors

**Priority 3: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 16.0% of all errors

**Priority 4: TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<**
  - File location: `devtools/client/inspector/inspector.js:729:13`
  - Impact: 7.2% of all errors

**Priority 5: TypeError @ node.js: get isScrollable**
  - File location: `devtools/server/actors/inspector/node.js:415:33`
  - Impact: 6.6% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

4749 errors recorded from 2026-07-28 07:02 to 2026-09-13 23:54. Top issues: Error @ Front.js: baseFrontClassDestroy (945 errors), TypeError @ WeakMapMap.js: set (856 errors), SecurityError @ document-events.js: sendQuery/< (762 errors). release channel represents 95.5% of errors. Windows accounts for 81.4% of errors.
