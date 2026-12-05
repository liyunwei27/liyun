# Takeover! A Driving-Themed Multimodal PVT

## How to run
1. Open `index.html` in Chrome or Edge (double-click; no installation or internet needed).
2. Turn on speakers or headphones (audio takeover requests).
3. Enter a Participant ID, keep Duration = 180 s, Modality = Mixed, delay = 1000–3000 ms.
4. Click **Start driving**. Press **Space** (or tap anywhere) as soon as a takeover request appears.
5. After 3 minutes the **Trip report** shows the 7 PVT metrics; click **Download trial log (CSV)** to save raw data.

## PVT mechanics
| Requirement | Implementation |
|---|---|
| Random ISI | Uniform random delay, 1000–3000 ms (configurable) |
| Precise RT | Stimulus is shown inside `requestAnimationFrame`; onset = `performance.now()` in that frame; response = `event.timeStamp` of the key/pointer event (same high-resolution clock) |
| False starts | Press before the request, or RT < 100 ms |
| Lapses | RT ≥ 500 ms; no response within 10 s = timeout (also a lapse) |
| Session | ≥ 180 s; the trial in progress finishes before the report |
| Summary | 1/RT, 1/RT500, 1/RT variability (P90–P10), Fastest 10%, Slowest 10%, Lapses (√x+√(x+1)), False RT (%) |

## Novel HCI mechanics
- Takeover requests in three modalities (visual / audio / audio+visual), balanced in shuffled blocks of 3.
- Driving context: autopilot status, safety score, streak, lane departure after a lapse.
- Per-modality results and an RT-over-time chart; break recommendation when lapses or false starts rise.

## Known limitations
- Display refresh adds up to ~16 ms (60 Hz) between the frame timestamp and the pixels appearing.
- Browser audio output latency varies by device (typically 10–50 ms); audio RTs may be slightly inflated.
- Game feedback (score, drift) appears only after a response, so it never overlaps the stimulus.

## Files
- `index.html`: the complete prototype (HTML + CSS + JavaScript, no dependencies)
- `pvt_analysis.py`: Task 1 analysis script for the PsyToolkit `pvtb` data file
