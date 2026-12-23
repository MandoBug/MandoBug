<p><img src="assets/banner.svg" alt="Armando Tamayo. Just a kid trying to make it. A ladybug climbs a chart of my LeetCode progress." width="100%"></p>

<p align="right"><sub>MandoBug climbs my real <a href="https://lcdashboard.live">LeetCode progress</a></sub></p>

<p>
<a href="https://www.linkedin.com/in/armando-tamayo-518519335/"><img src="https://img.shields.io/badge/LinkedIn-111c3a?style=for-the-badge" alt="LinkedIn"></a>
<a href="mailto:mandoschool1@gmail.com"><img src="https://img.shields.io/badge/Email-111c3a?style=for-the-badge&logo=gmail&logoColor=ffc53d" alt="Email"></a>
<a href="https://homelab.taila5a760.ts.net:8443"><img src="https://img.shields.io/badge/Live%20dashboard-ffc53d?style=for-the-badge&logo=grafana&logoColor=111c3a" alt="Live dashboard"></a>
</p>

Hi, I'm Armando! 👋 I'm a senior at UC Santa Cruz studying Computer Engineering and Applied Math, and I graduate in June 2027. I work on data and AI agents at G-P, and I run my own projects on a mini PC at home.

**Right now**

- 💼 Data & Analytics Engineering Intern at **G-P (Globalization Partners)**, building AI agents and LLM pipelines in Python and Databricks
- ⚡ Data & Software Engineering Intern at the **RREES Lab**, building a real-time power grid monitor
- 🛰️ Just finished [Narrative Radar](https://github.com/MandoBug/narrative-radar)
- ♟️ Picking something fun to build next. It's between a chess coach and a Rocket League replay analyzer

<br>

## Projects

### 🛰️ [Narrative Radar](https://github.com/MandoBug/narrative-radar)

Reads every public Bluesky post and shows when people suddenly start talking about a brand or public figure. It flagged SpaceX's Starship catch within about **5 minutes**.

<p><a href="https://homelab.taila5a760.ts.net:8443"><img src="assets/narrative-radar.gif" alt="Narrative Radar demo" width="100%"></a></p>

**How it works.** Every dot is a post. Only the gold ones mention a name I track.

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

### 💅 [Jadybaby Nails](https://jadybabynails.com)

<a href="https://jadybabynails.com"><img src="assets/nail-site-demo.gif" alt="Jadybaby Nails demo" width="100%"></a>

A booking and payments app that a real nail artist runs her business on. **50+ clients**, **60+ bookings** and **$1K+ in deposits** through Stripe, all synced to her Google Calendar.

`FastAPI` `React` `TypeScript` `PostgreSQL` `Stripe`

[Live site](https://jadybabynails.com) · Private repo

</td>
<td width="50%" valign="top">

### 📊 [LC Tracker](https://lcdashboard.live)

<a href="https://lcdashboard.live"><img src="assets/lc-tracker.gif" alt="LC Tracker demo" width="100%"></a>

My LeetCode dashboard. I use it every day. It scores 27 topics and picks what I should study next, which helped me go from 60 to **400+ solved**. It also draws the ladybug up top.

`Python` `FastAPI` `PostgreSQL` `Redis` `React`

[Live site](https://lcdashboard.live) · [Code](https://github.com/MandoBug/leetcode-tracker)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🌿 [Pesticides and COPD](https://ai4allenvironmentalepidemiology.streamlit.app/)

<a href="https://ai4allenvironmentalepidemiology.streamlit.app/"><img src="assets/env_gif.gif" alt="Environmental epidemiology demo" width="100%"></a>

Looks at how 20+ years of pesticide use lines up with COPD hospitalizations, with 1,000+ features built from millions of records. Won the **AI 4 Good Award** out of 200+ teams.

`Python` `Pandas` `Scikit-learn` `XGBoost`

[Live app](https://ai4allenvironmentalepidemiology.streamlit.app/)

</td>
<td width="50%" valign="top">

### ⚖️ [Compliance Q&A](https://github.com/MandoBug/gp-rag-demo)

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

### 🎤 [InterviewPal](https://interview-pal-omega.vercel.app)

<a href="https://interview-pal-omega.vercel.app"><img src="assets/interviewpal-demo.gif" alt="InterviewPal demo" width="100%"></a>

A mock interview app that asks questions for your role, records you, and gives feedback. I was Product Owner for a team of 5.

`Next.js` `FastAPI` `PostgreSQL` `Claude API`

[Code](https://github.com/MandoBug/InterviewPal)

</td>
<td width="50%" valign="top">

### 📸 [Digital Scrapbook](https://www.mandoxjadyn.love/)

<a href="https://www.mandoxjadyn.love/"><img src="assets/scrap_gif.gif" alt="Scrapbook demo" width="100%"></a>

750+ photos and videos on a zig-zag timeline, served from my home server and backed up every night.

`React` `TypeScript` `Caddy` `Tailscale`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🎵 [Automated Beats](https://automated-beats.vercel.app/)

<a href="https://automated-beats.vercel.app/"><img src="assets/beats_gif.gif" alt="Automated Beats demo" width="100%"></a>

A beat maker in the browser. Stack loops, then export a 60 second track.

`React` `TypeScript` `Vite` `Tailwind`

</td>
<td width="50%" valign="top">

### 🌟 [Binary Star System](https://github.com/MandoBug/BinaryStar)

<a href="https://github.com/MandoBug/BinaryStar"><img src="assets/binary-star-demo.gif" alt="Binary star demo" width="100%"></a>

Two stars orbiting each other in real time, with trails and a nebula drawn on the GPU.

`Python` `Taichi` `NumPy`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### ⚙️ HTTP Server

An HTTP/1.1 server with a thread pool. Handles 10K+ concurrent requests with sub-millisecond responses.

`C` `POSIX Threads` `Sockets`

</td>
<td width="50%" valign="top">

### 📡 Raspberry Pi Ad Blocker

Blocks ads and trackers for every device on my home network using Pi-hole.

`Linux` `DNS` `Bash`

</td>
</tr>
</table>

</details>

<br>

## Home lab

A $160 HP mini PC running Ubuntu Server. It hosts Narrative Radar on Kubernetes (k3s) and the media for my scrapbook site. I reach it from anywhere through Tailscale, and it comes back on its own after a power cut.

<br>

## Experience

**G-P (Globalization Partners)** · Remote

*Data & Analytics Engineering Intern, Nov 2026 to present*
- Built an AI agent on Databricks Genie with **twice the accuracy** of the dashboard's built-in assistant, 16 of 17 against 8 of 17
- Wrote an eval suite that tests it on 23 questions, 10 held out from tuning. It passes all 23
- Built an LLM pipeline in Python and SQL that raised ticket matching from **79.5% to 93.0%** on **37.6K tickets**, checked against an answer key at 98.6% accuracy

*Data Platform Product Intern, June to Nov 2026*
- Cut data access approvals from **over a week to minutes** with an audited FastAPI and React app
- Built an AI agent that fixes flagged payroll errors and placed **2nd of 200+ teams** at the company hackathon
- Helped drive **$4M in upsells** with a dashboard that scores integration health

**RREES Lab, UC Santa Cruz** · *Data & Software Engineering Intern, Sept 2026 to present*
- Streaming sensor data from Raspberry Pi field nodes and detecting voltage problems in real time. Advised by Prof. Patrick Mantey

**Databricks Fellowship** · *Data Engineering Fellow, Aug 2025 to March 2026*
- 20-week program in Python, machine learning and data pipelines, ending in the award-winning project above

<details>
<summary><b>Earlier and campus roles</b></summary>

<br>

**Baskin Engineering Tutor, UC Santa Cruz** · *Feb 2026 to present*
- Coached 200+ students in Signals & Systems and Data Structures & Algorithms to an A average

**ITS Learning Technologies Consultant, UC Santa Cruz** · *Sept 2023 to present*
- Support 1,000+ students, faculty and staff across campus labs

**Founder, Student Barber Booking Platform** · *2022 to present*
- Built the booking site with text and email confirmations, which cut no-shows by 30% across 200+ appointments a year

</details>

<br>

## Skills

**Languages**<br>
![Python](https://img.shields.io/badge/Python-111c3a?style=flat-square&logo=python&logoColor=ffc53d)
![SQL](https://img.shields.io/badge/SQL-111c3a?style=flat-square)
![TypeScript](https://img.shields.io/badge/TypeScript-111c3a?style=flat-square&logo=typescript&logoColor=ffc53d)
![C](https://img.shields.io/badge/C-111c3a?style=flat-square&logo=c&logoColor=ffc53d)
![C++](https://img.shields.io/badge/C%2B%2B-111c3a?style=flat-square&logo=cplusplus&logoColor=ffc53d)
![Java](https://img.shields.io/badge/Java-111c3a?style=flat-square&logo=openjdk&logoColor=ffc53d)
![MATLAB](https://img.shields.io/badge/MATLAB-111c3a?style=flat-square)
![Verilog](https://img.shields.io/badge/Verilog-111c3a?style=flat-square)

**Data**<br>
![Databricks](https://img.shields.io/badge/Databricks-111c3a?style=flat-square&logo=databricks&logoColor=ffc53d)
![Spark](https://img.shields.io/badge/Spark-111c3a?style=flat-square&logo=apachespark&logoColor=ffc53d)
![Snowflake](https://img.shields.io/badge/Snowflake-111c3a?style=flat-square&logo=snowflake&logoColor=ffc53d)
![dbt](https://img.shields.io/badge/dbt-111c3a?style=flat-square)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-111c3a?style=flat-square&logo=postgresql&logoColor=ffc53d)
![Redis](https://img.shields.io/badge/Redis-111c3a?style=flat-square&logo=redis&logoColor=ffc53d)
![Redpanda / Kafka](https://img.shields.io/badge/Redpanda%20/%20Kafka-111c3a?style=flat-square&logo=apachekafka&logoColor=ffc53d)

**Infra**<br>
![Docker](https://img.shields.io/badge/Docker-111c3a?style=flat-square&logo=docker&logoColor=ffc53d)
![Kubernetes](https://img.shields.io/badge/Kubernetes-111c3a?style=flat-square&logo=kubernetes&logoColor=ffc53d)
![Argo CD](https://img.shields.io/badge/Argo%20CD-111c3a?style=flat-square&logo=argo&logoColor=ffc53d)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-111c3a?style=flat-square&logo=githubactions&logoColor=ffc53d)
![Prometheus](https://img.shields.io/badge/Prometheus-111c3a?style=flat-square&logo=prometheus&logoColor=ffc53d)
![Grafana](https://img.shields.io/badge/Grafana-111c3a?style=flat-square&logo=grafana&logoColor=ffc53d)
![AWS](https://img.shields.io/badge/AWS-111c3a?style=flat-square)
![Linux](https://img.shields.io/badge/Linux-111c3a?style=flat-square&logo=linux&logoColor=ffc53d)
![Tailscale](https://img.shields.io/badge/Tailscale-111c3a?style=flat-square&logo=tailscale&logoColor=ffc53d)

**Apps**<br>
![FastAPI](https://img.shields.io/badge/FastAPI-111c3a?style=flat-square&logo=fastapi&logoColor=ffc53d)
![React](https://img.shields.io/badge/React-111c3a?style=flat-square&logo=react&logoColor=ffc53d)
![Next.js](https://img.shields.io/badge/Next.js-111c3a?style=flat-square&logo=nextdotjs&logoColor=ffc53d)
![Node.js](https://img.shields.io/badge/Node.js-111c3a?style=flat-square&logo=nodedotjs&logoColor=ffc53d)
![Stripe](https://img.shields.io/badge/Stripe-111c3a?style=flat-square&logo=stripe&logoColor=ffc53d)

**ML and AI**<br>
![Pandas](https://img.shields.io/badge/Pandas-111c3a?style=flat-square&logo=pandas&logoColor=ffc53d)
![NumPy](https://img.shields.io/badge/NumPy-111c3a?style=flat-square&logo=numpy&logoColor=ffc53d)
![scikit-learn](https://img.shields.io/badge/scikit--learn-111c3a?style=flat-square&logo=scikitlearn&logoColor=ffc53d)
![XGBoost](https://img.shields.io/badge/XGBoost-111c3a?style=flat-square)
![TensorFlow](https://img.shields.io/badge/TensorFlow-111c3a?style=flat-square&logo=tensorflow&logoColor=ffc53d)
![ChromaDB](https://img.shields.io/badge/ChromaDB-111c3a?style=flat-square)
![OpenAI API](https://img.shields.io/badge/OpenAI%20API-111c3a?style=flat-square)
![Claude API](https://img.shields.io/badge/Claude%20API-111c3a?style=flat-square&logo=claude&logoColor=ffc53d)

<br>

## Education and honors

**UC Santa Cruz** · B.S. Computer Engineering (3.99) and B.S. Applied Mathematics (4.00) · Dean's Honor List, 3 years

- Tau Beta Pi Engineering Honor Society
- First-generation college student, EOP and MESA
- ColorStack, Minority Leaders in Tech, AI4ALL Ignite
- Vince Wesson Scholar Athlete ($5,000 award), 3x wrestling captain, valedictorian