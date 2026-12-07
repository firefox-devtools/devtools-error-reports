# DevTools Toolbox Error Analysis - Server Protocol Errors
**Total Errors**: 1805

## Overview

The analysis reveals 1805 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (40.2%). **94.4% occur on release**. Windows users account for 75.9% of all errors.

## Platform Distribution

- **Windows**: 1370 errors (75.9%)
- **Linux**: 241 errors (13.4%)
- **Darwin**: 194 errors (10.7%)

## Channel Distribution

- **release**: 1704 errors (94.4%)
- **aurora**: 43 errors (2.4%)
- **nightly**: 43 errors (2.4%)
- **default**: 9 errors (0.5%)
- ****: 3 errors (0.2%)
- **beta**: 3 errors (0.2%)

## Error Breakdown by Category

### 1. SecurityError @ document-events.js: Error: (watchResources) - 724 errors (40.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (697), aurora (23), beta (2), nightly (2)
- Platforms: Windows (546), Linux (109), Darwin (69)
- Targets: server0.conn0.watcher3 (606), server0.conn1.watcher3 (47), server0.conn2.watcher3 (17)

### 2. ReferenceError @ devtools-server.js: Error: (watchTargets) - 221 errors (12.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (188), nightly (33)
- Platforms: Windows (186), Darwin (33), Linux (2)
- Targets: server0.conn0.watcher3 (219), server0.conn3.watcher3 (1), server0.conn2.watcher3 (1)

### 3. out of memory @ unknown: Error: (watchTargets) - 178 errors (9.9%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (173), aurora (5)
- Platforms: Windows (129), Darwin (33), Linux (16)
- Targets: server0.conn0.watcher3 (121), server0.conn1.watcher3 (10), server0.conn2.watcher3 (9)

### 4. TypeError @ console-messages.js: Error: (watchResources) - 112 errors (6.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (111), beta (1)
- Platforms: Windows (93), Linux (18), Darwin (1)
- Targets: server0.conn0.watcher3 (107), server0.conn1.watcher3 (2), server0.conn3.watcher3 (1)

### 5. out of memory @ unknown: Error: (watchTargets) - 78 errors (4.3%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:420:31
```

**Affected:**
- Channels: release (74), aurora (4)
- Platforms: Windows (45), Linux (17), Darwin (16)
- Targets: server0.conn0.watcher3 (31), server0.conn4.watcher3 (8), server0.conn2.watcher3 (7)

### 6. InvalidStateError @ unknown: Error: (watchTargets) - 69 errors (3.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (66), aurora (3)
- Platforms: Windows (53), Darwin (9), Linux (7)
- Targets: server0.conn0.watcher3 (67), server0.conn1.watcher3 (1), server0.conn4.watcher3 (1)

### 7. TypeError @ document-events.js: Error: (watchResources) - 57 errors (3.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (57)
- Platforms: Windows (48), Linux (6), Darwin (3)
- Targets: server0.conn0.watcher3 (56), server0.conn2.watcher3 (1)

### 8. TypeError @ WeakMapMap.js: TypeError: (undefined) - 41 errors (2.3%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (40),  (1)
- Platforms: Windows (27), Linux (12), Darwin (2)
- Targets: undefined (41)

### 9. TypeError @ custom-element-watcher.js: Error: (querySelector) - 31 errors (1.7%)

**Error location:**
```
_shouldWatchDefinition@resource://devtools/server/actors/inspector/custom-element-watcher.js:117:28
```

**Affected:**
- Channels: release (31)
- Platforms: Windows (28), Linux (3)
- Targets: server0.conn0.watcher2.process2//domwalker21 (5), server0.conn0.watcher2.process5//domwalker27 (1), server0.conn0.watcher2.process21//domwalker23 (1)

### 10. Error @ FrontClassWithSpec.js: Error: (undefined) - 29 errors (1.6%)

**Error location:**
```
generateRequestMethods/</frontProto[name]@resource://devtools/shared/protocol/Front/FrontClassWithSpec.js:47:15
```

**Affected:**
- Channels: release (29)
- Platforms: Windows (25), Linux (2), Darwin (2)
- Targets: undefined (29)

## Top Error Types Summary

1. **SecurityError @ document-events.js: sendQuery/<** - 724 occurrences (40.1%)
2. **ReferenceError @ devtools-server.js: sendQuery/<** - 221 occurrences (12.2%)
3. **out of memory @ unknown: sendQuery/<** - 178 occurrences (9.9%)
4. **TypeError @ console-messages.js: sendQuery/<** - 112 occurrences (6.2%)
5. **out of memory @ unknown: onPacket/<** - 78 occurrences (4.3%)
6. **InvalidStateError @ unknown: sendQuery/<** - 69 occurrences (3.8%)
7. **TypeError @ document-events.js: sendQuery/<** - 57 occurrences (3.2%)
8. **TypeError @ WeakMapMap.js: set** - 41 occurrences (2.3%)
9. **TypeError @ custom-element-watcher.js: _shouldWatchDefinition** - 31 occurrences (1.7%)
10. **Error @ FrontClassWithSpec.js: generateRequestMethods/</frontProto[name]** - 29 occurrences (1.6%)

## Actionable Insights

- 1. **SecurityError @ document-events.js: sendQuery/<** accounts for 40.1% of all errors (724 occurrences)
- 2. **release channel dominance**: 94.4% of errors are from release
- 3. **Platform-specific**: ReferenceError @ devtools-server.js: sendQuery/< is predominantly on Windows (186/221 errors)

## Recommendations

**Priority 1: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 40.1% of all errors

**Priority 2: ReferenceError @ devtools-server.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 12.2% of all errors

**Priority 3: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 9.9% of all errors

**Priority 4: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 6.2% of all errors

**Priority 5: out of memory @ unknown: onPacket/<**
  - File location: `devtools/shared/protocol/Front.js:420:31`
  - Impact: 4.3% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

1805 errors recorded in the last 7 days. Top issues: SecurityError @ document-events.js: sendQuery/< (724 errors), ReferenceError @ devtools-server.js: sendQuery/< (221 errors), out of memory @ unknown: sendQuery/< (178 errors). release channel represents 94.4% of errors. Windows accounts for 75.9% of errors.
