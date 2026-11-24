# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-03-24 15:30 to 2026-05-31 23:51
**Total Errors**: 3533

## Overview

The analysis reveals 3533 server protocol errors, with the most common error type being 'TypeError @ WeakMapMap.js' (24.9%). **95.5% occur on release**. Windows users account for 77.3% of all errors.

## Platform Distribution

- **Windows**: 2732 errors (77.3%)
- **Linux**: 479 errors (13.6%)
- **Darwin**: 322 errors (9.1%)

## Channel Distribution

- **release**: 3373 errors (95.5%)
- **aurora**: 127 errors (3.6%)
- **nightly**: 11 errors (0.3%)
- **default**: 11 errors (0.3%)
- **beta**: 5 errors (0.1%)
- ****: 4 errors (0.1%)
- **unknown**: 2 errors (0.1%)

## Error Breakdown by Category

### 1. TypeError @ WeakMapMap.js: TypeError: (undefined) - 880 errors (24.9%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (816), aurora (57), nightly (2), beta (2), unknown (2), default (1)
- Platforms: Windows (799), Linux (41), Darwin (40)
- Targets: undefined (880)

### 2. SecurityError @ document-events.js: Error: (watchResources) - 661 errors (18.7%)

**Error location:**
```
onWindowReady@resource://devtools/server/actors/webconsole/listeners/document-events.js:113:9
```

**Affected:**
- Channels: release (655), aurora (5), nightly (1)
- Platforms: Windows (534), Linux (70), Darwin (57)
- Targets: server0.conn0.watcher3 (547), server0.conn1.watcher3 (43), server0.conn2.watcher3 (20)

### 3. Error @ async-storage.js: Error: (undefined) - 465 errors (13.2%)

**Error location:**
```
getItemOnError@resource://devtools/shared/async-storage.js:100:13
```

**Affected:**
- Channels: release (460), aurora (5)
- Platforms: Windows (420), Linux (36), Darwin (9)
- Targets: undefined (465)

### 4. TypeError @ toolbox.js: TypeError: (undefined) - 282 errors (8.0%)

**Error location:**
```
_getDebugTargetData@resource://devtools/client/framework/toolbox.js:1486:17
```

**Affected:**
- Channels: release (278), default (3),  (1)
- Platforms: Windows (222), Linux (30), Darwin (30)
- Targets: undefined (282)

### 5. out of memory @ unknown: Error: (watchTargets) - 282 errors (8.0%)

**Error location:**
```
onPacket/<@resource://devtools/shared/protocol/Front.js:404:31
```

**Affected:**
- Channels: release (277), aurora (3), nightly (2)
- Platforms: Windows (182), Darwin (74), Linux (26)
- Targets: server0.conn0.watcher3 (207), server0.conn2.watcher3 (16), server0.conn1.watcher3 (15)

### 6. TypeError @ panel.js: TypeError: (undefined) - 143 errors (4.0%)

**Error location:**
```
focusInput@resource://devtools/client/webconsole/panel.js:33:5
```

**Affected:**
- Channels: release (143)
- Platforms: Linux (137), Windows (6)
- Targets: undefined (143)

### 7. SecurityError @ document-events.js: Error: (watchResources) - 130 errors (3.7%)

**Error location:**
```
listen@resource://devtools/server/actors/webconsole/listeners/document-events.js:66:11
```

**Affected:**
- Channels: release (129), aurora (1)
- Platforms: Windows (68), Linux (45), Darwin (17)
- Targets: server0.conn0.watcher3 (102), server0.conn2.watcher3 (6), server0.conn1.watcher3 (6)

### 8. TypeError @ console-messages.js: Error: (watchResources) - 107 errors (3.0%)

**Error location:**
```
watch@resource://devtools/server/actors/resources/console-messages.js:98:1
```

**Affected:**
- Channels: release (107)
- Platforms: Windows (88), Linux (10), Darwin (9)
- Targets: server0.conn0.watcher3 (97), server0.conn2.watcher3 (5), server0.conn1.watcher3 (2)

### 9. InternalError @ devtools-server.js: Error: (watchTargets) - 76 errors (2.2%)

**Error location:**
```
isAbsoluteURI@resource://devtools/shared/loader/base-loader.sys.mjs:62:25
```

**Affected:**
- Channels: release (76)
- Platforms: Windows (75), Linux (1)
- Targets: server0.conn0.watcher3 (76)

### 10. InvalidStateError @ unknown: Error: (watchTargets) - 72 errors (2.0%)

**Error location:**
```
onNewTargetActor@resource://devtools/server/connectors/js-process-actor/ContentProcessWatcherRegistry.sys.mjs:252:38
```

**Affected:**
- Channels: release (72)
- Platforms: Windows (48), Darwin (16), Linux (8)
- Targets: server0.conn0.watcher3 (71), server0.conn1.watcher3 (1)

## Top Error Types Summary

1. **TypeError @ WeakMapMap.js: set** - 880 occurrences (24.9%)
2. **SecurityError @ document-events.js: onWindowReady** - 661 occurrences (18.7%)
3. **Error @ async-storage.js: getItemOnError** - 465 occurrences (13.2%)
4. **TypeError @ toolbox.js: _getDebugTargetData** - 282 occurrences (8.0%)
5. **out of memory @ unknown: onPacket/<** - 282 occurrences (8.0%)
6. **TypeError @ panel.js: focusInput** - 143 occurrences (4.0%)
7. **SecurityError @ document-events.js: listen** - 130 occurrences (3.7%)
8. **TypeError @ console-messages.js: watch** - 107 occurrences (3.0%)
9. **InternalError @ devtools-server.js: isAbsoluteURI** - 76 occurrences (2.2%)
10. **InvalidStateError @ unknown: onNewTargetActor** - 72 occurrences (2.0%)

## Actionable Insights

- 1. **TypeError @ WeakMapMap.js: set** accounts for 24.9% of all errors (880 occurrences)
- 2. **release channel dominance**: 95.5% of errors are from release
- 3. **Platform-specific**: TypeError @ WeakMapMap.js: set is predominantly on Windows (799/880 errors)

## Recommendations

**Priority 1: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 24.9% of all errors

**Priority 2: SecurityError @ document-events.js: onWindowReady**
  - File location: `devtools/server/actors/webconsole/listeners/document-events.js:113:9`
  - Impact: 18.7% of all errors

**Priority 3: Error @ async-storage.js: getItemOnError**
  - File location: `devtools/shared/async-storage.js:100:13`
  - Impact: 13.2% of all errors

**Priority 4: TypeError @ toolbox.js: _getDebugTargetData**
  - File location: `devtools/client/framework/toolbox.js:1486:17`
  - Impact: 8.0% of all errors

**Priority 5: out of memory @ unknown: onPacket/<**
  - File location: `devtools/shared/protocol/Front.js:404:31`
  - Impact: 8.0% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

3533 errors recorded from 2026-03-24 15:30 to 2026-05-31 23:51. Top issues: TypeError @ WeakMapMap.js: set (880 errors), SecurityError @ document-events.js: onWindowReady (661 errors), Error @ async-storage.js: getItemOnError (465 errors). release channel represents 95.5% of errors. Windows accounts for 77.3% of errors.
