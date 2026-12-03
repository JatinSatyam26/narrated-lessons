# Narrated Lessons: a teaching assistant made from your own files

Give one file to Claude Code, point it at your own material (a project, a course, a job, a certification), and get a page of short narrated lessons about it. Then ask questions inside the lessons, and practise interviews about your own work.

## What it does

| Skill | What you get |
|---|---|
| **Lessons** | One HTML page. A short narrated lesson for each topic, with moving drawings and close-ups of your own slides or photos. After each lesson you say the idea in your own words. At the end there is a quiz. The page works offline in Edge or Chrome |
| **Ask** | Stop a lesson and ask anything. After about 10 seconds you hear the start of a short narrated answer made from your own files. Then you go back to where you stopped |
| **Interview me** | A technical interviewer, hiring manager, professor or examiner asks you questions. You speak or type. Your answer is checked against your files, and you see what was good, what was not true, and a better version |

## Use it

1. Start Claude Code in the folder that holds your material.
2. Attach [`NARRATED_LESSONS_MASTER.md`](NARRATED_LESSONS_MASTER.md) and write, for example:

   > Read this master file. I want to revise my project. The files are in this folder. I need it for an interview, and I have about two hours.

3. Claude reads your files, writes the lessons, builds the page and checks it.
4. Double-click **Start with tutor** for the Ask and Interview buttons, or open the page alone for the lessons only.

The master file is complete by itself. It holds the method and all the programs.

**You need:** Python 3, Edge or Chrome, and Claude Code signed in (`claude auth login`). Each question and each interview answer uses some of your normal Claude limit. It was built and tested on Windows 11. The kit has code for macOS and Linux, but that has not been tested.

## Privacy

- The tutor runs on your own computer and accepts connections only from it.
- It gives Claude text copies of the files you choose. Files such as `.env` are skipped, and text that looks like a password or key is removed. This is a filter, not a guarantee: look at the list that `python kit.py sources` prints.
- The **Speak** button uses the browser's speech service, so your voice goes to Microsoft or Google. Typing does not.
- Your questions, interviews and built pages stay out of git (see `.gitignore`).

## How it works

`kit.py` turns `lessons.py` into the page and makes the voice. `tutor.py` is a small local server with no extra packages. For each question, one Claude call picks up to three of your files. The program then hands those files over in full, and the answer comes back as small pieces that the page speaks and draws at once. When Claude could choose to read by itself, it sometimes skipped reading and gave confident false answers, so the program now always hands the files over.

Measured on 2026-12-02 (Sonnet, medium effort, a few live runs): the first spoken sentence came after 7 to 14 seconds, and interview feedback started after 3 to 8 seconds.

## What is in this repository

```
NARRATED_LESSONS_MASTER.md   the file to give to Claude. Built from kit/, do not edit it by hand
kit/                         its sources: the method (head.md), kit.py, player.html, scenes.js, lessons.py (a small bread example),
                             tutor.py, tutor.md, interviewer.md
kit/pack.py                  puts kit/ together into the master file. Run it after every change
kit/freshtest.py             unpacks the master file in an empty folder, builds everything, asks live questions (uses your Claude limit)
project course/              a real example: 13 lessons about the project "Ask the Robot Cell"
test/                        a stand-in for Claude (fake.py, claude.cmd), the page test (uitest.js), live interview checks, a secrets check
```

## Build the example course

The example teaches [wafercell-iiot](https://github.com/JatinSatyam26/wafercell-iiot). Put a copy of it next to this repository, so that the tutor can read its files:

```
git clone https://github.com/JatinSatyam26/wafercell-iiot
git clone https://github.com/JatinSatyam26/narrated-lessons
cd "narrated-lessons/project course"
python -m pip install pillow pymupdf imageio-ffmpeg
python kit.py build
```

The result is in `project course/out/`. The narration is already in `aud/`.

## Credits

Made by Jatin Satyam with Claude Code. In the robot cell of the example course, at ASU Polytechnic, the PLC program and the robot bridges are the work of Alonso Preciado Martinez. The rest of the cell (hardware setup, vision bridge, simulator and operator screen) was built by Alonso Preciado Martinez and Jatin Satyam together. The slide pictures in the course are from before this credit was corrected.

Ideas for later, not built: flash cards from the saved questions, and one home page for all courses.
