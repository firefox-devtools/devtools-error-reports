# DevTools Toolbox Error Analysis - Server Protocol Errors
**Total Errors**: 1742

## Overview

The analysis reveals 1742 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (41.3%). **97.9% occur on release**. Windows users account for 76.9% of all errors.

## Platform Distribution

- **Windows**: 1339 errors (76.9%)
- **Linux**: 220 errors (12.6%)
- **Darwin**: 183 errors (10.5%)

## Channel Distribution

- **release**: 1706 errors (97.9%)
- **aurora**: 29 errors (1.7%)
- **default**: 3 errors (0.2%)
- **beta**: 2 errors (0.1%)
- **nightly**: 1 errors (0.1%)
- ****: 1 errors (0.1%)

## Error Breakdown by Category

### 1. SecurityError @ document-events.js: Error: (watchResources) - 711 errors (40.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (698), aurora (11), beta (1), default (1)
- Platforms: Windows (521), Linux (121), Darwin (69)
- Targets: server0.conn0.watcher3 (592), server0.conn1.watcher3 (36), server0.conn2.watcher3 (23)

### 2. ReferenceError @ devtools-server.js: Error: (watchTargets) - 296 errors (17.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (296)
- Platforms: Windows (292), Darwin (3), Linux (1)
- Targets: server0.conn0.watcher3 (295), server0.conn2.watcher3 (1)

### 3. out of memory @ unknown: Error: (watchTargets) - 128 errors (7.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (126), default (1), aurora (1)
- Platforms: Windows (75), Darwin (36), Linux (17)
- Targets: server0.conn0.watcher3 (71), server0.conn3.watcher3 (11), server0.conn2.watcher3 (8)

### 4. TypeError @ console-messages.js: Error: (watchResources) - 108 errors (6.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (108)
- Platforms: Windows (98), Linux (8), Darwin (2)
- Targets: server0.conn0.watcher3 (106), server0.conn12.watcher3 (1), server0.conn9.watcher3 (1)

### 5. out of memory @ unknown: Error: (watchTargets) - 58 errors (3.3%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:420:31
```

**Affected:**
- Channels: release (55), aurora (3)
- Platforms: Darwin (27), Windows (26), Linux (5)
- Targets: server0.conn0.watcher3 (24), server0.conn5.watcher3 (6), server0.conn3.watcher3 (6)

### 6. TypeError @ document-events.js: Error: (watchResources) - 43 errors (2.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (43)
- Platforms: Windows (34), Darwin (5), Linux (4)
- Targets: server0.conn0.watcher3 (37), server0.conn1.watcher3 (3), server0.conn2.watcher3 (2)

### 7. InvalidStateError @ unknown: Error: (watchTargets) - 36 errors (2.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (36)
- Platforms: Windows (20), Darwin (10), Linux (6)
- Targets: server0.conn0.watcher3 (35), server0.conn12.watcher3 (1)

### 8. TypeError @ WeakMapMap.js: TypeError: (undefined) - 35 errors (2.0%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (35)
- Platforms: Windows (29), Linux (5), Darwin (1)
- Targets: undefined (35)

### 9. TypeError @ window-global.js: Error: (watchTargets) - 31 errors (1.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (31)
- Platforms: Windows (30), Darwin (1)
- Targets: server0.conn0.watcher3 (31)

### 10. Error @ FrontClassWithSpec.js: Error: (undefined) - 24 errors (1.4%)

**Error location:**
```
generateRequestMethods/</frontProto[name]@resource://devtools/shared/protocol/Front/FrontClassWithSpec.js:47:15
```

**Affected:**
- Channels: release (22), aurora (2)
- Platforms: Windows (18), Linux (5), Darwin (1)
- Targets: undefined (24)

## Top Error Types Summary

1. **SecurityError @ document-events.js: sendQuery/<** - 711 occurrences (40.8%)
2. **ReferenceError @ devtools-server.js: sendQuery/<** - 296 occurrences (17.0%)
3. **out of memory @ unknown: sendQuery/<** - 128 occurrences (7.3%)
4. **TypeError @ console-messages.js: sendQuery/<** - 108 occurrences (6.2%)
5. **out of memory @ unknown: onPacket/<** - 58 occurrences (3.3%)
6. **TypeError @ document-events.js: sendQuery/<** - 43 occurrences (2.5%)
7. **InvalidStateError @ unknown: sendQuery/<** - 36 occurrences (2.1%)
8. **TypeError @ WeakMapMap.js: set** - 35 occurrences (2.0%)
9. **TypeError @ window-global.js: sendQuery/<** - 31 occurrences (1.8%)
10. **Error @ FrontClassWithSpec.js: generateRequestMethods/</frontProto[name]** - 24 occurrences (1.4%)

## Actionable Insights

- 1. **SecurityError @ document-events.js: sendQuery/<** accounts for 40.8% of all errors (711 occurrences)
- 2. **release channel dominance**: 97.9% of errors are from release
- 3. **Platform-specific**: ReferenceError @ devtools-server.js: sendQuery/< is predominantly on Windows (292/296 errors)

## Recommendations

**Priority 1: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 40.8% of all errors

**Priority 2: ReferenceError @ devtools-server.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 17.0% of all errors

**Priority 3: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 7.3% of all errors

**Priority 4: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 6.2% of all errors

**Priority 5: out of memory @ unknown: onPacket/<**
  - File location: `devtools/shared/protocol/Front.js:420:31`
  - Impact: 3.3% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

1742 errors recorded in the last 7 days. Top issues: SecurityError @ document-events.js: sendQuery/< (711 errors), ReferenceError @ devtools-server.js: sendQuery/< (296 errors), out of memory @ unknown: sendQuery/< (128 errors). release channel represents 97.9% of errors. Windows accounts for 76.9% of errors.
