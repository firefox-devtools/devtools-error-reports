# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-04-13 19:01 to 2026-06-08 23:53
**Total Errors**: 3732

## Overview

The analysis reveals 3732 server protocol errors, with the most common error type being 'TypeError @ WeakMapMap.js' (25.1%). **96.2% occur on release**. Windows users account for 80.1% of all errors.

## Platform Distribution

- **Windows**: 2989 errors (80.1%)
- **Linux**: 373 errors (10.0%)
- **Darwin**: 370 errors (9.9%)

## Channel Distribution

- **release**: 3590 errors (96.2%)
- **aurora**: 91 errors (2.4%)
- **nightly**: 27 errors (0.7%)
- **default**: 18 errors (0.5%)
- **beta**: 6 errors (0.2%)

## Error Breakdown by Category

### 1. TypeError @ WeakMapMap.js: TypeError: (undefined) - 935 errors (25.1%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (882), aurora (46), default (3), beta (3), nightly (1)
- Platforms: Windows (832), Darwin (61), Linux (42)
- Targets: undefined (935)

### 2. SecurityError @ document-events.js: Error: (watchResources) - 793 errors (21.2%)

**Error location:**
```
onWindowReady@resource://devtools/server/actors/webconsole/listeners/document-events.js:113:9
```

**Affected:**
- Channels: release (790), aurora (3)
- Platforms: Windows (622), Darwin (91), Linux (80)
- Targets: server0.conn0.watcher3 (651), server0.conn1.watcher3 (36), server0.conn2.watcher3 (28)

### 3. Error @ async-storage.js: Error: (undefined) - 599 errors (16.1%)

**Error location:**
```
getItemOnError@resource://devtools/shared/async-storage.js:100:13
```

**Affected:**
- Channels: release (599)
- Platforms: Windows (540), Linux (34), Darwin (25)
- Targets: undefined (599)

### 4. out of memory @ unknown: Error: (watchTargets) - 285 errors (7.6%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:404:31
```

**Affected:**
- Channels: release (281), default (3), nightly (1)
- Platforms: Windows (173), Darwin (58), Linux (54)
- Targets: server0.conn0.watcher3 (201), server0.conn2.watcher3 (21), server0.conn1.watcher3 (16)

### 5. TypeError @ window-global.js: Error: (watchTargets) - 208 errors (5.6%)

**Error location:**
```
form@resource://devtools/server/actors/targets/window-global.js:724:7
```

**Affected:**
- Channels: release (208)
- Platforms: Windows (208)
- Targets: server0.conn0.watcher3 (208)

### 6. TypeError @ console-messages.js: Error: (watchResources) - 145 errors (3.9%)

**Error location:**
```
watch@resource://devtools/server/actors/resources/console-messages.js:98:1
```

**Affected:**
- Channels: release (145)
- Platforms: Windows (127), Darwin (11), Linux (7)
- Targets: server0.conn0.watcher3 (140), server0.conn1.watcher3 (3), server0.conn3.watcher3 (1)

### 7. TypeError @ toolbox.js: TypeError: (undefined) - 98 errors (2.6%)

**Error location:**
```
_getDebugTargetData@resource://devtools/client/framework/toolbox.js:1486:17
```

**Affected:**
- Channels: release (95), default (2), aurora (1)
- Platforms: Windows (66), Linux (17), Darwin (15)
- Targets: undefined (98)

### 8. InvalidStateError @ unknown: Error: (watchTargets) - 90 errors (2.4%)

**Error location:**
```
onNewTargetActor@resource://devtools/server/connectors/js-process-actor/ContentProcessWatcherRegistry.sys.mjs:252:38
```

**Affected:**
- Channels: release (90)
- Platforms: Windows (60), Linux (18), Darwin (12)
- Targets: server0.conn0.watcher3 (88), server0.conn2.watcher3 (1), server0.conn1.watcher3 (1)

### 9. SecurityError @ document-events.js: Error: (watchResources) - 61 errors (1.6%)

**Error location:**
```
listen@resource://devtools/server/actors/webconsole/listeners/document-events.js:66:11
```

**Affected:**
- Channels: release (60), default (1)
- Platforms: Windows (34), Linux (20), Darwin (7)
- Targets: server0.conn0.watcher3 (50), server0.conn1.watcher3 (2), server0.conn4.watcher3 (2)

### 10. TypeError @ document-events.js: Error: (watchResources) - 51 errors (1.4%)

**Error location:**
```
listen@resource://devtools/server/actors/webconsole/listeners/document-events.js:68:1
```

**Affected:**
- Channels: release (50), default (1)
- Platforms: Windows (41), Linux (6), Darwin (4)
- Targets: server0.conn0.watcher3 (47), server0.conn1.watcher3 (2), server0.conn3.watcher3 (1)

## Top Error Types Summary

1. **TypeError @ WeakMapMap.js: set** - 935 occurrences (25.1%)
2. **SecurityError @ document-events.js: onWindowReady** - 793 occurrences (21.2%)
3. **Error @ async-storage.js: getItemOnError** - 599 occurrences (16.1%)
4. **out of memory @ unknown: onPacket/<** - 285 occurrences (7.6%)
5. **TypeError @ window-global.js: form** - 208 occurrences (5.6%)
6. **TypeError @ console-messages.js: watch** - 145 occurrences (3.9%)
7. **TypeError @ toolbox.js: _getDebugTargetData** - 98 occurrences (2.6%)
8. **InvalidStateError @ unknown: onNewTargetActor** - 90 occurrences (2.4%)
9. **SecurityError @ document-events.js: listen** - 61 occurrences (1.6%)
10. **TypeError @ document-events.js: listen** - 51 occurrences (1.4%)

## Actionable Insights

- 1. **TypeError @ WeakMapMap.js: set** accounts for 25.1% of all errors (935 occurrences)
- 2. **release channel dominance**: 96.2% of errors are from release
- 3. **Platform-specific**: TypeError @ WeakMapMap.js: set is predominantly on Windows (832/935 errors)

## Recommendations

**Priority 1: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 25.1% of all errors

**Priority 2: SecurityError @ document-events.js: onWindowReady**
  - File location: `devtools/server/actors/webconsole/listeners/document-events.js:113:9`
  - Impact: 21.2% of all errors

**Priority 3: Error @ async-storage.js: getItemOnError**
  - File location: `devtools/shared/async-storage.js:100:13`
  - Impact: 16.1% of all errors

**Priority 4: out of memory @ unknown: onPacket/<**
  - File location: `devtools/shared/protocol/Front.js:404:31`
  - Impact: 7.6% of all errors

**Priority 5: TypeError @ window-global.js: form**
  - File location: `devtools/server/actors/targets/window-global.js:724:7`
  - Impact: 5.6% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

3732 errors recorded from 2026-04-13 19:01 to 2026-06-08 23:53. Top issues: TypeError @ WeakMapMap.js: set (935 errors), SecurityError @ document-events.js: onWindowReady (793 errors), Error @ async-storage.js: getItemOnError (599 errors). release channel represents 96.2% of errors. Windows accounts for 80.1% of errors.
