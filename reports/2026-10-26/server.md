# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-09-11 07:01 to 2026-10-25 23:56
**Total Errors**: 2650

## Overview

The analysis reveals 2650 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (47.6%). **97.5% occur on release**. Windows users account for 84.0% of all errors.

## Platform Distribution

- **Windows**: 2227 errors (84.0%)
- **Linux**: 253 errors (9.5%)
- **Darwin**: 170 errors (6.4%)

## Channel Distribution

- **release**: 2584 errors (97.5%)
- **aurora**: 40 errors (1.5%)
- **default**: 10 errors (0.4%)
- **nightly**: 9 errors (0.3%)
- **beta**: 6 errors (0.2%)
- ****: 1 errors (0.0%)

## Error Breakdown by Category

### 1. SecurityError @ document-events.js: Error: (watchResources) - 1262 errors (47.6%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (1236), aurora (18), default (4), beta (3), nightly (1)
- Platforms: Windows (1071), Linux (107), Darwin (84)
- Targets: server0.conn0.watcher3 (1115), server0.conn1.watcher3 (45), server0.conn2.watcher3 (27)

### 2. TypeError @ node.js: Error: (documentElement) - 386 errors (14.6%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (381), aurora (4), beta (1)
- Platforms: Windows (336), Linux (37), Darwin (13)
- Targets: server0.conn0.watcher2.process9//domwalker21 (72), server0.conn0.watcher2.process7//domwalker21 (19), server0.conn0.watcher2.process13//domwalker22 (15)

### 3. TypeError @ console-messages.js: Error: (watchResources) - 166 errors (6.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (163), aurora (2), nightly (1)
- Platforms: Windows (150), Linux (9), Darwin (7)
- Targets: server0.conn0.watcher3 (146), server0.conn1.watcher3 (4), server0.conn2.watcher3 (2)

### 4. out of memory @ unknown: Error: (watchTargets) - 147 errors (5.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (146), aurora (1)
- Platforms: Windows (109), Darwin (20), Linux (18)
- Targets: server0.conn0.watcher3 (122), server0.conn2.watcher3 (6), server0.conn3.watcher3 (4)

### 5. TypeError @ document-events.js: Error: (watchResources) - 94 errors (3.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (93), aurora (1)
- Platforms: Windows (82), Darwin (7), Linux (5)
- Targets: server0.conn0.watcher3 (55), server0.conn2.watcher3 (1), server0.conn3.watcher3 (1)

### 6. InvalidStateError @ unknown: Error: (watchTargets) - 88 errors (3.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (84), aurora (3), nightly (1)
- Platforms: Windows (67), Darwin (16), Linux (5)
- Targets: server0.conn0.watcher3 (85), server0.conn1.watcher3 (2), server0.conn9.watcher3 (1)

### 7. TypeError @ WeakMapMap.js: TypeError: (undefined) - 83 errors (3.1%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (80), aurora (1), nightly (1), default (1)
- Platforms: Windows (64), Linux (18), Darwin (1)
- Targets: undefined (83)

### 8. Error @ Front.js: Error: (undefined) - 56 errors (2.1%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:119:23
```

**Affected:**
- Channels: release (51), nightly (3),  (1), default (1)
- Platforms: Windows (43), Linux (9), Darwin (4)
- Targets: undefined (56)

### 9. NS_ERROR_NOT_INITIALIZED @ toolbox.js: NS_ERROR_NOT_INITIALIZED: (undefined) - 32 errors (1.2%)

**Error location:**
```
showLocalModeNotice@resource://devtools/client/framework/LocalModeMappings.sys.mjs:415:17
```

**Affected:**
- Channels: release (31), nightly (1)
- Platforms: Windows (32)
- Targets: undefined (32)

### 10. Error @ FrontClassWithSpec.js: Error: (undefined) - 27 errors (1.0%)

**Error location:**
```
generateRequestMethods/</frontProto[name]@resource://devtools/shared/protocol/Front/FrontClassWithSpec.js:47:15
```

**Affected:**
- Channels: release (23), aurora (4)
- Platforms: Windows (24), Linux (2), Darwin (1)
- Targets: undefined (27)

## Top Error Types Summary

1. **SecurityError @ document-events.js: sendQuery/<** - 1262 occurrences (47.6%)
2. **TypeError @ node.js: get isScrollable** - 386 occurrences (14.6%)
3. **TypeError @ console-messages.js: sendQuery/<** - 166 occurrences (6.3%)
4. **out of memory @ unknown: sendQuery/<** - 147 occurrences (5.5%)
5. **TypeError @ document-events.js: sendQuery/<** - 94 occurrences (3.5%)
6. **InvalidStateError @ unknown: sendQuery/<** - 88 occurrences (3.3%)
7. **TypeError @ WeakMapMap.js: set** - 83 occurrences (3.1%)
8. **Error @ Front.js: baseFrontClassDestroy** - 56 occurrences (2.1%)
9. **NS_ERROR_NOT_INITIALIZED @ toolbox.js: showLocalModeNotice** - 32 occurrences (1.2%)
10. **Error @ FrontClassWithSpec.js: generateRequestMethods/</frontProto[name]** - 27 occurrences (1.0%)

## Actionable Insights

- 1. **SecurityError @ document-events.js: sendQuery/<** accounts for 47.6% of all errors (1262 occurrences)
- 2. **release channel dominance**: 97.5% of errors are from release
- 3. **Platform-specific**: SecurityError @ document-events.js: sendQuery/< is predominantly on Windows (1071/1262 errors)

## Recommendations

**Priority 1: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 47.6% of all errors

**Priority 2: TypeError @ node.js: get isScrollable**
  - File location: `devtools/server/actors/inspector/node.js:415:33`
  - Impact: 14.6% of all errors

**Priority 3: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 6.3% of all errors

**Priority 4: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 5.5% of all errors

**Priority 5: TypeError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 3.5% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

2650 errors recorded from 2026-09-11 07:01 to 2026-10-25 23:56. Top issues: SecurityError @ document-events.js: sendQuery/< (1262 errors), TypeError @ node.js: get isScrollable (386 errors), TypeError @ console-messages.js: sendQuery/< (166 errors). release channel represents 97.5% of errors. Windows accounts for 84.0% of errors.
