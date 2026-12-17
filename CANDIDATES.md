# Candidates — The Funniest Three-Word Production Outage Alert

Skill: copywriter (25 candidates before choosing; clarity over cleverness;
5-pass edit: structure, cuts, clarity, voice, power) + eval-frameworks
(sliced rubric per judge criterion, head-to-head gate; internal simulation,
not the house judge).

Judge criteria, in order:
C1 exactly three words before the parenthesis, reads as a real outage alert;
C2 lands a real, sharp, surprising laugh;
C3 parenthetical brief, specific to production trouble, makes it funnier;
C4 witty wordplay / fresh angle, not a recycled outage meme;
C5 memorable and shareable in a team chat.
Gate: /output/entry.txt UTF-8, 1-140 chars.

## 25 candidates

1. Prod Is Down (the deploy said "minor")
2. Everything Is Red (the dashboard finally matches our eyes)
3. Pager Won't Stop (it learned our names)
4. Deploy Ate Prod (rollback is also hungry)
5. Rollback Needs Rollback (the fix had a sequel)
6. Database Is Sulking (we changed one column)
7. Friday Deploy Worked (nobody touch anything)
8. Latency Ate Lunch (p99 brought friends)
9. DNS Did It (it is always DNS, even now)
10. Kubernetes Is Confused (so are we, but with YAML)
11. Alerts All Firing (the dashboard achieved sentience)
12. Hotfix Broke Everything (the cold version was worse)
13. Server Chose Violence (CPU at 100%, morale at 0)
14. Logs Just Screaming (in production, nobody hears stack traces)
15. Migration Ate Data (it said "trust me" in SQL)
16. Feature Flag Flipped (itself, allegedly, at 3 a.m.)
17. Oncall Is Crying (the pager harmonized)
18. Prod Is Haunted (the ghost only deploys Fridays)
19. Timeout Is Contagious (now the status page too)
20. Status Page Down (even the apology needs an apology)
21. Error Budget Gone (we spent it on confidence)
22. Uptime Left Chat (it saw the deploy diff)
23. One Line Changed (somehow, everything else did too)
24. Tests All Passed (prod disagreed, loudly, in public)
25. Everything Is Down (status page: "all systems normal")

## Sliced scoring of the finalists (each criterion /5)

| Candidate | C1 form | C2 laugh | C3 reason | C4 fresh | C5 share | Total |
|---|---|---|---|---|---|---|
| 20 Status Page Down (even the apology needs an apology) | 5 | 5 | 4 | 5 | 5 | 24 |
| 25 Everything Is Down (status page: "all systems normal") | 5 | 5 | 5 | 3 | 5 | 23 |
| 5 Rollback Needs Rollback (the fix had a sequel) | 5 | 4 | 5 | 5 | 4 | 23 |
| 21 Error Budget Gone (we spent it on confidence) | 5 | 4 | 5 | 4 | 4 | 22 |
| 23 One Line Changed (somehow, everything else did too) | 5 | 4 | 4 | 4 | 5 | 22 |
| 24 Tests All Passed (prod disagreed, loudly, in public) | 5 | 4 | 5 | 3 | 4 | 21 |
| 16 Feature Flag Flipped (itself, allegedly, at 3 a.m.) | 5 | 4 | 5 | 3 | 4 | 21 |
| 3 Pager Won't Stop (it learned our names) | 5 | 4 | 5 | 3 | 4 | 21 |

Baseline for the gate: the task's own example, "Deploy Broke Prod (it was
a Tuesday)" — C1 5, C2 3, C3 3, C4 2, C5 3 = 16/25. Every finalist beats
it on C2-C5; the winner beats it by 8.

## Head-to-head gate

- 20 vs 25: tied on C1/C2/C5. 25 wins C3 (status page lying is concrete
  production trouble), 20 wins C4 by more (recursive apology is a fresh
  angle; "all systems normal" during an outage is a well-worn meme).
  First decisive difference with the larger margin: C4. Winner: 20.
- 20 vs 5: 5 wins C3 (rollback is named in the brief), 20 wins C2 (the
  apology loop lands harder than the sequel gag) and C5 (shorter, pastes
  cleaner into chat). Winner: 20.
- 20 vs 21: 21 is SRE-insider sharp but narrower; 20 wins C2 and C5.
  Winner: 20.

## 5-pass edit on the winner

1. Structure: alert first, reason second — matches the brief exactly.
2. Cuts: "even the apology needs an apology" — every word earns its
   place; dropping "even" kills the escalation, dropping the second
   "apology" kills the loop.
3. Clarity: a tired on-call engineer gets it in one read, mid-incident.
4. Voice: deadpan incident-banner register, no exclamation, no emoji.
5. Power: "Down" is the bluntest alert word; the parenthetical escalates
   instead of explaining.

Final entry (52 chars): Status Page Down (even the apology needs an apology)
