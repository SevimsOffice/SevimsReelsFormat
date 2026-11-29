# Episode 16/17 · Breakdown to Next Report (chain) (English)

Department: Maintenance · Chain: `breakdown-to-next-report` (breakdown-diagnosis → daily-production-report)

## Thumbnail text (above the head)
**Machine down: from diagnosis to tomorrow's report**

## Text to read in HeyGen
> A machine stopped overnight. Will the cause be in the morning report?
>
> [INTRO]  ← don't read; the standard intro + 'where to start' go here
>
> The Breakdown to Next Report chain goes from the failure to the report. It reads the sensor window before the stop, the machine's maintenance history and the technicians' free-text notes, the photos, and the manufacturer's manual together. If there's a safety risk, it says so first. It ranks the likely causes with the cheapest test to tell them apart. Then it puts the diagnosis and the downtime into the next morning's production report. Your team still does the repair.
>
> Where would this skill help in your plant? Tell me in the comments, and follow for the next one.

## Screen recording (Claude)
- Open a new chat · attach: `sample-data/bakim-kayitlari.csv`
- **PROMPT** (paste):
```
CNC-3 stopped overnight. Run the breakdown chain with the attached maintenance log: likely causes, the test that tells them apart, and the downtime entry for the morning report.
```
- Record until the answer finishes. Details: CEKIM-REHBERI.md

## Caption
Machine down: from diagnosis to tomorrow's report Claude for Manufacturing series, episode 16/17: Breakdown to Next Report (chain). #ClaudeAI #Manufacturing #IndustrialEngineering #AI

## Source note
Skill name and purpose: Anthropic claude-plugins-official/claude-for-manufacturing (skills/breakdown-to-next-report) + claude.com/plugins/claude-for-manufacturing. No overclaiming; human sign-off is stated.
