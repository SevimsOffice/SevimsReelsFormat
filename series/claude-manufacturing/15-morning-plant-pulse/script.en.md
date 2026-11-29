# Episode 15/17 · Morning Plant Pulse (chain) (English)

Department: Production & operations · Chain: `morning-plant-pulse` (data-consolidate → daily-production-report)

## Thumbnail text (above the head)
**The morning report, ready before you are**

## Text to read in HeyGen
> Production meeting in five minutes. Are yesterday's numbers still in Excel?
>
> [INTRO]  ← don't read; the standard intro + 'where to start' go here
>
> The Morning Plant Pulse chain runs overnight. It joins the planning, production and maintenance exports and flags the records that don't match. Then it computes output against plan, OEE with its three components, downtime ranked by minutes and by frequency, and the losses in money. It lists the exceptions that need a decision today and updates an operations dashboard with 14 and 30 day trends. The report is waiting when you arrive; the decisions are yours in the meeting.
>
> Where would this skill help in your plant? Tell me in the comments, and follow for the next one.

## Screen recording (Claude)
- Open a new chat · attach: `sample-data/uretim-vardiya.csv`, `sample-data/bakim-kayitlari.csv`
- **PROMPT** (paste):
```
Run the morning plant pulse chain on the attached shift and maintenance files: yesterday's OEE, downtime, and today's exceptions.
```
- Record until the answer finishes. Details: CEKIM-REHBERI.md

## Caption
The morning report, ready before you are Claude for Manufacturing series, episode 15/17: Morning Plant Pulse (chain). #ClaudeAI #Manufacturing #IndustrialEngineering #AI

## Source note
Skill name and purpose: Anthropic claude-plugins-official/claude-for-manufacturing (skills/morning-plant-pulse) + claude.com/plugins/claude-for-manufacturing. No overclaiming; human sign-off is stated.
