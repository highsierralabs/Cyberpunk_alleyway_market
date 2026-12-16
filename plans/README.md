---
owns: [LICENSE, architecture.md, AGENTS.md, CLAUDE.md, docs/GOVERNANCE.md, docs/RUN_LOG.md, .gitattributes, .gitignore, .githooks/**, .gcg/contract.json, .gcg/open-items.json, docs/verification/**]
---

# Production plans

| Plan | Deliverable | Needs |
|---|---|---|
| [T00](T00-foundation.md) | Foundation and common clock | — |
| [T01](T01-city.md) | The block, cross street and club | T00 |
| [T02](T02-food.md) | Kitchens under canvas | T00 |
| [T03](T03-cast.md) | Vendors, diners and a crowd | T00 |
| [T04](T04-retail.md) | Electronic repair and video exchange | T00 |
| [T05](T05-effects.md) | Rain and projected light | T00 |
| [T06](T06-sound.md) | The market heard from five distances | T00 |
| [T07](T07-production.md) | Direction, assembly and motion picture | T01, T02, T03, T04, T05, T06 |
| [T08](T08-polish.md) | Exclusive picture and sound polish | T07 |
| [T09](T09-release.md) | Private release and viewing guide | T08 |

Foundation → city, food and cast → retail, effects and sound → integration → independent use → exclusive polish → review and fixes → release.

Read [AGENTS.md](../AGENTS.md), [the design](../architecture.md) and your plan. Use the pinned kit, the layout and the shot clock. From the project root, preview your own department using `node scripts/build.mjs preview T02` with the corresponding ID. Audio and packaging have their own acceptance paths. Run `node scripts/gcg-evidence.mjs run task-T02` with your ID once registered. Report exit, receipt, observations and gaps. Record changes in the owning plan only. Never run the whole gate alongside another worker.
