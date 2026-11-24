# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-08-20 03:47 to 2026-10-11 23:54
**Total Errors**: 3346

## Overview

The analysis reveals 3346 server protocol errors, with the most common error type being 'SecurityError @ document-events.js' (30.5%). **96.7% occur on release**. Windows users account for 83.0% of all errors.

## Platform Distribution

- **Windows**: 2776 errors (83.0%)
- **Linux**: 317 errors (9.5%)
- **Darwin**: 253 errors (7.6%)

## Channel Distribution

- **release**: 3237 errors (96.7%)
- **aurora**: 64 errors (1.9%)
- **beta**: 22 errors (0.7%)
- **default**: 13 errors (0.4%)
- **nightly**: 9 errors (0.3%)
- ****: 1 errors (0.0%)

## Error Breakdown by Category

### 1. SecurityError @ document-events.js: Error: (watchResources) - 1019 errors (30.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (985), aurora (29), nightly (3), beta (2)
- Platforms: Windows (814), Linux (104), Darwin (101)
- Targets: server0.conn0.watcher3 (834), server0.conn1.watcher3 (52), server0.conn2.watcher3 (36)

### 2. TypeError @ node.js: Error: (documentElement) - 956 errors (28.6%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (943), aurora (11), nightly (2)
- Platforms: Windows (908), Linux (31), Darwin (17)
- Targets: server0.conn0.watcher2.process5//domwalker21 (445), server0.conn0.watcher2.process8//domwalker21 (199), server0.conn0.watcher2.process8//domwalker22 (16)

### 3. out of memory @ unknown: Error: (watchTargets) - 210 errors (6.3%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (197), aurora (8), default (3), nightly (2)
- Platforms: Windows (154), Darwin (31), Linux (25)
- Targets: server0.conn0.watcher3 (147), server0.conn2.watcher3 (12), server0.conn1.watcher3 (11)

### 4. TypeError @ console-messages.js: Error: (watchResources) - 201 errors (6.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (198), aurora (3)
- Platforms: Windows (176), Linux (13), Darwin (12)
- Targets: server0.conn0.watcher3 (188), server0.conn3.watcher3 (3), server0.conn1.watcher3 (3)

### 5. Error @ Front.js: Error: (undefined) - 165 errors (4.9%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:119:23
```

**Affected:**
- Channels: release (163),  (1), beta (1)
- Platforms: Windows (117), Linux (40), Darwin (8)
- Targets: undefined (165)

### 6. TypeError @ WeakMapMap.js: TypeError: (undefined) - 155 errors (4.6%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (153), default (1), nightly (1)
- Platforms: Windows (108), Linux (27), Darwin (20)
- Targets: undefined (155)

### 7. InvalidStateError @ unknown: Error: (watchTargets) - 101 errors (3.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (99), aurora (2)
- Platforms: Windows (84), Darwin (10), Linux (7)
- Targets: server0.conn0.watcher3 (100), server0.conn1.watcher3 (1)

### 8. TypeError @ document-events.js: Error: (watchResources) - 83 errors (2.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (82), aurora (1)
- Platforms: Windows (73), Linux (5), Darwin (5)
- Targets: server0.conn0.watcher3 (74), server0.conn1.watcher3 (3), server0.conn3.watcher3 (2)

### 9. TypeError @ window-global.js: Error: (watchTargets) - 62 errors (1.9%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18
```

**Affected:**
- Channels: release (43), beta (19)
- Platforms: Windows (62)
- Targets: server0.conn0.watcher3 (62)

### 10. TypeError @ inspector.js: TypeError: (undefined) - 59 errors (1.8%)

**Error location:**
```
#getDefaultNodeForSelection/defaultNodeSelectors<@resource://devtools/client/inspector/inspector.js:729:13
```

**Affected:**
- Channels: release (56), default (2), aurora (1)
- Platforms: Windows (33), Linux (20), Darwin (6)
- Targets: undefined (59)

## Top Error Types Summary

1. **SecurityError @ document-events.js: sendQuery/<** - 1019 occurrences (30.5%)
2. **TypeError @ node.js: get isScrollable** - 956 occurrences (28.6%)
3. **out of memory @ unknown: sendQuery/<** - 210 occurrences (6.3%)
4. **TypeError @ console-messages.js: sendQuery/<** - 201 occurrences (6.0%)
5. **Error @ Front.js: baseFrontClassDestroy** - 165 occurrences (4.9%)
6. **TypeError @ WeakMapMap.js: set** - 155 occurrences (4.6%)
7. **InvalidStateError @ unknown: sendQuery/<** - 101 occurrences (3.0%)
8. **TypeError @ document-events.js: sendQuery/<** - 83 occurrences (2.5%)
9. **TypeError @ window-global.js: sendQuery/<** - 62 occurrences (1.9%)
10. **TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<** - 59 occurrences (1.8%)

## Actionable Insights

- 1. **SecurityError @ document-events.js: sendQuery/<** accounts for 30.5% of all errors (1019 occurrences)
- 2. **release channel dominance**: 96.7% of errors are from release
- 3. **Platform-specific**: TypeError @ node.js: get isScrollable is predominantly on Windows (908/956 errors)

## Recommendations

**Priority 1: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 30.5% of all errors

**Priority 2: TypeError @ node.js: get isScrollable**
  - File location: `devtools/server/actors/inspector/node.js:415:33`
  - Impact: 28.6% of all errors

**Priority 3: out of memory @ unknown: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 6.3% of all errors

**Priority 4: TypeError @ console-messages.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:381:18`
  - Impact: 6.0% of all errors

**Priority 5: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:119:23`
  - Impact: 4.9% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

3346 errors recorded from 2026-08-20 03:47 to 2026-10-11 23:54. Top issues: SecurityError @ document-events.js: sendQuery/< (1019 errors), TypeError @ node.js: get isScrollable (956 errors), out of memory @ unknown: sendQuery/< (210 errors). release channel represents 96.7% of errors. Windows accounts for 83.0% of errors.
