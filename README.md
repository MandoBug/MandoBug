<p><img src="assets/banner.svg" alt="Armando Tamayo. Just a kid trying to make it. A ladybug climbs a vine that grows with my LeetCode progress." width="100%"></p>

<p align="right"><sub>One leaf for every 50 <a href="https://lcdashboard.live">LeetCode problems</a> I've solved</sub></p>

<p>
<a href="https://www.linkedin.com/in/armando-tamayo-518519335/"><img src="assets/link-linkedin.svg" alt="LinkedIn" height="36"></a>
<a href="mailto:mandoschool1@gmail.com"><img src="assets/link-email.svg" alt="Email" height="36"></a>
<a href="https://homelab.taila5a760.ts.net:8443"><img src="assets/link-dashboard.svg" alt="Live dashboard" height="36"></a>
</p>

Hi, I'm Armando! I'm a senior at UC Santa Cruz studying Computer Engineering and Applied Math, and I graduate in June 2027. I work on data and AI agents at G-P, and I run my own projects on a mini PC at home.

The ladybug is MandoBug, which is me haha. It'll show you around.

**Right now**

- Building AI agents and LLM pipelines at **G-P (Globalization Partners)**
- Building a real-time power grid monitor at the **RREES Lab**
- Just finished [Narrative Radar](https://github.com/MandoBug/narrative-radar)
- Figuring out what to build next. It'll probably have something to do with Rocket League, Minecraft or chess

<br>

## Projects

### [Narrative Radar](https://github.com/MandoBug/narrative-radar)

Reads every public Bluesky post and shows when people suddenly start talking about a brand or public figure. It flagged SpaceX's Starship catch within about **5 minutes**.

<p><a href="https://homelab.taila5a760.ts.net:8443"><img src="assets/narrative-radar.gif" alt="Narrative Radar demo" width="100%"></a></p>

**How it works.** Every dot is a post. Only the red ones mention a name I track.

<p><img src="assets/pipeline.svg" alt="How Narrative Radar works, from Bluesky to Grafana" width="100%"></p>

- **95% of posts** go through in under 2 seconds in normal traffic, about 45 posts a second
- It counts people, not posts, so one loud account can't fake a trend
- Merging a pull request deploys it, through GitHub Actions and Argo CD

`Python` `Redpanda (Kafka)` `PostgreSQL` `Kubernetes` `Argo CD` `GitHub Actions` `Prometheus` `dbt` `Grafana`

[Live dashboard](https://homelab.taila5a760.ts.net:8443) · [Code](https://github.com/MandoBug/narrative-radar)

<br>

<table>
<tr>
<td width="50%" valign="top">

### [Jadybaby Nails](https://jadybabynails.com)

<a href="https://jadybabynails.com"><img src="assets/nail-site-demo.gif" alt="Jadybaby Nails demo" width="100%"></a>

A booking and payments app that a real nail artist runs her business on. **50+ clients**, **60+ bookings** and **$1K+ in deposits** through Stripe, all synced to her Google Calendar.

`FastAPI` `React` `TypeScript` `PostgreSQL` `Stripe`

[Live site](https://jadybabynails.com) · Private repo

</td>
<td width="50%" valign="top">

### [LC Tracker](https://lcdashboard.live)

<a href="https://lcdashboard.live"><img src="assets/lc-tracker.gif" alt="LC Tracker demo" width="100%"></a>

My LeetCode dashboard. I use it every day. It scores 27 topics and picks what I should study next, which helped me go from 60 to **400+ solved**. It also grows the vine up top.

`Python` `FastAPI` `PostgreSQL` `Redis` `React`

[Live site](https://lcdashboard.live) · [Code](https://github.com/MandoBug/leetcode-tracker)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [Pesticides and COPD](https://ai4allenvironmentalepidemiology.streamlit.app/)

<a href="https://ai4allenvironmentalepidemiology.streamlit.app/"><img src="assets/env_gif.gif" alt="Environmental epidemiology demo" width="100%"></a>

Looks at how 20+ years of pesticide use lines up with COPD hospitalizations, with 1,000+ features built from millions of records. Won the **AI 4 Good Award** out of 200+ teams.

`Python` `Pandas` `Scikit-learn` `XGBoost`

[Live app](https://ai4allenvironmentalepidemiology.streamlit.app/)

</td>
<td width="50%" valign="top">

### [Compliance Q&A](https://github.com/MandoBug/gp-rag-demo)

<a href="https://github.com/MandoBug/gp-rag-demo"><img src="assets/gp-rag-demo.gif" alt="Compliance Q&A demo" width="100%"></a>

Answers labor law questions from 11 documents and shows its sources. If the documents don't cover it, it says "I don't know." I built it for my G-P interview, and it helped me get the offer.

`Python` `ChromaDB` `OpenAI` `Streamlit`

[Code](https://github.com/MandoBug/gp-rag-demo)

</td>
</tr>
</table>

<details>
<summary><b>More projects</b></summary>

<br>

<table>
<tr>
<td width="50%" valign="top">

### [InterviewPal](https://interview-pal-omega.vercel.app)

<a href="https://interview-pal-omega.vercel.app"><img src="assets/interviewpal-demo.gif" alt="InterviewPal demo" width="100%"></a>

A mock interview app that asks questions for your role, records you, and gives feedback. I was Product Owner for a team of 5.

`Next.js` `FastAPI` `PostgreSQL` `Claude API`

[Code](https://github.com/MandoBug/InterviewPal)

</td>
<td width="50%" valign="top">

### [Digital Scrapbook](https://www.mandoxjadyn.love/)

<a href="https://www.mandoxjadyn.love/"><img src="assets/scrap_gif.gif" alt="Scrapbook demo" width="100%"></a>

750+ photos and videos on a zig-zag timeline, served from my home server and backed up every night.

`React` `TypeScript` `Caddy` `Tailscale`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [Automated Beats](https://automated-beats.vercel.app/)

<a href="https://automated-beats.vercel.app/"><img src="assets/beats_gif.gif" alt="Automated Beats demo" width="100%"></a>

A beat maker in the browser. Stack loops, then export a 60 second track.

`React` `TypeScript` `Vite` `Tailwind`

</td>
<td width="50%" valign="top">

### [Binary Star System](https://github.com/MandoBug/BinaryStar)

<a href="https://github.com/MandoBug/BinaryStar"><img src="assets/binary-star-demo.gif" alt="Binary star demo" width="100%"></a>

Two stars orbiting each other in real time, with trails and a nebula drawn on the GPU.

`Python` `Taichi` `NumPy`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### HTTP Server

An HTTP/1.1 server with a thread pool. Handles 10K+ concurrent requests with sub-millisecond responses.

`C` `POSIX Threads` `Sockets`

</td>
<td width="50%" valign="top">

### Raspberry Pi Ad Blocker

Blocks ads and trackers for every device on my home network using Pi-hole.

`Linux` `DNS` `Bash`

</td>
</tr>
</table>

</details>

<br>

## Work

<p><img src="assets/work.svg" alt="MandoBug's day at work. He delivers a support ticket to the right mailbox at G-P, catches a power outage at the RREES Lab, and teaches two small ladybugs a sine wave." width="100%"></p>

**G-P (Globalization Partners)** · June 2026 to now

I started as a Data Platform Product Intern and moved to Data & Analytics Engineering in November.

- Built an AI agent on Databricks Genie that got 16 of 17 test questions right. The dashboard's built-in assistant got 8
- Built an LLM pipeline that matches support tickets to the right employee. It took us from 79.5% matched to 93.0%, across 37.6K tickets
- Built a FastAPI and React app for data access requests. Approvals took over a week and now take minutes
- Made an integration health dashboard that helped drive $4M in upsells
- Took 2nd out of 200+ teams at the company hackathon with an agent that fixes payroll errors

**RREES Lab, UC Santa Cruz** · September 2026 to now

Data & Software Engineering Intern under Prof. Patrick Mantey. I stream sensor data from Raspberry Pis in the field and catch voltage problems in real time.

**Tutoring, UC Santa Cruz** · 2026

I've tutored 200+ students in Signals & Systems and Data Structures & Algorithms, and they've averaged an A.

I also did the 20-week Databricks Fellowship, where my team built the pesticide project above, and I've worked in the campus computer labs since 2023.

<br>

## Skills

<table>
<tr>
<td><b>Languages</b></td>
<td><img src="assets/skills/python.svg" alt="Python" height="28"> <img src="assets/skills/sql.svg" alt="SQL" height="28"> <img src="assets/skills/typescript.svg" alt="TypeScript" height="28"> <img src="assets/skills/c.svg" alt="C" height="28"> <img src="assets/skills/cpp.svg" alt="C++" height="28"> <img src="assets/skills/java.svg" alt="Java" height="28"> <img src="assets/skills/matlab.svg" alt="MATLAB" height="28"> <img src="assets/skills/verilog.svg" alt="Verilog" height="28"></td>
</tr>
<tr>
<td><b>Data</b></td>
<td><img src="assets/skills/databricks.svg" alt="Databricks" height="28"> <img src="assets/skills/spark.svg" alt="Spark" height="28"> <img src="assets/skills/snowflake.svg" alt="Snowflake" height="28"> <img src="assets/skills/dbt.svg" alt="dbt" height="28"> <img src="assets/skills/postgresql.svg" alt="PostgreSQL" height="28"> <img src="assets/skills/redis.svg" alt="Redis" height="28"> <img src="assets/skills/redpanda.svg" alt="Redpanda / Kafka" height="28"></td>
</tr>
<tr>
<td><b>Infra</b></td>
<td><img src="assets/skills/docker.svg" alt="Docker" height="28"> <img src="assets/skills/kubernetes.svg" alt="Kubernetes" height="28"> <img src="assets/skills/argo-cd.svg" alt="Argo CD" height="28"> <img src="assets/skills/github-actions.svg" alt="GitHub Actions" height="28"> <img src="assets/skills/prometheus.svg" alt="Prometheus" height="28"> <img src="assets/skills/grafana.svg" alt="Grafana" height="28"> <img src="assets/skills/aws.svg" alt="AWS" height="28"> <img src="assets/skills/linux.svg" alt="Linux" height="28"></td>
</tr>
<tr>
<td><b>Apps</b></td>
<td><img src="assets/skills/fastapi.svg" alt="FastAPI" height="28"> <img src="assets/skills/react.svg" alt="React" height="28"> <img src="assets/skills/nextjs.svg" alt="Next.js" height="28"> <img src="assets/skills/stripe.svg" alt="Stripe" height="28"></td>
</tr>
<tr>
<td><b>AI and ML</b></td>
<td><img src="assets/skills/claude-api.svg" alt="Claude API" height="28"> <img src="assets/skills/openai-api.svg" alt="OpenAI API" height="28"> <img src="assets/skills/chromadb.svg" alt="ChromaDB" height="28"> <img src="assets/skills/scikit-learn.svg" alt="scikit-learn" height="28"> <img src="assets/skills/xgboost.svg" alt="XGBoost" height="28"> <img src="assets/skills/pandas.svg" alt="Pandas" height="28"></td>
</tr>
</table>

<br>

## A little about me

<img src="assets/first-gen.svg" alt="MandoBug climbs a staircase of books and a graduation cap lands on his head." width="44%" align="left">

### First in my family to go to college

I grew up in Fresno, and nobody in my family had gone to college before me. That meant figuring a lot of it out as I went, and learning to ask for help early.

I've supported myself through UC Santa Cruz by working several jobs at the same time. I still have a 3.99 in Computer Engineering and a 4.00 in Applied Math, this is my 4th year on the Dean's List, and I got into Tau Beta Pi. I graduate in June.

<br clear="both">
<br>

<img src="assets/wrestling.svg" alt="MandoBug wrestles a bigger beetle with a bandaged knee and pins it with one second left on the clock, up 12 to 3." width="44%" align="right">

### Wrestling

I was team captain for three years in high school. In my earlier seasons I kept falling short of the state tournament because of injuries, and by senior year I wasn't going to let that happen again. Then I tore my ACL, MCL and LCL.

I kept wrestling anyway. I had to relearn my stance and change how I wrestled so I could work around my knee. I qualified for State that season and finished top 32 in California. I also won the Vince Wesson Scholar Athlete award.

<br clear="both">
<br>

<img src="assets/rocket-league.svg" alt="MandoBug boosts off the ground and hits a big ball out of the air while cherry blossoms fall." width="44%" align="left">

### Rocket League

I've been playing since I was young, and it's something I got really good at. I'm SSL, which is the highest rank in the game. When I have free time I'm usually on this or Minecraft.

Games were, and still are, a good outlet for me. They help me take my mind off the stressful things life has to offer sometimes.

<br clear="both">

<br>

## One last thing

**File a bug and get a seat in the crowd.** Pick a color, hit Create, and a ladybug with your name shows up in a few minutes. Fun fact: ladybugs can be any of these colors in real life.

[Red](https://github.com/MandoBug/MandoBug/issues/new?title=bug%3A%20red&body=You%20don%27t%20have%20to%20write%20anything.%20Just%20hit%20Create%20and%20MandoBug%20will%20save%20you%20a%20seat.) · [Orange](https://github.com/MandoBug/MandoBug/issues/new?title=bug%3A%20orange&body=You%20don%27t%20have%20to%20write%20anything.%20Just%20hit%20Create%20and%20MandoBug%20will%20save%20you%20a%20seat.) · [Yellow](https://github.com/MandoBug/MandoBug/issues/new?title=bug%3A%20yellow&body=You%20don%27t%20have%20to%20write%20anything.%20Just%20hit%20Create%20and%20MandoBug%20will%20save%20you%20a%20seat.) · [Pink](https://github.com/MandoBug/MandoBug/issues/new?title=bug%3A%20pink&body=You%20don%27t%20have%20to%20write%20anything.%20Just%20hit%20Create%20and%20MandoBug%20will%20save%20you%20a%20seat.)

<p><a href="https://github.com/MandoBug/MandoBug/issues/new?title=bug%3A%20red&body=You%20don%27t%20have%20to%20write%20anything.%20Just%20hit%20Create%20and%20MandoBug%20will%20save%20you%20a%20seat."><img src="assets/bye.svg" alt="Thanks for stopping by. MandoBug pushes a ball into the goal while visitors cheer." width="100%"></a></p>
