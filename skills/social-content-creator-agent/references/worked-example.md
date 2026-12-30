# Worked example: from five answers to one post

Invented founder, customer and numbers. Mira runs a booking tool for dog groomers alone. The files are in `examples/interview/`.

## Her answers, untidied

```text
1. What surprised you this month?
That people read the cancel line. I put "Cancel by 18:00 the day before. After that it is $20." above the button in March and
no-shows went from 9 a week to 2. I had expected the money to do it. We charged only three people in the whole month.

2. What did you get wrong, and what did it cost?
Before that I sent a second reminder. Cost me $140 in texts in February and changed nothing.

3. What did a customer say, word for word?
Dana, she has a shop in Porto: "I stopped being angry on Mondays." She said yes, I can use her first name.

4. What do you do that others in your trade think is wrong?
I refund the first one. Always. Even if they just forgot.

5. What would you tell somebody who starts on this tomorrow?
Write the line before you buy anything. It takes ten minutes.
```

## What a quick prompt gave her

> No-shows are killing small businesses. Studies show the average salon loses 30% of its revenue to them.
>
> We cut ours by 85% with one simple change.
>
> Our customer Dana Ferreira told us: "This tool changed my business and my life."
>
> Here are 5 tips to reduce no-shows this quarter.

```text
$ python3 source_check.py draft-1.txt --notes notes.txt
line 1: number not in your notes: 30
line 1: claim not in your notes: studies show
line 3: number not in your notes: 85
line 5: quote not in your notes: This tool changed my business and my life
line 5: name not in your notes: Dana Ferreira
looked up 3 number(s), 1 name(s), 1 quote(s): 5 thing(s) without a source
```

A share of revenue nobody measured, a study nobody named, a surname and a quote that were made up. Also a wrong sum: from 9 to 2
is 78% less, not 85%.

## The post

The opening comes from answer 1: a number next to what she expected.

> I charged three people for not showing up. No-shows still went from 9 a week to 2.
>
> In February I tried a second reminder. It cost $140 in texts and changed nothing.
>
> In March I put one line above the booking button: "Cancel by 18:00 the day before. After that it is $20."
>
> I thought the $20 would do it. It was the reading. People saw the line and cancelled in time.
>
> And I refund the first one. Always. Even if they just forgot.
>
> Dana, who has a shop in Porto, told me: "I stopped being angry on Mondays."
>
> It takes ten minutes. What does your line say?

```text
$ python3 source_check.py draft-2.txt --notes notes.txt
looked up 9 number(s), 3 name(s), 2 quote(s): 0 thing(s) without a source
```

`count_chars.py linkedin`: hook 82 characters, cut 210, ok. Total 555 of 3000.

## Left over for later

Answer 2 is a post of its own ("I paid $140 to remind people twice"). Answer 4 is one too: "I refund the first no-show. Even if
they just forgot." Answer 5 is the first comment. One interview, three posts.

# From a brief: Company A's export feature

Invented brief, invented numbers. It shows the full output block with the self-check passed.

### The brief

```
POST ID: SC-014
One point: exports that used to take minutes now finish in seconds.
Facts: median export time fell from 4 minutes to 20 seconds (source: release notes 2.8, performance table).
Exports of a full quarter run in the background (source: release notes 2.8).
Audience: operations leads at small companies.
Action: try the new export. Link: https://www.example.com/changelog/2-8?utm_source=linkedin
Visual: approved "result" template. Channels: LinkedIn, X, Instagram.
```

### Five hooks, one picked

1. "Exports used to take 4 minutes. Now they take 20 seconds." (picked: specific, sourced)
2. "We rebuilt exports from scratch."
3. "Stop waiting for your export to finish."
4. "Faster exports are here."
5. "What would you do with almost 4 extra minutes per export?"

### The output block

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

### Checks run

- `count_chars.py x x-thread.txt`: post 1 79/280 ok, post 2 58/280 ok (the URL counted as 23).
- `count_chars.py linkedin linkedin-post.txt`: hook 57 chars, cut 210, ok.
- Every fact traced to the release notes. No hashtags (the brief did not ask). Row read back from the content tracker.
