# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-09-12 15:31 to 2026-11-01 23:50
**Total Errors**: 2109

## Overview

The analysis reveals 2109 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (47.1%). **97.5% occur on release**. Windows users account for 80.4% of all errors.

## Platform Distribution

- **Windows**: 1695 errors (80.4%)
- **Linux**: 242 errors (11.5%)
- **Darwin**: 172 errors (8.2%)

## Channel Distribution

- **release**: 2056 errors (97.5%)
- **aurora**: 34 errors (1.6%)
- **default**: 7 errors (0.3%)
- **nightly**: 5 errors (0.2%)
- **beta**: 5 errors (0.2%)
- ****: 1 errors (0.0%)
- **unknown**: 1 errors (0.0%)

## Error Breakdown by Category

### 1. SecurityError @ document-events.js: Error: (watchResources) - 993 errors (47.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (968), aurora (20), nightly (4), default (1)
- Platforms: Windows (807), Linux (109), Darwin (77)
- Targets: server0.conn0.watcher3 (861), server0.conn1.watcher3 (40), server0.conn2.watcher3 (26)

### 2. TypeError @ node.js: Error: (documentElement) - 268 errors (12.7%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (266), default (1), aurora (1)
- Platforms: Windows (224), Linux (36), Darwin (8)
- Targets: server0.conn0.watcher2.process71//domwalker21 (44), server0.conn0.watcher2.process9//domwalker22 (9), server0.conn0.watcher2.process7//domwalker22 (9)

### 3. out of memory @ unknown: Error: (watchTargets) - 153 errors (7.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (145), aurora (4), beta (3), nightly (1)
- Platforms: Windows (93), Darwin (31), Linux (29)
- Targets: server0.conn0.watcher3 (100), server0.conn2.watcher3 (8), server0.conn3.watcher3 (6)

### 4. TypeError @ console-messages.js: Error: (watchResources) - 144 errors (6.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (138), aurora (6)
- Platforms: Windows (130), Darwin (8), Linux (6)
- Targets: server0.conn0.watcher3 (136), server0.conn1.watcher3 (1), server0.conn13.watcher3 (1)

### 5. InvalidStateError @ unknown: Error: (watchTargets) - 74 errors (3.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (71), aurora (3)
- Platforms: Windows (55), Darwin (11), Linux (8)
- Targets: server0.conn0.watcher3 (73), server0.conn1.watcher3 (1)

### 6. TypeError @ WeakMapMap.js: TypeError: (undefined) - 64 errors (3.0%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (62), default (1), unknown (1)
- Platforms: Windows (55), Linux (8), Darwin (1)
- Targets: undefined (64)

### 7. TypeError @ document-events.js: Error: (watchResources) - 59 errors (2.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (59)
- Platforms: Windows (45), Darwin (11), Linux (3)
- Targets: server0.conn0.watcher3 (52), server0.conn1.watcher3 (4), server0.conn7.watcher3 (1)

### 8. Error @ Front.js: Error: (undefined) - 35 errors (1.7%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:119:23
```

**Affected:**
- Channels: release (34),  (1)
- Platforms: Windows (24), Linux (9), Darwin (2)
- Targets: undefined (35)

### 9. out of memory @ unknown: Error: (watchTargets) - 34 errors (1.6%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:420:31
```

**Affected:**
- Channels: release (34)
- Platforms: Windows (24), Darwin (9), Linux (1)
- Targets: server0.conn0.watcher3 (20), server0.conn2.watcher3 (3), server0.conn3.watcher3 (2)

### 10. Error @ FrontClassWithSpec.js: Error: (undefined) - 31 errors (1.5%)

**Error location:**
```
generateRequestMethods/</frontProto[name]@resource://devtools/shared/protocol/Front/FrontClassWithSpec.js:47:15
```

**Affected:**
- Channels: release (31)
- Platforms: Windows (28), Linux (3)
- Targets: undefined (31)

## Top Error Types Summary

1. **SecurityError @ document-events.js: sendQuery/<** - 993 occurrences (47.1%)
2. **TypeError @ node.js: get isScrollable** - 268 occurrences (12.7%)
3. **out of memory @ unknown: sendQuery/<** - 153 occurrences (7.3%)
4. **TypeError @ console-messages.js: sendQuery/<** - 144 occurrences (6.8%)
5. **InvalidStateError @ unknown: sendQuery/<** - 74 occurrences (3.5%)
6. **TypeError @ WeakMapMap.js: set** - 64 occurrences (3.0%)
7. **TypeError @ document-events.js: sendQuery/<** - 59 occurrences (2.8%)
8. **Error @ Front.js: baseFrontClassDestroy** - 35 occurrences (1.7%)
9. **out of memory @ unknown: onPacket/<** - 34 occurrences (1.6%)
10. **Error @ FrontClassWithSpec.js: generateRequestMethods/</frontProto[name]** - 31 occurrences (1.5%)

## Actionable Insights

- 1. **SecurityError @ document-events.js: sendQuery/<** accounts for 47.1% of all errors (993 occurrences)
- 2. **release channel dominance**: 97.5% of errors are from release
- 3. **Platform-specific**: SecurityError @ document-events.js: sendQuery/< is predominantly on Windows (807/993 errors)

## Recommendations

**Priority 1: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 47.1% of all errors

**Priority 2: TypeError @ node.js: get isScrollable**
  - File location: `devtools/server/actors/inspector/node.js:415:33`
  - Impact: 12.7% of all errors

**Priority 3: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 7.3% of all errors

**Priority 4: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 6.8% of all errors

**Priority 5: InvalidStateError @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 3.5% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

2109 errors recorded from 2026-09-12 15:31 to 2026-11-01 23:50. Top issues: SecurityError @ document-events.js: sendQuery/< (993 errors), TypeError @ node.js: get isScrollable (268 errors), out of memory @ unknown: sendQuery/< (153 errors). release channel represents 97.5% of errors. Windows accounts for 80.4% of errors.
