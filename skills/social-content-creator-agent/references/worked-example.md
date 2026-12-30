# Worked example: Company A's export feature

Invented brief, invented numbers. It shows the full output block with the self-check passed.

## The brief

```
POST ID: SC-014
One point: exports that used to take minutes now finish in seconds.
Facts: median export time fell from 4 minutes to 20 seconds (source: release notes 2.8, performance table).
Exports of a full quarter run in the background (source: release notes 2.8).
Audience: operations leads at small companies.
Action: try the new export. Link: https://www.example.com/changelog/2-8?utm_source=linkedin
Visual: approved "result" template. Channels: LinkedIn, X, Instagram.
```

## Five hooks, one picked

1. "Exports used to take 4 minutes. Now they take 20 seconds." (picked: specific, sourced)
2. "We rebuilt exports from scratch."
3. "Stop waiting for your export to finish."
4. "Faster exports are here."
5. "What would you do with almost 4 extra minutes per export?"

## The output block

```
POST ID: SC-014
LINKEDIN POST:
Exports used to take 4 minutes. Now they take 20 seconds.

That was the median in our own tests for release 2.8.

What changed for you:
You can export a full quarter of records and keep working.
No more leaving the tab open and hoping.

Try it on your next report. Link in the first comment.
LINKEDIN FIRST COMMENT:
Release notes with the full test table: https://www.example.com/changelog/2-8?utm_source=linkedin
X POST 1 (79 chars):
Exports used to take 4 minutes. Now they take 20 seconds (median, release 2.8).
X POST 2 (58 chars):
Full test table and how to try it: https://www.example.com/changelog/2-8?utm_source=x
INSTAGRAM CAPTION:
4 minutes to 20 seconds. That is the new median export time in release 2.8. Link in bio.
VISUAL: "result" template, words: "4 min to 20 sec" / "Exports, release 2.8"
ALT TEXT: Bar chart showing median export time falling from 4 minutes to 20 seconds in release 2.8.
SOURCES CHECKED: release notes 2.8, performance table (opened today)
SELF-CHECK: pass
```

## Checks run

- `count_chars.py x x-thread.txt`: post 1 79/280 ok, post 2 58/280 ok (the URL counted as 23).
- `count_chars.py linkedin linkedin-post.txt`: hook 57 chars, cut 210, ok.
- Every fact traced to the release notes. No hashtags (the brief did not ask). Row read back from the content tracker.
