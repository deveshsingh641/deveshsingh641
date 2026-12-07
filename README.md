<!-- scene -->
<img width="100%" src="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/byte/midnight.svg" alt="Devesh Singh · Full-stack developer · Applied AI · Byte at midnight (IST)">
<!-- /scene -->

I’m Devesh, an IT student at **ABES Engineering College** graduating in **2027**. I build apps that help people make sense of lecture feedback, farm data and résumés.

🟢 **Open to internships and full-time roles**　·　[Portfolio](https://www.deveshdev.live/) · [LinkedIn](https://linkedin.com/in/devesh-singh-0b234928b/) · [Email](mailto:deveshsingh20666@gmail.com) · [X](https://x.com/harshhere_666)

<!-- puzzle -->
<details>
<summary>🐾 <b>Byte’s weekly bug</b> · Why does the slowest build come first?</summary>

~~~js
[2, 10, 3].sort()
~~~

<details>
<summary>Reveal the fix</summary>

The default order is lexicographic. Compare numbers directly.

~~~js
[2, 10, 3].sort((a, b) => a - b)
~~~

<img width="160" src="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/byte/fixed.svg" alt="Byte says all green!">

</details>
</details>
<!-- /puzzle -->

<img width="100%" alt="" src="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/byte/divider.svg">

<details>
<summary>How Byte evolves · weather and unlocks</summary>

The rooftop follows IST and uses [Open-Meteo](https://open-meteo.com/) weather for New Delhi, refreshed about every six hours. Look for winter lights, spring petals, monsoon leaves and autumn colours.

Byte keeps every upgrade once earned. The first 100 stars across original public repos unlock a gold collar. At 500 and 1,000 contributions in the past year, a keyboard and dual monitors appear. A hoodie arrives at 100 followers and a robot joins at 50 merged pull requests.

</details>

### Selected projects

<img src="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/signal/0.svg" width="23" align="absmiddle" alt=""> &nbsp;**[ClassIntel](https://github.com/deveshsingh641/ClassIntel)** — Ask questions about lecture feedback and explore sentiment trends. [Demo](https://lecture-feedback-system.vercel.app)

<img src="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/signal/1.svg" width="23" align="absmiddle" alt=""> &nbsp;**[AgriSense](https://www.deveshdev.live/?project=agrisense)** · Team project — Map weather, soil and crop data together.

<img src="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/signal/2.svg" width="23" align="absmiddle" alt=""> &nbsp;**[ResumeRoast](https://github.com/deveshsingh641/ResumeRoast)** — Get feedback on a résumé and compare drafts. [Demo](https://resume-roast-lemon.vercel.app)

<img src="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/signal/3.svg" width="23" align="absmiddle" alt=""> &nbsp;**[Portfolio](https://www.deveshdev.live/)** — Explore my work in an interactive Three.js site.

<img src="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/signal/4.svg" width="23" align="absmiddle" alt=""> &nbsp;**[Gen_AI_Project](https://github.com/deveshsingh641/Gen_AI_Project)** — Try Arena360 AI’s stadium assistant. [Demo](https://gen-ai-project-beryl.vercel.app)

<details>
<summary><b>Watch five animated walkthroughs</b> · Illustrative examples</summary>

[![ClassIntel workflow](https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/walkthroughs/ClassIntel.svg)](https://lecture-feedback-system.vercel.app)

[![AgriSense workflow](https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/walkthroughs/AgriSense.svg)](https://www.deveshdev.live/?project=agrisense)

[![ResumeRoast workflow](https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/walkthroughs/ResumeRoast.svg)](https://resume-roast-lemon.vercel.app)

[![Portfolio workflow](https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/walkthroughs/Portfolio.svg)](https://www.deveshdev.live/)

[![Arena360 AI workflow](https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/walkthroughs/Arena360-AI.svg)](https://gen-ai-project-beryl.vercel.app)

</details>

<details>
<summary><b>Inside the builds</b> · Design decisions and tech stacks</summary>

<details>
<summary><b>ClassIntel</b> · How does a question become an answer?</summary>

ClassIntel retrieves relevant student comments before generating an answer. That gives instructors two ways to explore a course. They can scan sentiment trends across lectures or ask a specific question about the feedback.

`React` `TypeScript` `Express` `MongoDB` `RAG`

</details>

<details>
<summary><b>AgriSense</b> · What went into the map?</summary>

As the team's full-stack lead, I worked on bringing six data sources into one interface. Weather, soil, satellite imagery, terrain, crop records and spatial boundaries give users different views of the same area.

`React` `Node.js` `MongoDB` `GIS` `LightGBM`

</details>

<details>
<summary><b>ResumeRoast</b> · How do different file formats reach the same reviewer?</summary>

The FastAPI backend uses separate readers for PDFs and Word documents. Once the readers extract the text, Gemini reviews it for issues such as unsupported claims and overused phrases. The React interface presents the feedback and lets users compare drafts.

`React` `FastAPI` `Python` `Gemini`

</details>

<details>
<summary><b>Portfolio</b> · How are the 3D scenes built?</summary>

React Three Fiber brings Three.js scenes into the React component tree. Framer Motion handles interface transitions, while Lenis controls smooth scrolling.

`TypeScript` `Three.js` `React Three Fiber` `Tailwind CSS`

</details>

<details>
<summary><b>Gen_AI_Project</b> · What happens without an API key?</summary>

Arena360 AI requests structured responses from Gemini when a key is configured. Without one, a local keyword matcher handles familiar questions. This keeps the demo usable with a narrower range of answers.

`JavaScript` `Gemini API` `JSON`

</details>

</details>

<img width="100%" alt="" src="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/byte/divider.svg">

### Tech stack

<img width="150" src="https://skillicons.dev/icons?i=ts,react,tailwind,nextjs" alt="Frontend — TypeScript, React, Tailwind CSS, Next.js">　<img width="150" src="https://skillicons.dev/icons?i=nodejs,express,python,fastapi" alt="Backend — Node.js, Express, Python, FastAPI">　<img width="110" src="https://skillicons.dev/icons?i=mongodb,mysql,git" alt="Data and tools — MongoDB, MySQL, Git">

[Deployment and link checks](https://github.com/deveshsingh641/deveshsingh641/actions/workflows/byte.yml)

### Latest public commits

<!-- activity -->
- 06 Dec 2026 · **[ResumeRoast](https://github.com/deveshsingh641/ResumeRoast/commit/16116c21a83aeff5c597affd6b3a81a997f24bab)** · `fix(full-audit): resolve database, backend service/router, and frontend…`
- 17 Aug 2026 · **[ClassIntel](https://github.com/deveshsingh641/ClassIntel/commit/66d2aaf680072d23e7fdd1a4da4bf5fdea73cd9d)** · `fix: non-blocking startup and instant health checks`
- 10 Jul 2026 · **[Gen_AI_Project](https://github.com/deveshsingh641/Gen_AI_Project/commit/2ad2041e43d6a3f4ee8e498c772d5ec612c244ed)** · `security: pass api key in x-goog-api-key header and escape innerHTML…`
<!-- /activity -->

<img width="100%" alt="" src="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/byte/divider.svg">

### After hours

Byte’s nightly visitor follows my GitHub contributions.

<picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/output/github-snake-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/output/github-snake.svg"/>
    <img alt="GitHub contribution snake" src="https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/output/github-snake.svg"/>
  </picture>

<details>
<summary><b>GitHub activity</b> · Stats and languages</summary>

<img alt="GitHub statistics" width="48%" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=deveshsingh641&theme=tokyonight"/>
<img alt="Repositories by language" width="48%" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=deveshsingh641&theme=tokyonight"/>

</details>

[![Byte waves goodbye](https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/byte/bye.svg)](https://www.deveshdev.live/)

