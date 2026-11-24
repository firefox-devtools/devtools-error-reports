# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-07-14 00:48 to 2026-08-30 23:48
**Total Errors**: 4519

## Overview

The analysis reveals 4519 server protocol errors, with the most common error type being 'Error @ Front.js' (20.6%). **95.7% occur on release**. Windows users account for 79.1% of all errors.

## Platform Distribution

- **Windows**: 3576 errors (79.1%)
- **Linux**: 519 errors (11.5%)
- **Darwin**: 424 errors (9.4%)

## Channel Distribution

- **release**: 4326 errors (95.7%)
- **aurora**: 156 errors (3.5%)
- **default**: 14 errors (0.3%)
- **beta**: 9 errors (0.2%)
- **nightly**: 9 errors (0.2%)
- **esr**: 5 errors (0.1%)

## Error Breakdown by Category

### 1. Error @ Front.js: Error: (undefined) - 815 errors (18.0%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:119:23
```

**Affected:**
- Channels: release (788), aurora (22), nightly (2), default (2), beta (1)
- Platforms: Windows (725), Linux (56), Darwin (34)
- Targets: undefined (815)

### 2. TypeError @ WeakMapMap.js: TypeError: (undefined) - 778 errors (17.2%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (742), aurora (32), nightly (2), beta (2)
- Platforms: Windows (674), Linux (56), Darwin (48)
- Targets: undefined (778)

### 3. SecurityError @ document-events.js: Error: (watchResources) - 755 errors (16.7%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18
```

**Affected:**
- Channels: release (751), aurora (4)
- Platforms: Windows (643), Darwin (70), Linux (42)
- Targets: server0.conn0.watcher3 (631), server0.conn1.watcher3 (40), server0.conn2.watcher3 (23)

### 4. TypeError @ inspector.js: TypeError: (undefined) - 322 errors (7.1%)

**Error location:**
```
#getDefaultNodeForSelection/defaultNodeSelectors<@resource://devtools/client/inspector/inspector.js:729:13
```

**Affected:**
- Channels: release (304), aurora (17), beta (1)
- Platforms: Windows (241), Linux (42), Darwin (39)
- Targets: undefined (322)

### 5. TypeError @ node.js: Error: (documentElement) - 258 errors (5.7%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (248), aurora (7), nightly (2), beta (1)
- Platforms: Windows (203), Darwin (30), Linux (25)
- Targets: server0.conn0.watcher2.process6//domwalker278 (28), server0.conn0.watcher2.process6//domwalker277 (25), server0.conn0.watcher2.process9//domwalker22 (7)

### 6. out of memory @ unknown: Error: (watchTargets) - 156 errors (3.5%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18
```

**Affected:**
- Channels: release (154), aurora (2)
- Platforms: Windows (102), Darwin (34), Linux (20)
- Targets: server0.conn0.watcher3 (105), server0.conn2.watcher3 (10), server0.conn1.watcher3 (7)

### 7. TypeError @ event-collector.js: Error: (querySelector) - 153 errors (3.4%)

**Error location:**
```
getDOMListeners@resource://devtools/server/actors/inspector/event-collector.js:278:21
```

**Affected:**
- Channels: release (133), aurora (13), default (5), esr (2)
- Platforms: Linux (83), Windows (49), Darwin (21)
- Targets: server0.conn0.watcher2.process278//domwalker85 (4), server0.conn0.watcher2.process8//domwalker38 (3), server0.conn0.watcher2.process9//domwalker59 (3)

### 8. TypeError @ console-messages.js: Error: (watchResources) - 143 errors (3.2%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18
```

**Affected:**
- Channels: release (139), aurora (3), beta (1)
- Platforms: Windows (121), Darwin (14), Linux (8)
- Targets: server0.conn0.watcher3 (136), server0.conn1.watcher3 (5), server0.conn93.watcher3 (1)

### 9. SecurityError @ document-events.js: Error: (watchResources) - 135 errors (3.0%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (133), default (1), esr (1)
- Platforms: Windows (78), Linux (43), Darwin (14)
- Targets: server0.conn0.watcher3 (110), server0.conn1.watcher3 (9), server0.conn8.watcher3 (2)

### 10. SecurityError @ event-collector.js: Error: (querySelector) - 118 errors (2.6%)

**Error location:**
```
getDOMListeners@resource://devtools/server/actors/inspector/event-collector.js:283:21
```

**Affected:**
- Channels: release (118)
- Platforms: Windows (118)
- Targets: server0.conn0.watcher2.process3//domwalker102 (3), server0.conn0.watcher2.process13//domwalker118 (3), server0.conn0.watcher2.process10//domwalker110 (3)

## Top Error Types Summary

1. **Error @ Front.js: baseFrontClassDestroy** - 815 occurrences (18.0%)
2. **TypeError @ WeakMapMap.js: set** - 778 occurrences (17.2%)
3. **SecurityError @ document-events.js: sendQuery/<** - 755 occurrences (16.7%)
4. **TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<** - 322 occurrences (7.1%)
5. **TypeError @ node.js: get isScrollable** - 258 occurrences (5.7%)
6. **out of memory @ unknown: sendQuery/<** - 156 occurrences (3.5%)
7. **TypeError @ event-collector.js: getDOMListeners** - 153 occurrences (3.4%)
8. **TypeError @ console-messages.js: sendQuery/<** - 143 occurrences (3.2%)
9. **SecurityError @ document-events.js: sendQuery/<** - 135 occurrences (3.0%)
10. **SecurityError @ event-collector.js: getDOMListeners** - 118 occurrences (2.6%)

## Actionable Insights

- 1. **Error @ Front.js: baseFrontClassDestroy** accounts for 18.0% of all errors (815 occurrences)
- 2. **release channel dominance**: 95.7% of errors are from release
- 3. **Platform-specific**: Error @ Front.js: baseFrontClassDestroy is predominantly on Windows (725/815 errors)

## Recommendations

**Priority 1: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:119:23`
  - Impact: 18.0% of all errors

**Priority 2: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 17.2% of all errors

**Priority 3: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:365:18`
  - Impact: 16.7% of all errors

**Priority 4: TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<**
  - File location: `devtools/client/inspector/inspector.js:729:13`
  - Impact: 7.1% of all errors

**Priority 5: TypeError @ node.js: get isScrollable**
  - File location: `devtools/server/actors/inspector/node.js:415:33`
  - Impact: 5.7% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

4519 errors recorded from 2026-07-14 00:48 to 2026-08-30 23:48. Top issues: Error @ Front.js: baseFrontClassDestroy (815 errors), TypeError @ WeakMapMap.js: set (778 errors), SecurityError @ document-events.js: sendQuery/< (755 errors). release channel represents 95.7% of errors. Windows accounts for 79.1% of errors.
