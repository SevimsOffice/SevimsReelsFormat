# Episode 13/17 · RFQ to Quote (chain) (English)

Department: Sales & quoting · Chain: `rfq-to-quote` (customer-inquiry-intake → quote-build)

## Thumbnail text (above the head)
**From RFQ to quote in one flow**

## Text to read in HeyGen
> An RFQ just landed. When does the quote go out: tomorrow, or next week?
>
> [INTRO]  ← don't read; the standard intro + 'where to start' go here
>
> RFQ to Quote is our first chain: it runs several skills in order. First it reads the inquiry and the drawing, lists what's missing and the questions for the customer, and suggests bid or no-bid. It waits while the customer answers. Then it pulls cost history and routings, shows where every machine hour comes from, and drafts the quote. There are four approval gates on the way; at each one, you decide.
>
> Where would this skill help in your plant? Tell me in the comments, and follow for the next one.

## Screen recording (Claude)
- Open a new chat · attach: `sample-data/rfq-customer-email.md`, `sample-data/gecmis-isler.csv`
- **PROMPT** (paste):
```
Run the attached customer inquiry through the RFQ-to-quote chain: first list what's missing and the questions, then draft a quote from past jobs.
```
- Record until the answer finishes. Details: CEKIM-REHBERI.md

## Caption
From RFQ to quote in one flow Claude for Manufacturing series, episode 13/17: RFQ to Quote (chain). #ClaudeAI #Manufacturing #IndustrialEngineering #AI

## Source note
Skill name and purpose: Anthropic claude-plugins-official/claude-for-manufacturing (skills/rfq-to-quote) + claude.com/plugins/claude-for-manufacturing. No overclaiming; human sign-off is stated.
