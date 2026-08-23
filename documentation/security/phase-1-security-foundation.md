# Phase 1 Security Foundation

Every future NOVA component that proposes a computer action must create an `ActionRequest` and call `ActionValidator.validate()` before execution. The validator resolves an applicable permission, evaluates the central policy, and records the outcome in the local SQLite audit log.

| Risk | Examples | Phase 1 policy |
| --- | --- | --- |
| Low | Read information, open applications | Requires an allow decision; otherwise ask first. |
| Medium | Create folders, rename files, move files | Always requires explicit confirmation. |
| High | Delete files, browser submissions, downloads | Always requires explicit confirmation. |
| Critical | CMD/PowerShell, registry, Windows settings, shutdown/restart | Disabled by default. |

This is a policy skeleton only. It contains no automation executor and cannot control the computer. A future module must add the desktop executor separately and must never bypass this validation layer.
