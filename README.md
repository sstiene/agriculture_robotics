# Agricultural Robotics (Agrarrobotik)

Lecture material by Prof. Dr. Stefan Stiene, Osnabrück University of Applied Sciences (Hochschule Osnabrück).
Slides (reveal.js) and study notes are generated from Markdown with [Quarto](https://quarto.org) – in German and English.
The engine (slides layout, AI tutor, learning session, feedback) is shared with
[Grundlagen der Künstlichen Intelligenz](https://github.com/sstiene/grundlagen_der_ki).

**Online:** https://sstiene.github.io/agriculture_robotics/

## Chapters

| Chapter | Slides | Study notes |
|---|---|---|
| 1 Introduction | [German](kapitel01/kapitel01.html) · [English](kapitel01/kapitel01.en.html) | [German](kapitel01/kapitel01-skript.html) · [English](kapitel01/kapitel01.en-skript.html) |
| 2 Design of autonomous agricultural machines | [German](kapitel02/kapitel02.html) · [English](kapitel02/kapitel02.en.html) | [German](kapitel02/kapitel02-skript.html) · [English](kapitel02/kapitel02.en-skript.html) |
| 3 Sensors for environment and process | [German](kapitel03/kapitel03.html) · [English](kapitel03/kapitel03.en.html) | [German](kapitel03/kapitel03-skript.html) · [English](kapitel03/kapitel03.en-skript.html) |
| 4 Localisation and environment perception | [German](kapitel04/kapitel04.html) · [English](kapitel04/kapitel04.en.html) | [German](kapitel04/kapitel04-skript.html) · [English](kapitel04/kapitel04.en-skript.html) |
| 5 Navigation and mission planning | [German](kapitel05/kapitel05.html) · [English](kapitel05/kapitel05.en.html) | [German](kapitel05/kapitel05-skript.html) · [English](kapitel05/kapitel05.en-skript.html) |
| 6 Smart implements and ISOBUS/TIM | [German](kapitel06/kapitel06.html) · [English](kapitel06/kapitel06.en.html) | [German](kapitel06/kapitel06-skript.html) · [English](kapitel06/kapitel06.en-skript.html) |
| 7 AI and computer vision in the work process | [German](kapitel07/kapitel07.html) · [English](kapitel07/kapitel07.en.html) | [German](kapitel07/kapitel07-skript.html) · [English](kapitel07/kapitel07.en-skript.html) |
| 8 Assessing, controlling and optimising work quality | [German](kapitel08/kapitel08.html) · [English](kapitel08/kapitel08.en.html) | [German](kapitel08/kapitel08-skript.html) · [English](kapitel08/kapitel08.en-skript.html) |
| 9 Monitoring, faults and control centre | [German](kapitel09/kapitel09.html) · [English](kapitel09/kapitel09.en.html) | [German](kapitel09/kapitel09-skript.html) · [English](kapitel09/kapitel09.en-skript.html) |
| 10 Safety and law | [German](kapitel10/kapitel10.html) · [English](kapitel10/kapitel10.en.html) | [German](kapitel10/kapitel10-skript.html) · [English](kapitel10/kapitel10.en-skript.html) |
| 11 Data, documentation and economics | [German](kapitel11/kapitel11.html) · [English](kapitel11/kapitel11.en.html) | [German](kapitel11/kapitel11-skript.html) · [English](kapitel11/kapitel11.en-skript.html) |
| 12 From use case to architecture | [German](kapitel12/kapitel12.html) · [English](kapitel12/kapitel12.en.html) | [German](kapitel12/kapitel12-skript.html) · [English](kapitel12/kapitel12.en-skript.html) |

## Using the slides

- Arrow keys / space: next · **F**: full screen · **S**: speaker view · **O** / Esc: overview · **M** or ☰: menu
- **I** or “📖 Learn more”: background text and further links for the slide
- **K** or “🤖 Ask AI”: AI tutor that knows the current slide (guide: [AI-TUTOR.md](AI-TUTOR.md))
- **📝 Notes** (key W) and **💾 Learning session** (bottom left): save notes, AI history and widget settings as a file on your computer

## Building it yourself

```bash
pip install jupyter matplotlib numpy
cd kapitel01
quarto render
cd .. && python tools/folienindex.py      # slide search index for the AI tutor
python tools/downloads.py kapitel01       # PDF + PowerPoint (needs playwright, python-pptx)
```

Course settings (title, AI tutor persona, repository) are in `kurs.js`. Instructions for AI agents: [AGENTS.md](AGENTS.md).

## License

Texts and own figures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) – see [LICENSE](LICENSE) for exceptions (e.g. the university logo).
