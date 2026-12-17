---
name: elf-fortune-maintenance
description: Continue development and regression testing for 精灵转运战记 from its versioned handoff.
---
Read HANDOFF.md and DECISIONS.md first. Use manifest.json for verified builds and downloads. Keep the browser build, WeChat preview, and art gallery versions separate. Before changing a boss, reproduce the encounter and exercise attack release, cooldown, and interruption at each supported battle speed. Do not infer damage changes from animation duration. Use the stable camera boundaries. Test rewards and awakening via a real save and assert no duplicate grants. Validate offline asset preload before a WeChat preview. Report which results are simulation, browser, or physical-device evidence. Use project-owner credentials only when requested to publish.


Run node verify.cjs and node replay.cjs on the untouched checkout. Test grade-4 acquisition, simultaneous grants, promotion and non-grant controls. Preserve drop rates.
