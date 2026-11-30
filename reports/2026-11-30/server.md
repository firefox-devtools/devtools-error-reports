# DevTools Toolbox Error Analysis - Server Protocol Errors
**Total Errors**: 2338

## Overview

The analysis reveals 2338 server protocol errors, with the most common error type being 'ReferenceError @ devtools-server.js' (37.2%). **97.9% occur on release**. Windows users account for 86.1% of all errors.

## Platform Distribution

- **Windows**: 2013 errors (86.1%)
- **Linux**: 190 errors (8.1%)
- **Darwin**: 135 errors (5.8%)

## Channel Distribution

- **release**: 2289 errors (97.9%)
- **aurora**: 36 errors (1.5%)
- **nightly**: 5 errors (0.2%)
- **beta**: 5 errors (0.2%)
- **default**: 2 errors (0.1%)
- ****: 1 errors (0.0%)

## Error Breakdown by Category

### 1. ReferenceError @ devtools-server.js: Error: (watchTargets) - 870 errors (37.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (869), aurora (1)
- Platforms: Windows (861), Linux (9)
- Targets: server0.conn0.watcher3 (870)

### 2. SecurityError @ document-events.js: Error: (watchResources) - 723 errors (30.9%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (701), aurora (17), beta (3), default (1), nightly (1)
- Platforms: Windows (579), Linux (81), Darwin (63)
- Targets: server0.conn0.watcher3 (608), server0.conn1.watcher3 (32), server0.conn2.watcher3 (23)

### 3. out of memory @ unknown: Error: (watchTargets) - 125 errors (5.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (121), aurora (4)
- Platforms: Windows (93), Darwin (19), Linux (13)
- Targets: server0.conn0.watcher3 (84), server0.conn1.watcher3 (8), server0.conn2.watcher3 (6)

### 4. TypeError @ console-messages.js: Error: (watchResources) - 107 errors (4.6%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (107)
- Platforms: Windows (94), Linux (9), Darwin (4)
- Targets: server0.conn0.watcher3 (103), server0.conn8.watcher3 (1), server0.conn1.watcher3 (1)

### 5. out of memory @ unknown: Error: (watchTargets) - 72 errors (3.1%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:420:31
```

**Affected:**
- Channels: release (67), aurora (4), nightly (1)
- Platforms: Windows (49), Darwin (15), Linux (8)
- Targets: server0.conn0.watcher3 (24), server0.conn4.watcher3 (6), server0.conn1.watcher3 (5)

### 6. TypeError @ document-events.js: Error: (watchResources) - 55 errors (2.4%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (53), aurora (2)
- Platforms: Windows (41), Darwin (8), Linux (6)
- Targets: server0.conn0.watcher3 (46), server0.conn2.watcher3 (2), server0.conn3.watcher3 (2)

### 7. TypeError @ WeakMapMap.js: TypeError: (undefined) - 54 errors (2.3%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (53), aurora (1)
- Platforms: Windows (43), Linux (10), Darwin (1)
- Targets: undefined (54)

### 8. InvalidStateError @ unknown: Error: (watchTargets) - 39 errors (1.7%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (37), beta (1), aurora (1)
- Platforms: Windows (28), Darwin (7), Linux (4)
- Targets: server0.conn0.watcher3 (36), server0.conn11.watcher3 (1), server0.conn5.watcher3 (1)

### 9. TypeError @ window-global.js: Error: (watchTargets) - 37 errors (1.6%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (37)
- Platforms: Windows (37)
- Targets: server0.conn0.watcher3 (35), server0.conn2.watcher3 (1), server0.conn1.watcher3 (1)

### 10. Error @ FrontClassWithSpec.js: Error: (undefined) - 27 errors (1.2%)

**Error location:**
```
generateRequestMethods/</frontProto[name]@resource://devtools/shared/protocol/Front/FrontClassWithSpec.js:47:15
```

**Affected:**
- Channels: release (27)
- Platforms: Windows (21), Linux (5), Darwin (1)
- Targets: undefined (27)

## Top Error Types Summary

1. **ReferenceError @ devtools-server.js: sendQuery/<** - 870 occurrences (37.2%)
2. **SecurityError @ document-events.js: sendQuery/<** - 723 occurrences (30.9%)
3. **out of memory @ unknown: sendQuery/<** - 125 occurrences (5.3%)
4. **TypeError @ console-messages.js: sendQuery/<** - 107 occurrences (4.6%)
5. **out of memory @ unknown: onPacket/<** - 72 occurrences (3.1%)
6. **TypeError @ document-events.js: sendQuery/<** - 55 occurrences (2.4%)
7. **TypeError @ WeakMapMap.js: set** - 54 occurrences (2.3%)
8. **InvalidStateError @ unknown: sendQuery/<** - 39 occurrences (1.7%)
9. **TypeError @ window-global.js: sendQuery/<** - 37 occurrences (1.6%)
10. **Error @ FrontClassWithSpec.js: generateRequestMethods/</frontProto[name]** - 27 occurrences (1.2%)

## Actionable Insights

- 1. **ReferenceError @ devtools-server.js: sendQuery/<** accounts for 37.2% of all errors (870 occurrences)
- 2. **release channel dominance**: 97.9% of errors are from release
- 3. **Platform-specific**: ReferenceError @ devtools-server.js: sendQuery/< is predominantly on Windows (861/870 errors)

## Recommendations

**Priority 1: ReferenceError @ devtools-server.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 37.2% of all errors

**Priority 2: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 30.9% of all errors

**Priority 3: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 5.3% of all errors

**Priority 4: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 4.6% of all errors

**Priority 5: out of memory @ unknown: onPacket/<**
  - File location: `devtools/shared/protocol/Front.js:420:31`
  - Impact: 3.1% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

2338 errors recorded in the last 7 days. Top issues: ReferenceError @ devtools-server.js: sendQuery/< (870 errors), SecurityError @ document-events.js: sendQuery/< (723 errors), out of memory @ unknown: sendQuery/< (125 errors). release channel represents 97.9% of errors. Windows accounts for 86.1% of errors.
