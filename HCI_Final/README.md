Takeover! Final Project - Experimental Materials and Data
==========================================================

Folders
  raw_data/      One folder per participant (P01-P06): trial log + questionnaire CSV exported by the
                 Takeover! prototype. all_trials.csv / all_questionnaires.csv = all participants merged.
  Screenshots of System/   Session-report screenshots taken at the end of each session.
  Experimental stimuli/       Demo.html = the prototype used in the study (open in Chrome or Edge).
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
  1. All participants completed 5 practice TORs per block
  2. Audio latency: The browser reported 58 ms audio output latency for every participant, so the setup was identical.
