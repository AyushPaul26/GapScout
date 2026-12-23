# GapScout contribution board

Choose a proposal and check for an existing pull request before starting. Each section can be copied into a GitHub issue.

## 01 · Filter weekdays

**Beginner** · Start in `gapscout.py`.

Add --days Mon,Wed for groups meeting on specific days.

**Acceptance test**

Wed,Mon prints Monday first and omits Tuesday. Reject unknown names.

## 02 · Rank by duration

**Beginner** · Start in `gapscout.py`.

Add --longest N for a short list of options.

**Acceptance test**

Two equal windows keep calendar order. Reject N below one.

## 03 · Show a 12-hour clock

**Beginner** · Start in `gapscout.py`.

Add --am-pm to the text renderer.

**Acceptance test**

00:00 and 12:00 become 12 AM and 12 PM. JSON stays unchanged.

## 04 · Summarize free time

**Beginner** · Start in `gapscout.py`.

Add --summary to show qualifying minutes by day.

**Acceptance test**

The sample gives Monday 90 and Wednesday 0 with default settings.

## 05 · Explain empty results

**Beginner** · Start in `gapscout.py`.

Report the largest available gap when none meet the requested minimum.

**Acceptance test**

A fully blocked week reports zero. A 59-minute opening suggests 59.

## 06 · Read standard input

**Beginner** · Start in `gapscout.py`.

Allow a dash as the filename for piped timetables.

**Acceptance test**

Piping the example yields identical JSON. Malformed input exits with code 2.

## 07 · Add a group roster

**Beginner** · Start in `gapscout.py`.

List people and distinct busy days with --roster to spot missing schedules.

**Acceptance test**

Sam appears once with two days. Repeated entries do not inflate counts.

## 08 · Export CSV

**Intermediate** · Start in `gapscout.py`.

Write spreadsheet-friendly windows with --csv.

**Acceptance test**

Include day,start,end,minutes even when empty. Reject simultaneous JSON.

## 09 · Add walking buffers

**Intermediate** · Start in `gapscout.py`.

Expand each busy interval by a configurable number of minutes on both sides.

**Acceptance test**

A 10-minute buffer shrinks Monday's sample gap to 70 minutes. Clip to day bounds.

## 10 · Select attendees

**Intermediate** · Start in `gapscout.py`.

Allow repeated --person flags for smaller study groups.

**Acceptance test**

Selecting only Sam frees Monday 09:00–10:00. Reject missing names.

## 11 · Handle overnight events

**Intermediate** · Start in `gapscout.py`.

Split intervals crossing midnight into adjacent days when explicitly enabled.

**Acceptance test**

Sun 23:00–01:00 blocks Monday's first hour. Equal times still fail.

## 12 · Align meeting starts

**Intermediate** · Start in `gapscout.py`.

Round the beginning of a free interval up to a chosen minute grid.

**Acceptance test**

10:07 becomes 10:15 on a 15-minute grid. Recheck minimum duration afterward.

## 13 · Generate fixed sessions

**Intermediate** · Start in `gapscout.py`.

Break maximal windows into nonoverlapping sessions of a requested length.

**Acceptance test**

A 130-minute gap yields two 60-minute sessions with no trailing fragment.

## 14 · Audit double bookings

**Intermediate** · Start in `gapscout.py`.

Show overlapping commitments for each individual before planning.

**Acceptance test**

Alex overlapping Sam is fine. Nested Alex events are detected and touching endpoints pass.

## 15 · Customize daily hours

**Intermediate** · Start in `gapscout.py`.

Read a JSON map of day-specific bounds for different opening hours.

**Acceptance test**

A closed Sunday yields no slots. Unspecified days use global bounds.

## 16 · Merge multiple files

**Intermediate** · Start in `gapscout.py`.

Accept separate CSVs from group members without manual concatenation.

**Acceptance test**

Splitting the example by person returns the same windows. Errors identify the bad file.

## 17 · Find quorum meetings

**Advanced** · Start in `gapscout.py`.

Offer windows where at least K people can attend and list each available group.

**Acceptance test**

For three people and K=2, split at attendee changes even if the count stays two.

## 18 · Suggest alternate meeting times

**Advanced** · Start in `gapscout.py`.

Given a desired weekday, start and duration, rank feasible same-day starts by distance.

**Acceptance test**

Clamp to the last feasible start in each gap. Earlier times win ties.

## 19 · Export calendar events

**Advanced** · Start in `gapscout.py`.

Turn selected windows into local-time ICS events for a supplied Monday date.

**Acceptance test**

Verify Sunday lands six days later and 24:00 advances a date. Test month rollover.

## 20 · Plan recurring study pairs

**Advanced** · Start in `gapscout.py`.

Find two different days with a common clock interval of a given length.

**Acceptance test**

Mon 10–12 and Thu 11–13 allow 60 minutes at 11 but reject 61. Return each pair once.
