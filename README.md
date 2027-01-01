<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-dark-sm.svg">
  <source media="(max-width: 600px)" srcset="assets/hero-light-sm.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Ashwin Rai. I keep ending up one layer lower. A chart of my projects by first commit and distance from the browser: UniBLOGic at app level, Chess Royale at websockets, DevZEN at containers, Rivon in memory, NexusHR back up at app level, then kairo on disk, orbit in the daemon, and Linux syscalls from Go.">
</picture>
</p>

I'm a computer science student at IIIT Bhagalpur. I started with web apps, and every project since has left me curious about whatever it was standing on: the container under the editor, the order book under the price, the log under the queue. The chart is my own rough ranking of how far down each one goes. NexusHR was me coming up for air.

Lately I write mostly Go.

## Selected work

### [orbit](https://github.com/raiashpanda007/orbit)

`Go` `mDNS` `Unix sockets` · being built now

Turns the spare machines on a home network into one small cloud. Workers announce themselves over mDNS, a master pairs with them, and the two find each other again if one restarts on a different port. The CLI talks to its local daemon over a Unix socket. It can't run workloads yet. That's why I'm reading about namespaces.

### [Rivon](https://github.com/raiashpanda007/Rivon)

`Go` `Redis Streams` `PostgreSQL` `Next.js`

A simulated exchange where football clubs trade like stocks. Each market is a single goroutine that owns its order book outright. When the engine restarts, it loads the last snapshot and replays the Redis stream from that point, so resting orders survive.

### [DevZEN](https://github.com/raiashpanda007/DevZEN)

`TypeScript` `Kubernetes` `node-pty` `S3`

An IDE in the browser with a real terminal in it. Every project gets its own Kubernetes deployment: an init container pulls the files from S3, then bash runs on a PTY behind a WebSocket. A cleanup job removes any workspace it finds empty twice in a row.

### [NexusHR](https://github.com/raiashpanda007/nexushr)

`React` `Express` `MongoDB` `SQS`

Attendance, payroll, hiring and training in one HR system. Punching in works offline: the punch waits in IndexedDB until a web worker can send it. Résumé screening is a hand-written TF-IDF where embeddings decide whether two words count as the same skill.

### [UniBLOGic](https://github.com/raiashpanda007/UniBLOGic)

`TypeScript` `PostgreSQL` `SQS` `ECS Fargate` `FFmpeg`

A community platform for a college. When someone uploads a video, an event lands on a queue and starts a Fargate container that exists only to transcode that one file into four sizes, then exits.

**Smaller things:** [kairo](https://github.com/raiashpanda007/kairo) is a message queue that writes every message to a checksummed log before handing it to a consumer. [Chess Royale](https://github.com/raiashpanda007/Chess-Royale) runs online chess tournaments, pairing players on similar scores. [My dotfiles](https://github.com/raiashpanda007/my_vim_configurations-) are where this page got its colours.

## A bug I liked

orbit's discovery worked in Docker and found nothing on my Mac. No error, nothing in the logs.

The mDNS library sends each packet once per network interface, all through one shared socket. My Mac has 17 interfaces and only one of them was really sending. Packets for the rest were never freed, so the buffer filled up and every later write blocked.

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

Linux, one small Go program at a time, in [machine-coding](https://github.com/raiashpanda007/machine-coding). The plan is processes, then timeouts, pipes, `/proc`, namespaces and cgroups, then a tiny container runner, and finally back to orbit so it can run something.

Day to day I use Go and TypeScript, PostgreSQL, Redis and MongoDB, Docker and Kubernetes, all from Neovim and tmux.

## Away from the code

Football is how Rivon ended up trading clubs. Chess turned into Chess Royale. Black Myth: Wukong hasn't become a repo yet. It's just where I practise retrying without backoff.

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
