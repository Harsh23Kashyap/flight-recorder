# Flight Recorder design contract

The approved portfolio brief calls for distinctive, expressive research applications with actual measurements, finite explanatory motion and concise visible copy. No further owner questions are needed.

## Direction

An execution recorder desk: warm paper, carbon text, burnt-orange selection, a vertical event tape with sequence ticks and an inspection head that advances through a saved trace. A request and its receipt occupy separate tracks, with a final state and claim below them. The visual identity comes from these linked objects, not aviation stock art, gauges or decorative cockpit chrome.

Alternatives considered: a dark operations console would resemble several existing portfolio sites; an editorial report would conceal the application. The selected paper-and-carbon desk keeps the data legible while making the event tape the signature object.

Plain HTML/CSS/JavaScript, authored SVG and self-hosted Epilogue with Azeret Mono for sequence numbers/hashes. No runtime component dependency. Existing owned source/edit utilities provide readable source, optional editing, font scaling, theme and responsive preview. They stay outside research data.

## Tokens

Spacing: 4, 8, 16, 24, 32, 48, 64px. Controls at least 44px high; toolbar utilities may use 36px. Rounded controls 8px, main desk 16px; event rows separated by rules rather than nested cards. Body18/1.65, label16/1.4, mono14/1.5, heading32/1.2, display64/1.05 (mobile44), weights400/500/600. All sizes scale with --font-scale; enlarged text collapses the desk before it can overflow.

Light background #f5f2e9, surface #fffdf7, ink #29271f, secondary #615c50, accent #a13e19, accent text #fffdf7, border #827b6c. Dark background #211f1a, surface #2d2922, ink #f6f0e2, secondary #c5bba7, accent #efb28e, accent text #211f1a, border #a19785. Focus uses the accent with a 3px outline and 4px offset. Accent appears on the current task, event cursor and primary playback action. Outcome text remains explicit; color never carries the result alone.

## Page and states

Opening: “Did it actually happen?” with a drawn request/receipt/state relationship and two actions: Inspect an execution / Read the result. Initial visual is an explanation, labelled as such. The desk uses saved actual traces, four task buttons, eight execution schedules, four evidence conditions and three structured claims. No live service or model runs in the browser.

Playback is finite, user-started, pausable/resumable, with direct event steps. Selecting any factor stops playback and resets the tape. Reduced motion disables automatic playback while keeping direct steps. Visibility changes pause it. Changing controls announces one concise result; the full tape is not a live region. No endless loops or scroll-blocking effects.

Loading reserves the desk; error “The saved executions could not load” with Retry. All 384 factor combinations exist; missing keys show an explicit unavailable state. Empty lists are not silently replaced with invented data. Long hashes wrap, rawJSON and result tables scroll inside labelled focusable regions. Details expose limitations and provenance on demand. No decorative charts: one judgment composition, one task/schedule state matrix and request/state comparison use actual saved rows.

Native QA must cover all factor values, Pause/Resume/direct step, missing evidence, loaded/error/retry, theme/large type/source/edit, phone/tablet/desktop geometry, keyboard skip and whole-document axe. Physical device, spoken reader, OS settings, every editor menu and official hosted performance need their own evidence. Public website/repo are not claimed before exact delivery proof.
