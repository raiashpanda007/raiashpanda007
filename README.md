<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-dark-sm.svg">
  <source media="(max-width: 600px)" srcset="assets/hero-light-sm.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Ashwin Rai, software engineer at Restroworks. I keep ending up one layer lower. A chart of my projects by first commit and distance from the browser: UniBLOGic at app level, Chess Royale at websockets, DevZEN at containers, Rivon in memory, NexusHR back up at app level, then kairo on disk, orbit in the daemon, and Linux syscalls from Go.">
</picture>
</p>

I'm a software engineer at Restroworks in New Delhi. I started with web apps, and every project since has left me curious about whatever it was standing on: the container under the editor, the order book under the price, the log under the queue. The chart is my own rough ranking of how far down each one goes. NexusHR was me coming up for air.

Outside work I write mostly Go.

## What I work with

Each square is somewhere I've actually used it. The colours follow the projects down the page, and come from [my dotfiles](https://github.com/raiashpanda007/my_vim_configurations-).

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/skills-dark-sm.svg">
  <source media="(max-width: 600px)" srcset="assets/skills-light-sm.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/skills-dark.svg">
  <img src="assets/skills-light.svg" width="100%" alt="Skills and where I used them. Go: Rivon, orbit, kairo. TypeScript, Express and React: Restroworks, Rivon, DevZEN, UniBLOGic, Chess Royale. Python and Django REST: Weecom. Chi: Rivon, orbit. gRPC: kairo. WebSockets and Next.js: Rivon, DevZEN, Chess Royale. PostgreSQL: Rivon, DevZEN, UniBLOGic, Chess Royale. MongoDB: Restroworks. Redis: Restroworks, Rivon, DevZEN, Chess Royale. SQS and AWS ECS: Restroworks, UniBLOGic. Docker: everywhere except Weecom and kairo. Kubernetes: DevZEN. AWS S3: Restroworks, DevZEN, UniBLOGic, Chess Royale. AWS Lambda: Restroworks. Write-ahead log: kairo. mDNS and sockets: orbit.">
</picture>
</p>

Also: C++, SQL, Hono, Celery, TimescaleDB, Nginx, Cloudflare, Tailwind and Turborepo, all from Neovim and tmux.

## Where I've been

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/career-dark-sm.svg">
  <source media="(max-width: 600px)" srcset="assets/career-light-sm.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/career-dark.svg">
  <img src="assets/career-light.svg" width="100%" alt="Career timeline. IIIT Bhagalpur, B.Tech in computer science, November 2022 to July 2026. Weecom, backend intern, June to September 2024. Restroworks, software engineer, January 2026 to now.">
</picture>
</p>

At **Restroworks** I built NexusHR, and rebuilt chain-wide inventory exports to run in 25-outlet batches so they stopped running out of memory. At **Weecom** I moved PDFs, email and SMS onto Celery workers that handled over 300 tasks a day. In college I was tech lead at DevC, which builds the college's applications.

## Things I've built

<p align="center">
<a href="https://github.com/raiashpanda007/orbit"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/orbit-dark.svg"><img src="assets/orbit-light.svg" alt="A master finding four workers on a local network. In progress: discovery and pairing work."></picture></a>
<a href="https://github.com/raiashpanda007/Rivon"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/rivon-dark.svg"><img src="assets/rivon-light.svg" alt="An order book with bids and asks. 300K+ orders load-tested, p99 33 ms."></picture></a>
<a href="https://github.com/raiashpanda007/DevZEN"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/devzen-dark.svg"><img src="assets/devzen-light.svg" alt="A browser editor connected to a terminal inside a Kubernetes pod. One pod and one zip per project."></picture></a>
<a href="https://github.com/raiashpanda007/nexushr"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nexushr-dark.svg"><img src="assets/nexushr-light.svg" alt="Résumés scored and sorted into a ranking. About 1,000 candidates ranked in 2026."></picture></a>
<a href="https://github.com/raiashpanda007/UniBLOGic"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/uniblogic-dark.svg"><img src="assets/uniblogic-light.svg" alt="A video going from S3 to SQS to an FFmpeg container, which outputs four sizes."></picture></a>
<a href="https://github.com/raiashpanda007/kairo"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/kairo-dark.svg"><img src="assets/kairo-light.svg" alt="Messages written to a checksummed log on disk before they reach a consumer."></picture></a>
</p>

