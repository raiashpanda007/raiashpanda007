# Setting up and maintaining this profile

## Install

1. Copy everything in this folder into the root of `raiashpanda007/raiashpanda007`, replacing the old `README.md`. Keep `assets/`, `scripts/` and `.github/` where they are.
2. Commit and push to `main`.
3. Under **Settings → Actions → General → Workflow permissions**, make sure workflows may write to the repo.
4. Open **Actions → commit hours → Run workflow** once to check that it works.

There are no secrets to add. The workflow uses the token GitHub gives every run.

## Spotify

The card comes from [kittinan/spotify-github-profile](https://github.com/kittinan/spotify-github-profile). Your account is already connected, so it works as soon as you push.

It shows the track, artist and artwork, plus progress on desktop. Phones get a narrower version, because the wide card would be cropped. When nothing is playing it shows something you played recently.

- **If it shows an invalid-token error:** sign in again from the "Connect with Spotify" button on that project's page. If your user ID changes, update it everywhere it appears in the README (search for `31z43`).
- **To show "not playing" instead of a recent track:** set `show_offline=true` in all three image URLs.
- **The click-through** redirects to a `spotify:` link, which needs the Spotify app. That's why there is a normal web link under it.
- **What it depends on:** one volunteer's server, which stores a Spotify token for your account. The token can only read what you're playing and recently played, but the project's code does print it to the server's logs. You can revoke it at any time at spotify.com/account/apps. If the server goes down, the image breaks and nothing else on the page does.

### Alternatives considered

| Option | Why not |
|---|---|
| GitHub Actions polling Spotify | Scheduled runs are at least 5 minutes apart and often late, so "now playing" is usually wrong. It also adds constant commits. |
| Your own copy on Vercel | More private, but Spotify now requires Premium for development-mode apps. It's the best next step if the shared server becomes unreliable. |
| Spotify's iframe embed | GitHub strips iframes. |

If you do run your own copy, keep `SPOTIFY_CLIENT_ID`, `SPOTIFY_SECRET_ID` and the Firebase key in the host's environment settings. Never put them in this repo.

## What updates itself

| Part | How it stays current |
|---|---|
| Commit-hours chart | Redrawn every Monday by `.github/workflows/hours.yml` |
| Spotify card | Live, with a short delay from GitHub's image cache |
| Everything else | By hand |

GitHub pauses scheduled workflows in public repos after 60 days without activity. If the chart goes stale, re-enable it from the Actions tab.

## What to update by hand

- **A new project in the hero chart:** add a line to `PROJECTS` in `scripts/draw.py`, move `END` forward if needed, and run `python3 scripts/draw.py`. Update the image's alt text in the README too.
- **orbit:** when it can run workloads, change its text in `TILES`. In `draw.py`, the `building` flag draws the hollow marker.
- **Learning now:** edit `TRACK` in `scripts/draw.py`. Change it when the topic changes. An outdated "currently learning" section is worse than none.
- **A new skill or a new place you used one:** edit `SKILLS` in `scripts/draw.py`, run `python3 scripts/draw.py`, and update the image's alt text.
- **Project tiles:** the name, one-line fact and picture are in `TILES` in `scripts/draw.py`.
- **Job changes:** the intro, "Where I've been", `JOBS` in `scripts/draw.py`, and the role line in `hero()`.

## Files

| File | Purpose |
|---|---|
| `assets/*.svg` | Each graphic in dark and light, most with a phone-size (`-sm`) version |
| `scripts/draw.py` | Draws the everything except the hours chart |
| `scripts/hours.py` | Counts commits and draws the hours chart |
| `scripts/glyphs.json` | JetBrains Mono letter outlines, because web fonts don't load in README images |
| `scripts/JetBrainsMono-OFL.txt` | The font's licence, which has to stay with the outlines |
