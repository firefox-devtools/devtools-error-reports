# DevTools Toolbox Error Analysis - Server Protocol Errors
**Total Errors**: 2826

## Overview

The analysis reveals 2826 server protocol errors, with the most common error type being 'NS_ERROR_FAILURE @ unknown' (49.8%). **98.8% occur on release**. Windows users account for 87.0% of all errors.

## Platform Distribution

- **Windows**: 2458 errors (87.0%)
- **Darwin**: 186 errors (6.6%)
- **Linux**: 182 errors (6.4%)

## Channel Distribution

- **release**: 2791 errors (98.8%)
- **aurora**: 25 errors (0.9%)
- **beta**: 4 errors (0.1%)
- **default**: 3 errors (0.1%)
- **nightly**: 2 errors (0.1%)
- **unknown**: 1 errors (0.0%)

## Error Breakdown by Category

### 1. NS_ERROR_FAILURE @ unknown: Error: (watchTargets) - 1406 errors (49.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (1406)
- Platforms: Windows (1404), Darwin (2)
- Targets: server0.conn0.watcher3 (1398), server0.conn11.watcher3 (2), server0.conn10.watcher3 (1)

### 2. SecurityError @ document-events.js: Error: (watchResources) - 680 errors (24.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (673), aurora (5), default (1), beta (1)
- Platforms: Windows (517), Linux (97), Darwin (66)
- Targets: server0.conn0.watcher3 (508), server0.conn1.watcher3 (35), server0.conn2.watcher3 (24)

### 3. out of memory @ unknown: Error: (watchTargets) - 119 errors (4.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (114), aurora (3), default (2)
- Platforms: Windows (59), Darwin (42), Linux (18)
- Targets: server0.conn0.watcher3 (73), server0.conn3.watcher3 (8), server0.conn1.watcher3 (8)

### 4. TypeError @ console-messages.js: Error: (watchResources) - 85 errors (3.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (85)
- Platforms: Windows (74), Linux (8), Darwin (3)
- Targets: server0.conn0.watcher3 (75), server0.conn2.watcher3 (2), server0.conn1.watcher3 (2)

### 5. out of memory @ unknown: Error: (watchTargets) - 71 errors (2.5%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:420:31
```

**Affected:**
- Channels: release (68), aurora (2), nightly (1)
- Platforms: Windows (31), Darwin (30), Linux (10)
- Targets: server0.conn0.watcher3 (36), server0.conn2.watcher3 (9), server0.conn3.watcher3 (4)

### 6. TypeError @ window-global.js: Error: (watchTargets) - 60 errors (2.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (60)
- Platforms: Windows (58), Darwin (1), Linux (1)
- Targets: server0.conn0.watcher3 (59), server0.conn1.watcher3 (1)

### 7. TypeError @ document-events.js: Error: (watchResources) - 49 errors (1.7%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (49)
- Platforms: Windows (46), Linux (2), Darwin (1)
- Targets: server0.conn0.watcher3 (46), server0.conn2.watcher3 (2), server0.conn1.watcher3 (1)

### 8. TypeError @ WeakMapMap.js: TypeError: (undefined) - 39 errors (1.4%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (38), nightly (1)
- Platforms: Windows (34), Linux (5)
- Targets: undefined (39)

### 9. TypeError @ custom-element-watcher.js: Error: (querySelector) - 38 errors (1.3%)

**Error location:**
```
_shouldWatchDefinition@resource://devtools/server/actors/inspector/custom-element-watcher.js:117:28
```

**Affected:**
- Channels: release (38)
- Platforms: Windows (37), Linux (1)
- Targets: server0.conn0.watcher2.process2//domwalker21 (7), server0.conn0.watcher2.process7//domwalker46 (1), server0.conn0.watcher2.process24//domwalker261 (1)

### 10. InvalidStateError @ unknown: Error: (watchTargets) - 32 errors (1.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (32)
- Platforms: Windows (23), Darwin (6), Linux (3)
- Targets: server0.conn0.watcher3 (32)

## Top Error Types Summary

1. **NS_ERROR_FAILURE @ unknown: sendQuery/<** - 1406 occurrences (49.8%)
2. **SecurityError @ document-events.js: sendQuery/<** - 680 occurrences (24.1%)
3. **out of memory @ unknown: sendQuery/<** - 119 occurrences (4.2%)
4. **TypeError @ console-messages.js: sendQuery/<** - 85 occurrences (3.0%)
5. **out of memory @ unknown: onPacket/<** - 71 occurrences (2.5%)
6. **TypeError @ window-global.js: sendQuery/<** - 60 occurrences (2.1%)
7. **TypeError @ document-events.js: sendQuery/<** - 49 occurrences (1.7%)
8. **TypeError @ WeakMapMap.js: set** - 39 occurrences (1.4%)
9. **TypeError @ custom-element-watcher.js: _shouldWatchDefinition** - 38 occurrences (1.3%)
10. **InvalidStateError @ unknown: sendQuery/<** - 32 occurrences (1.1%)

## Actionable Insights

- 1. **NS_ERROR_FAILURE @ unknown: sendQuery/<** accounts for 49.8% of all errors (1406 occurrences)
- 2. **release channel dominance**: 98.8% of errors are from release
- 3. **Platform-specific**: NS_ERROR_FAILURE @ unknown: sendQuery/< is predominantly on Windows (1404/1406 errors)

## Recommendations

**Priority 1: NS_ERROR_FAILURE @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 49.8% of all errors

**Priority 2: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 24.1% of all errors

**Priority 3: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 4.2% of all errors

**Priority 4: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 3.0% of all errors

**Priority 5: out of memory @ unknown: onPacket/<**
  - File location: `devtools/shared/protocol/Front.js:420:31`
  - Impact: 2.5% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

2826 errors recorded in the last 7 days. Top issues: NS_ERROR_FAILURE @ unknown: sendQuery/< (1406 errors), SecurityError @ document-events.js: sendQuery/< (680 errors), out of memory @ unknown: sendQuery/< (119 errors). release channel represents 98.8% of errors. Windows accounts for 87.0% of errors.