<details>
<summary>One line on each</summary>

- **orbit** turns spare machines on a home network into one small cloud. Running workloads comes next.
- **Rivon** is a simulated exchange where football clubs trade like stocks, with one goroutine per market.
- **DevZEN** is an IDE in the browser with a real terminal, running in its own Kubernetes pod.
- **NexusHR** covers attendance, payroll, hiring and training. Punching in works offline.
- **UniBLOGic** is a college community platform that starts a container for every uploaded video.
- **kairo** is a message queue with a write-ahead log and a gRPC API.

</details>

## A bug I liked

orbit's discovery worked in Docker and found nothing on my Mac. No error, nothing in the logs.

The mDNS library sends every packet once per network interface, through one shared socket. My Mac has 17 interfaces and only one was really sending, so packets for the rest piled up until every write blocked.

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/packets-dark-sm.svg">
  <source media="(max-width: 600px)" srcset="assets/packets-light-sm.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/packets-dark.svg">
  <img src="assets/packets-light.svg" width="100%" alt="A 9,216-byte send buffer holding 18 stuck packets of 512 bytes each, with the one working interface, en0, blocked behind them.">
</picture>
</p>

It froze at 18 packets every time. When a bug gives you an exact number, work out why it's that number. The full trace is in [grandcat/zeroconf#131](https://github.com/grandcat/zeroconf/issues/131).

## Learning now

Linux from the inside, one small Go program at a time, in [machine-coding](https://github.com/raiashpanda007/machine-coding). Step 8 is going back to orbit so it can run something.

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/track-dark-sm.svg">
  <source media="(max-width: 600px)" srcset="assets/track-light-sm.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/track-dark.svg">
  <img src="assets/track-light.svg" width="100%" alt="Learning plan in order: process, timeouts, pipes, /proc, namespaces, cgroups, container, then back to orbit.">
</picture>
</p>

## Away from the code

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/away-dark-sm.svg">
  <source media="(max-width: 600px)" srcset="assets/away-light-sm.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/away-dark.svg">
  <img src="assets/away-light.svg" width="100%" alt="Chess turned into Chess Royale. Football gave Rivon its market. Black Myth: Wukong is where I practise retrying without backoff.">
</picture>
</p>

Most of this happens in two shifts:

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hours-dark-sm.svg">
  <source media="(max-width: 600px)" srcset="assets/hours-light-sm.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hours-dark.svg">
  <img src="assets/hours-light.svg" width="100%" alt="My public commits by hour of day, Indian time, with the hours between 11pm and 4am highlighted.">
</picture>
</p>

There's usually something playing:

<p>
<a href="https://spotify-github-profile.kittinanx.com/api/view?uid=31z43qxjnnmg2o2rfgrt6fy4jrbu&redirect=true">
<picture>
  <source media="(max-width: 600px)" srcset="https://spotify-github-profile.kittinanx.com/api/view?uid=31z43qxjnnmg2o2rfgrt6fy4jrbu&cover_image=true&theme=compact&background_color=191724&show_offline=false">
  <source media="(prefers-color-scheme: dark)" srcset="https://spotify-github-profile.kittinanx.com/api/view?uid=31z43qxjnnmg2o2rfgrt6fy4jrbu&cover_image=true&theme=spotify-embed&mode=dark&show_offline=false">
  <img src="https://spotify-github-profile.kittinanx.com/api/view?uid=31z43qxjnnmg2o2rfgrt6fy4jrbu&cover_image=true&theme=spotify-embed&mode=light&show_offline=false" alt="What I'm playing on Spotify, or the last thing I played">
</picture>
</a>
</p>

The card opens the track in the Spotify app. In a browser, try [my Spotify profile](https://open.spotify.com/user/31z43qxjnnmg2o2rfgrt6fy4jrbu).

## Say hello

[LinkedIn](https://linkedin.com/in/ashwin-rai-22473a257/) · [X](https://x.com/AshwinRai007) · [raiashwin005@gmail.com](mailto:raiashwin005@gmail.com)
