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

Reads every public Bluesky post and shows when people suddenly start talking about a brand or public figure.

<p><a href="https://homelab.taila5a760.ts.net:8443"><img src="assets/narrative-radar.gif" alt="Narrative Radar demo" width="680"></a></p>

- Flagged SpaceX's Starship catch within about **5 minutes**
- Processes **95% of posts in under 2 seconds** in normal traffic, about 45 posts a second
- Counts people instead of posts, so one loud account can't fake a trend
- Runs 24/7 on Kubernetes on my home server. Merging a pull request deploys it, and I get a Discord message if posts stop moving

`Python` `Redpanda (Kafka)` `PostgreSQL` `Kubernetes` `Argo CD` `GitHub Actions` `Prometheus` `dbt` `Grafana`

[Live dashboard](https://homelab.taila5a760.ts.net:8443) · [Code](https://github.com/MandoBug/narrative-radar)

<br>

### 💅 [Jadybaby Nails](https://jadybabynails.com)

A booking and payments app that a real nail artist uses to run her business.

<p><a href="https://jadybabynails.com"><img src="assets/nail-site-demo.gif" alt="Jadybaby Nails demo" width="680"></a></p>

- **50+ active clients**, **60+ bookings** and **$1K+ in deposits** through Stripe
- Clients pay a deposit to request a time, which protects her from no-shows. She confirms, moves or declines it from a private dashboard
- Confirmed bookings go straight to her Google Calendar, and refunds are automatic

`FastAPI` `React` `TypeScript` `PostgreSQL` `Stripe` `Cloudinary` `Google Calendar API`

[Live site](https://jadybabynails.com) · Private repo, since it's a real business

<br>

### 📊 [LC Tracker](https://lcdashboard.live)

The LeetCode dashboard I built for myself and use every day. It helped me go from 60 to **400+ solved**.

<p><a href="https://lcdashboard.live"><img src="assets/lc-tracker.gif" alt="LC Tracker demo" width="680"></a></p>

- Pulls in my submissions on its own, using a Redis queue and a worker that recovers from crashes
- Scores 27 interview topics by how much and how recently I've practiced them, then picks what to do next
- Brings solved problems back after 1, 7, 30 and 90 days so I don't forget them
- Holds my study notes, with step-by-step diagrams for each topic

`Python` `FastAPI` `PostgreSQL` `Redis` `React` `Recharts`

[Live site](https://lcdashboard.live) · [Code](https://github.com/MandoBug/leetcode-tracker)

<br>

### 🌿 [Environmental Epidemiology ML Pipeline](https://ai4allenvironmentalepidemiology.streamlit.app/)

Looks at how 20+ years of pesticide use lines up with COPD hospitalizations. Won the **AI 4 Good Award** out of 200+ teams.

<p><a href="https://ai4allenvironmentalepidemiology.streamlit.app/"><img src="assets/env_gif.gif" alt="Environmental epidemiology demo" width="680"></a></p>

- Built 1,000+ county-year features from millions of raw records
- Compared Linear Regression, Random Forest and XGBoost in an interactive dashboard

`Python` `Pandas` `Scikit-learn` `XGBoost` `Streamlit`

[Live app](https://ai4allenvironmentalepidemiology.streamlit.app/)

<br>

### ⚖️ [Compliance Q&A Assistant](https://github.com/MandoBug/gp-rag-demo)

Answers labor law questions from 11 compliance documents and shows where each answer came from. I built it while prepping for my G-P interview, and it helped me get the offer.

<p><a href="https://github.com/MandoBug/gp-rag-demo"><img src="assets/gp-rag-demo.gif" alt="Compliance Q&A demo" width="680"></a></p>

- Every answer comes from the 5 closest passages, with sources
- Says "I don't know" when the documents don't cover it, because a wrong answer here is a legal problem

`Python` `ChromaDB` `OpenAI` `Streamlit`

[Code](https://github.com/MandoBug/gp-rag-demo)

<br>

<details>
<summary><b>More projects</b></summary>

<br>

🎤 **[InterviewPal](https://interview-pal-omega.vercel.app)** · `Next.js` `TypeScript` `FastAPI` `PostgreSQL` `Redis` `Claude API`

A mock interview app that asks questions for your role, records you, and gives feedback on each answer. I was Product Owner for a team of 5 over 4 sprints. [Code](https://github.com/MandoBug/InterviewPal)

<p><img src="assets/interviewpal-demo.gif" alt="InterviewPal demo" width="680"></p><br>

⚙️ **Multithreaded HTTP Server** · `C` `POSIX Threads` `Sockets`

An HTTP/1.1 server with a thread pool. Handles 10K+ concurrent requests with sub-millisecond responses, about 3x faster than where it started.

📸 **[Digital Scrapbook](https://www.mandoxjadyn.love/)** · `React` `TypeScript` `Python` `Caddy` `Tailscale`

A site for 750+ photos and videos on a custom zig-zag timeline. The media is served from my home server and backed up every night.

<p><img src="assets/scrap_gif.gif" alt="Scrapbook demo" width="680"></p><br>

🎵 **[Automated Beats](https://automated-beats.vercel.app/)** · `React` `TypeScript` `Vite` `Tailwind`

A beat maker in the browser. Stack loops with less than 50ms of audio delay, then export a 60 second track.

<p><img src="assets/beats_gif.gif" alt="Automated Beats demo" width="680"></p><br>

🌟 **[Binary Star System](https://github.com/MandoBug/BinaryStar)** · `Python` `Taichi` `NumPy`

Two stars orbiting each other in real time, with trails, glow and a nebula drawn on the GPU.

<p><img src="assets/binary-star-demo.gif" alt="Binary star demo" width="680"></p><br>

📡 **Raspberry Pi Ad Blocker** · `Linux` `DNS` `Bash`

Blocks ads and trackers for every device on my home network using Pi-hole.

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