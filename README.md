# UAE AI Brain Map — microscope v1 (local preview)

Built 26 December 2026 for Mohammed Abdallah. **Not published. Live site not replaced. Nothing posted to LinkedIn.**

Mohammed's concept, Claude's structure: two lenses (China, America), one UAE stage,
five depths one at a time — AI infrastructure → financial institutions → insurance →
health insurance → the human. Lens switch changes lit links only; layout stays still.
The drawn microscope is the sole control centre: eyepieces view the UAE through that lens, tube/objective look closer, focus knob backs up, UAE stage shows the UAE itself, layers/human jump to depth. Trail is display only. Other industries are closed doors marked later.
Initially only the microscope is visible. Clicking a microscope part reveals only that part's content below — lens, stage, depth, or a single node — and nothing else. Country flags replace country names on the lenses and stage (accessible labels keep the names); clicking a lens/stage recolours the background in its flag colours (US red/white/blue, China red/gold, UAE red/green/white/black), and × restores the default background. Lens filtering: the American flag shows the UAE through the American lens — the 2 UAE nodes connected to American players (G42/Core42, Khazna/Stargate UAE) and their 4 connecting links — not America alone. The Chinese flag shows the UAE through the Chinese lens — the 1 UAE node connected to Chinese players (G42/Core42) and its 2 connecting links — not China alone. The UAE stage shows the UAE itself: 18 UAE nodes and 17 links between them. The lens filter also holds for node/depth clicks until × clears it. A clear × button on the shown content hides it again, returning to microscope only (Escape also hides).

- Nodes: 22 total (max 25), per depth {1: 6, 2: 4, 3: 4, 4: 6, 5: 2} (max 6)
- Links: 24, each one verb, date, status, confidence, evidence type, lens, source
- Steps down marked documented / inferred / unknown; no public source is not drawn as fact
- Human end: policy holder + human reviewer who can override the AI
- Table first: Nodes_Links_Table.md · Data: America_Data_2026-12-24.md, China_UAE_Data_2026-12-24.md
- Rebuild: python3 build.py · Preview: open index.html locally · Publish only on Mohammed's word
