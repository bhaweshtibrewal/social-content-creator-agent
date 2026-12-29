# Platform formats

Platforms change their limits. Confirm against the platform's help pages when in doubt.

## LinkedIn

- The first two or three lines show before "see more". The hook and the point must fit there.
- Up to about 3,000 characters. Most good posts are 600 to 1,300.
- Short lines with white space. No walls of text.
- A link in the body may get less reach. If the brief says so, put the link in the first comment.
- First comment: the link plus one line of context.
- Native articles: a title, a cover image, short sections with subheads and a link back to the original at the top.

## X

- 280 characters per post on a standard account. Count every character, links count as 23.
- The first post must stand alone. Many readers see only it.
- Threads: number them only if more than three posts. Each post makes one step.
- The last post carries the link and the call to action.

## Instagram

- Up to 2,200 characters, but only the first line or two show. Lead with the point.
- Links in captions do not click. Say "link in bio" or use a link sticker in stories.
- The image carries the idea. The caption adds context.
- Portrait 1080 x 1350 for feed posts. Keep words inside the centre 3:4 crop for the grid.

## LinkedIn document carousels

- Uploaded as a PDF. Each page is a slide. Square (1080 x 1080) or portrait (1080 x 1350).
- Use `carousel-template.md` for the slide plan. The post text above it still needs its own hook.

## Threads

- Up to 500 characters per post. Links click. A short hook works best because only the first lines show in feeds.
- Rewrite from the X version. Do not paste: the tone is looser and replies matter more than reposts.

## Bluesky

- 300 characters per post (graphemes). Links click and show a card.
- Alt text on images is expected by readers. Always add it.

## YouTube Shorts and TikTok captions

- The video carries the point. The caption names it in the first line and adds one line of context.
- On-screen text: one short line per beat, inside the safe area away from the right-side buttons and bottom caption.
- Spoken captions (subtitles) on every video. Many people watch muted.
- Shorts: title under 100 characters. TikTok: keep the caption short even though limits are long.

## Reddit

- Many subreddits ban generated text and self-promotion. Read each subreddit's rules first.
- Do not draft a ready-to-post Reddit post. Write a fact sheet (the point, sourced facts, the link) for a person to
  write in their own words, the way the go-to-market strategist's fact-sheet rule says.
- Never post from a company account into a community that asks for people only.

## Accessibility (every platform)

- Every image gets alt text: what it shows plus the point it makes, under about 125 characters for short text.
- Hashtags in CamelCase (`#OpenSource`, not `#opensource`) so screen readers say them as words.
- No text-only image without a caption that carries the same point. A screen reader cannot read words in a picture.
- Avoid emoji as bullet points and never put several in a row in the hook.

## Reshare captions

- Written for a person, in their voice, adding their own angle in one to three lines.
- Never claims the person built something they did not.
- Never copies the company post.

## Counting characters

```bash
python3 -I scripts/count_chars.py x x-thread.txt            # posts split by a line with only ---
python3 -I scripts/count_chars.py linkedin linkedin-post.txt  # hook before the first blank line vs the see-more cut
```

X counts every URL as 23 and wide characters (emoji, most non-Latin scripts) as 2. The LinkedIn see-more cut varies
by device. The script uses 210 characters by default. Change it with `--cut`.
