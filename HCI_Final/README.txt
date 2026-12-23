Takeover! Final Project - Experimental Materials and Data
==========================================================

Folders
  raw_data/      One folder per participant (P01-P06): trial log + questionnaire CSV exported by the
                 Takeover! prototype. all_trials.csv / all_questionnaires.csv = all participants merged.
  screenshots/   Session-report screenshots taken at the end of each session.
  stimuli/       takeover_index.html = the prototype used in the study (open in Chrome or Edge).
  analysis/      load.py -> analyze.py -> figures.py (Python 3, pandas, scipy, matplotlib),
                 results/ (metrics, descriptives, tests, questionnaire counts, stats_report.txt), figures/.

Design: within-subject, 3 takeover-request modalities (visual, auditory, audiovisual), 5-min block each,
practice trials before each block (excluded from analysis), random ISI 2-10 s, complete counterbalancing
(all 6 block orders, one per participant), Raw (unweighted) NASA-TLX after each block, post-experiment
preference questionnaire (Q1-Q6, bilingual).

Trial log columns: participant, order_id, block, block_condition, phase (practice/formal), trial_in_block,
  modality, isi_ms, block_time_ms, type (valid / lapse = RT >= 500 ms / miss = no response in 10 s /
  false_start = press before request or RT < 100 ms), rt_ms, audio_latency_ms (browser-reported), note.

Data notes
  1. P01 and P03 were re-run on 22 Dec 2026 (first sessions had an audio-device difference and an ID-entry
     error); only the re-run sessions are included.
  2. P01 completed 2 practice trials per block instead of 5. P01's auditory block was much slower
     (median RT 511 ms, lapse rate 54%), mainly in its first half. Analyses are reported with all
     6 participants and, as a sensitivity analysis, without P01 (n = 5).
  3. P04: the browser blocked the second download; the questionnaire CSV was re-entered from the
     session-report screenshots (screenshots/P04) and is marked "_reconstructed".
  4. Browser-reported audio output latency was 58 ms for every participant.
