# Blind test protocol (written before any arm ran)

1. **Skill frozen first.** v1.0.1 (`FREEZE_v1.0.1/SHA256SUMS` = `99cb3853…`) was frozen before the cases existed.
2. **Cases written by a separate agent** that was told not to open the skill, its tests, the development files or any
   accessibility checker's source. 10 small projects: 4 React + Tailwind, 4 HTML/CSS with `:root` tokens, 1 Vue, 1 Svelte;
   2 carry a `tokens.json`. 45 planted problems of 15 types, 29 labelled decoys (correct code that looks suspicious).
   Every planted contrast fails and every contrast decoy passes (WCAG formula, computed by the case writer).
3. **Labels sealed:** `labels.json` hashed (`LABELS_HASH.txt` = `176ca2aa…`) and moved to `sealed/` before the arms ran.
4. **Two arms, same instructions, separate copies of the cases:**
   - **S**: an agent given the frozen skill (`SKILL.md` + scripts).
   - **B**: an equally capable agent without the skill, told to be careful and allowed any tool on the machine
     (Python, Node/npm, Chrome, Playwright).
   Both write `findings.json` per case (file, line, type from a fixed list, severity, description, fix) before editing,
   then fix the files.
5. **Scoring (`score.py`, written before the arms ran):** a finding counts for a planted problem when case, file and type
   match and the line is within 3. A finding on a decoy is a false alarm. Findings matching nothing in the key are listed
   as "not in key" and judged by hand afterwards (some may be real problems the case writer didn't label).
6. Each arm runs once. No change to the skill, the cases or the scorer after the runs; any later fix is a new version and
   is reported as not blind.
