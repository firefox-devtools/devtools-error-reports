# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-04-02 11:43 to 2026-06-14 23:57
**Total Errors**: 3751

## Overview

The analysis reveals 3751 server protocol errors, with the most common error type being 'TypeError @ WeakMapMap.js' (26.8%). **94.7% occur on release**. Windows users account for 78.2% of all errors.

## Platform Distribution

- **Windows**: 2935 errors (78.2%)
- **Linux**: 471 errors (12.6%)
- **Darwin**: 345 errors (9.2%)

## Channel Distribution

- **release**: 3551 errors (94.7%)
- **aurora**: 109 errors (2.9%)
- **default**: 43 errors (1.1%)
- **nightly**: 40 errors (1.1%)
- **beta**: 8 errors (0.2%)

## Error Breakdown by Category

### 1. TypeError @ WeakMapMap.js: TypeError: (undefined) - 1007 errors (26.8%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (946), aurora (47), default (7), nightly (4), beta (3)
- Platforms: Windows (877), Linux (71), Darwin (59)
- Targets: undefined (1007)

### 2. SecurityError @ document-events.js: Error: (watchResources) - 835 errors (22.3%)

**Error location:**
```
onWindowReady@resource://devtools/server/actors/webconsole/listeners/document-events.js:113:9
```

**Affected:**
- Channels: release (835)
- Platforms: Windows (650), Linux (99), Darwin (86)
- Targets: server0.conn0.watcher3 (670), server0.conn1.watcher3 (49), server0.conn2.watcher3 (26)

### 3. Error @ async-storage.js: Error: (undefined) - 642 errors (17.1%)

**Error location:**
```
getItemOnError@resource://devtools/shared/async-storage.js:100:13
```

**Affected:**
- Channels: release (642)
- Platforms: Windows (568), Linux (61), Darwin (13)
- Targets: undefined (642)

### 4. out of memory @ unknown: Error: (watchTargets) - 282 errors (7.5%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:404:31
```

**Affected:**
- Channels: release (271), aurora (8), default (3)
- Platforms: Windows (169), Linux (60), Darwin (53)
- Targets: server0.conn0.watcher3 (202), server0.conn2.watcher3 (17), server0.conn1.watcher3 (14)

### 5. TypeError @ console-messages.js: Error: (watchResources) - 187 errors (5.0%)

**Error location:**
```
watch@resource://devtools/server/actors/resources/console-messages.js:98:1
```

**Affected:**
- Channels: release (186), aurora (1)
- Platforms: Windows (156), Linux (21), Darwin (10)
- Targets: server0.conn0.watcher3 (177), server0.conn3.watcher3 (2), server0.conn1.watcher3 (1)

### 6. InvalidStateError @ unknown: Error: (watchTargets) - 85 errors (2.3%)

**Error location:**
```
onNewTargetActor@resource://devtools/server/connectors/js-process-actor/ContentProcessWatcherRegistry.sys.mjs:252:38
```

**Affected:**
- Channels: release (85)
- Platforms: Windows (57), Linux (15), Darwin (13)
- Targets: server0.conn0.watcher3 (81), server0.conn2.watcher3 (2), server0.conn4.watcher3 (1)

### 7. TypeError @ document-events.js: Error: (watchResources) - 63 errors (1.7%)

**Error location:**
```
listen@resource://devtools/server/actors/webconsole/listeners/document-events.js:68:1
```

**Affected:**
- Channels: release (63)
- Platforms: Windows (48), Linux (8), Darwin (7)
- Targets: server0.conn0.watcher3 (60), server0.conn1.watcher3 (1), server0.conn2.watcher3 (1)

### 8. InternalError @ DevToolsUtils.js: Error: (watchTargets) - 62 errors (1.7%)

**Error location:**
```
isAbsoluteURI@resource://devtools/shared/loader/base-loader.sys.mjs:62:25
```

**Affected:**
- Channels: release (62)
- Platforms: Windows (62)
- Targets: server0.conn0.watcher3 (62)

### 9. SecurityError @ document-events.js: Error: (watchResources) - 54 errors (1.4%)

**Error location:**
```
listen@resource://devtools/server/actors/webconsole/listeners/document-events.js:66:11
```

**Affected:**
- Channels: release (53), default (1)
- Platforms: Windows (32), Linux (15), Darwin (7)
- Targets: server0.conn0.watcher3 (46), server0.conn5.watcher3 (2), server0.conn1.watcher3 (2)

### 10. TypeError @ toolbox.js: TypeError: (undefined) - 51 errors (1.4%)

**Error location:**
```
_getDebugTargetData@resource://devtools/client/framework/toolbox.js:1486:17
```

**Affected:**
- Channels: release (47), aurora (2), default (2)
- Platforms: Windows (35), Linux (10), Darwin (6)
- Targets: undefined (51)

## Top Error Types Summary

1. **TypeError @ WeakMapMap.js: set** - 1007 occurrences (26.8%)
2. **SecurityError @ document-events.js: onWindowReady** - 835 occurrences (22.3%)
3. **Error @ async-storage.js: getItemOnError** - 642 occurrences (17.1%)
4. **out of memory @ unknown: onPacket/<** - 282 occurrences (7.5%)
5. **TypeError @ console-messages.js: watch** - 187 occurrences (5.0%)
6. **InvalidStateError @ unknown: onNewTargetActor** - 85 occurrences (2.3%)
7. **TypeError @ document-events.js: listen** - 63 occurrences (1.7%)
8. **InternalError @ DevToolsUtils.js: isAbsoluteURI** - 62 occurrences (1.7%)
9. **SecurityError @ document-events.js: listen** - 54 occurrences (1.4%)
10. **TypeError @ toolbox.js: _getDebugTargetData** - 51 occurrences (1.4%)

## Actionable Insights

- 1. **TypeError @ WeakMapMap.js: set** accounts for 26.8% of all errors (1007 occurrences)
- 2. **release channel dominance**: 94.7% of errors are from release
- 3. **Platform-specific**: TypeError @ WeakMapMap.js: set is predominantly on Windows (877/1007 errors)

## Recommendations

**Priority 1: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 26.8% of all errors

**Priority 2: SecurityError @ document-events.js: onWindowReady**
  - File location: `devtools/server/actors/webconsole/listeners/document-events.js:113:9`
  - Impact: 22.3% of all errors

**Priority 3: Error @ async-storage.js: getItemOnError**
  - File location: `devtools/shared/async-storage.js:100:13`
  - Impact: 17.1% of all errors

**Priority 4: out of memory @ unknown: onPacket/<**
  - File location: `devtools/shared/protocol/Front.js:404:31`
  - Impact: 7.5% of all errors

**Priority 5: TypeError @ console-messages.js: watch**
  - File location: `devtools/server/actors/resources/console-messages.js:98:1`
  - Impact: 5.0% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

3751 errors recorded from 2026-04-02 11:43 to 2026-06-14 23:57. Top issues: TypeError @ WeakMapMap.js: set (1007 errors), SecurityError @ document-events.js: onWindowReady (835 errors), Error @ async-storage.js: getItemOnError (642 errors). release channel represents 94.7% of errors. Windows accounts for 78.2% of errors.
