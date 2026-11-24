# DevTools Toolbox Error Analysis - Server Protocol Errors
**Period**: 2026-06-24 23:14 to 2026-08-17 02:07
**Total Errors**: 5080

## Overview

The analysis reveals 5080 server protocol errors, with the most common error type being 'TypeError @ WeakMapMap.js' (17.6%). **95.9% occur on release**. Windows users account for 77.8% of all errors.

## Platform Distribution

- **Windows**: 3952 errors (77.8%)
- **Linux**: 649 errors (12.8%)
- **Darwin**: 479 errors (9.4%)

## Channel Distribution

- **release**: 4872 errors (95.9%)
- **aurora**: 155 errors (3.1%)
- **nightly**: 21 errors (0.4%)
- **beta**: 15 errors (0.3%)
- **default**: 9 errors (0.2%)
- **esr**: 6 errors (0.1%)
- ****: 1 errors (0.0%)
- **unknown**: 1 errors (0.0%)

## Error Breakdown by Category

### 1. TypeError @ WeakMapMap.js: TypeError: (undefined) - 893 errors (17.6%)

**Error location:**
```
set@resource://devtools/client/shared/WeakMapMap.js:73:18
```

**Affected:**
- Channels: release (847), aurora (40), nightly (4),  (1), unknown (1)
- Platforms: Windows (765), Linux (75), Darwin (53)
- Targets: undefined (893)

### 2. Error @ Front.js: Error: (undefined) - 845 errors (16.6%)

**Error location:**
```
baseFrontClassDestroy@resource://devtools/shared/protocol/Front.js:105:23
```

**Affected:**
- Channels: release (842), aurora (2), beta (1)
- Platforms: Windows (711), Linux (85), Darwin (49)
- Targets: undefined (845)

### 3. SecurityError @ document-events.js: Error: (watchResources) - 795 errors (15.6%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (789), aurora (5), esr (1)
- Platforms: Windows (617), Linux (112), Darwin (66)
- Targets: server0.conn0.watcher3 (648), server0.conn1.watcher3 (36), server0.conn2.watcher3 (19)

### 4. TypeError @ node.js: Error: (documentElement) - 531 errors (10.5%)

**Error location:**
```
get isScrollable@resource://devtools/server/actors/inspector/node.js:415:33
```

**Affected:**
- Channels: release (528), esr (2), default (1)
- Platforms: Windows (486), Linux (26), Darwin (19)
- Targets: server0.conn0.watcher2.process1208//domwalker21 (326), server0.conn0.watcher2.process7//domwalker21 (14), server0.conn0.watcher2.process9//domwalker21 (6)

### 5. TypeError @ event-collector.js: Error: (querySelector) - 486 errors (9.6%)

**Error location:**
```
getDOMListeners@resource://devtools/server/actors/inspector/event-collector.js:278:21
```

**Affected:**
- Channels: release (452), aurora (27), esr (3), default (3), beta (1)
- Platforms: Windows (230), Linux (154), Darwin (102)
- Targets: server0.conn0.watcher2.process7//domwalker21 (26), server0.conn0.watcher2.process10//domwalker23 (6), server0.conn0.watcher2.process8//domwalker21 (5)

### 6. TypeError @ inspector.js: TypeError: (undefined) - 322 errors (6.3%)

**Error location:**
```
#getDefaultNodeForSelection/defaultNodeSelectors<@resource://devtools/client/inspector/inspector.js:729:13
```

**Affected:**
- Channels: release (300), aurora (19), nightly (2), default (1)
- Platforms: Windows (242), Darwin (44), Linux (36)
- Targets: undefined (322)

### 7. out of memory @ unknown: Error: (watchTargets) - 185 errors (3.6%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (181), beta (3), aurora (1)
- Platforms: Windows (132), Linux (35), Darwin (18)
- Targets: server0.conn0.watcher3 (147), server0.conn2.watcher3 (11), server0.conn1.watcher3 (9)

### 8. TypeError @ console-messages.js: Error: (watchResources) - 158 errors (3.1%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (158)
- Platforms: Windows (138), Linux (12), Darwin (8)
- Targets: server0.conn0.watcher3 (150), server0.conn7.watcher3 (2), server0.conn49.watcher3 (1)

### 9. TypeError @ window-global.js: Error: (watchTargets) - 91 errors (1.8%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (91)
- Platforms: Windows (90), Linux (1)
- Targets: server0.conn0.watcher3 (91)

### 10. InvalidStateError @ unknown: Error: (watchTargets) - 82 errors (1.6%)

**Error location:**
```
sendQuery/<@resource://devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18
```

**Affected:**
- Channels: release (82)
- Platforms: Windows (57), Linux (20), Darwin (5)
- Targets: server0.conn0.watcher3 (82)

## Top Error Types Summary

1. **TypeError @ WeakMapMap.js: set** - 893 occurrences (17.6%)
2. **Error @ Front.js: baseFrontClassDestroy** - 845 occurrences (16.6%)
3. **SecurityError @ document-events.js: sendQuery/<** - 795 occurrences (15.6%)
4. **TypeError @ node.js: get isScrollable** - 531 occurrences (10.5%)
5. **TypeError @ event-collector.js: getDOMListeners** - 486 occurrences (9.6%)
6. **TypeError @ inspector.js: #getDefaultNodeForSelection/defaultNodeSelectors<** - 322 occurrences (6.3%)
7. **out of memory @ unknown: sendQuery/<** - 185 occurrences (3.6%)
8. **TypeError @ console-messages.js: sendQuery/<** - 158 occurrences (3.1%)
9. **TypeError @ window-global.js: sendQuery/<** - 91 occurrences (1.8%)
10. **InvalidStateError @ unknown: sendQuery/<** - 82 occurrences (1.6%)

## Actionable Insights

- 1. **TypeError @ WeakMapMap.js: set** accounts for 17.6% of all errors (893 occurrences)
- 2. **release channel dominance**: 95.9% of errors are from release
- 3. **Platform-specific**: TypeError @ WeakMapMap.js: set is predominantly on Windows (765/893 errors)

## Recommendations

**Priority 1: TypeError @ WeakMapMap.js: set**
  - File location: `devtools/client/shared/WeakMapMap.js:73:18`
  - Impact: 17.6% of all errors

**Priority 2: Error @ Front.js: baseFrontClassDestroy**
  - File location: `devtools/shared/protocol/Front.js:105:23`
  - Impact: 16.6% of all errors

**Priority 3: SecurityError @ document-events.js: sendQuery/<**
  - File location: `devtools/server/connectors/js-process-actor/DevToolsProcessParent.sys.mjs:363:18`
  - Impact: 15.6% of all errors

**Priority 4: TypeError @ node.js: get isScrollable**
  - File location: `devtools/server/actors/inspector/node.js:415:33`
  - Impact: 10.5% of all errors

**Priority 5: TypeError @ event-collector.js: getDOMListeners**
  - File location: `devtools/server/actors/inspector/event-collector.js:278:21`
  - Impact: 9.6% of all errors

---

## DevTools Toolbox Server Protocol Errors (7-day analysis)

5080 errors recorded from 2026-06-24 23:14 to 2026-08-17 02:07. Top issues: TypeError @ WeakMapMap.js: set (893 errors), Error @ Front.js: baseFrontClassDestroy (845 errors), SecurityError @ document-events.js: sendQuery/< (795 errors). release channel represents 95.9% of errors. Windows accounts for 77.8% of errors.
