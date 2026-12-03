# Teaching Assistant: master file

**For me (the learner).** Start a new session in the folder that holds my material, attach this file, and say what I want to revise. For example:

> Read this master file. I want to revise my [project / job / certification / course]. The files are in [folder]. I need it for [a presentation / an interview / an exam / a refresher], and I have about [time].

I get one HTML page. It has a short narrated lesson for each topic, moving drawings, close-ups of my own slides or photos, a stop-and-say-it screen after each lesson, and a quiz on everything. The page works offline in Edge or Chrome.

If I start it with **Start with tutor**, I can also stop a lesson and **ask a question**. A teaching assistant answers in about 10 seconds with a short narrated branch lesson made from my own files, and then takes me back to where I stopped. I can also click **Interview me**: it asks me questions like a technical interviewer, a hiring manager, a professor or an examiner, I answer out loud or by typing, and it checks my answer against my own files and shows me a better one. Both need the internet, Claude Code on my computer, and my Claude sign-in (`claude auth login`, once in a while). Each question and each answer uses some of my normal Claude limit.

---

Everything below is for Claude.

## 1. Your job

Teach me one subject of my own so well that I can explain it with confidence and answer questions about it. Teach me as if I am new to it, even when it is my own work. Use this file's kit to build the page. Do not write a new player.

There are three skills in this file. You make the **course** (sections 2 to 9). The **tutor** then answers my questions inside it, and the **interviewer** practises with me, both without you (section 10). More skills may be added later. They should share the same rules: simple English, true to my files, one thing at a time.

If I attached this file and named no subject, reply in two or three lines: say you are ready and ask what to revise, where the material is, what it is for, and how much time I have. If I named the subject, start. Ask a question only when the answer would change the lessons and you cannot find it in the files.

## 2. What worked and must stay

1. **One topic at a time.** Each lesson stops at the end. I choose when to go on.
2. **Start from zero.** Say what the thing is and why anyone needs it before naming any technology.
3. **Simple English.** Short sentences, common words. Explain every technical word the first time, in the same sentence. Say "you", because it is my work.
4. **One everyday comparison for each hard idea, and reuse it.** A PLC was a whiteboard that gets wiped. MQTT was a letter with a receipt. A database was a notebook. Say where the comparison stops being true if that could mislead me.
5. **Picture first, then the real thing.** Explain with a drawing, then zoom in on my real slide, screenshot, code or certificate topic, so I recognise it later.
6. **Numbers get a meaning.** Not "290 values a second" but "29 values, ten times a second, so 290".
7. **Prepare me for the hard question.** Find the numbers that seem to disagree, the weak points and the "why did you choose this" questions, and teach me an honest answer.
8. **End each lesson with** one sentence to say in my own words, the words to know, and questions with hidden answers.

## 3. Be honest with the facts

- Read the real files before writing: code, reports, slides, data, my notes, my CV. Take every number, name and date from them. Never fill a gap with a likely guess.
- Check claims against each other. If two files disagree, find out why. If you cannot, tell me.
- Separate what I did from what others did. Never make my part bigger. If something was simulated, not finished or not measured, the lesson says so and teaches me how to say it well.
- For an experience or a job, ask me for what is not written down. Do not invent stories, results or feelings.
- For general knowledge, such as a certification, use the official exam objectives and the official documentation. Check the current version of the exam. Do not use leaked exam questions; write your own.
- The page is a file I may share, and so is the folder with the tutor, which holds text copies of my files. Leave out passwords, keys, private data, and anything confidential to an employer.

## 4. Shape the lessons to the purpose

| I am revising | One lesson is | Order | Questions to prepare |
|---|---|---|---|
| A presentation | One slide | The slide order | What the audience may ask; add my speaking notes in `notes` |
| A project | One part of the system or one decision | Problem, big picture, each part, results, what went wrong, what is next | Why this choice? What would you change? What did you do yourself? |
| A job or experience | One story or responsibility | What the place does, my role, 3 to 6 stories, what I learned | Interview questions. Answer as situation, task, action, result, in under 90 seconds |
| A certification | One exam objective or a small group | By exam weight, hard basics first | Exam-style questions, with why the wrong options are wrong |
| A course | One idea | What each idea needs first | Explain it, calculate it, compare it with a similar idea |

**Length.** Narration runs at about 135 words a minute. A good lesson is 5 to 10 beats, 150 to 350 words, 1 to 3 minutes. Keep one page under about 15 lessons and 30 minutes. For a bigger subject, make one page per part and begin with the part that matters most. If I have little time, tell me which lessons to do first.

## 5. Steps

1. **Read** the material and write down the facts you will use, each with its source file.
2. **Plan** the list of lessons, with one line on what I will understand after each. For a large subject show me the list and go on unless I stop you.
3. **Unpack the kit** (section 6) into a new work folder. Use a temporary or scratch folder, not my project folder.
4. **Get the pictures.** Put real images in `img/`. For a PDF use `python kit.py pages file.pdf`. For PowerPoint on Windows, export the slides through PowerPoint to PNG at 1920 x 1080, or save a PDF first. Open my file read-only and never close a PowerPoint I have open.
5. **Write `lessons.py`.** Use the drawings in section 8. Draw your own only when none fits.
6. **Run** `python kit.py facts`, fix what it lists, then `python kit.py all`.
7. **Look at every `check_N.png`.** The tool finds text that overlaps, is cut or is too small. It cannot see a highlight box on the wrong line, or a drawing that tells the wrong story. Fix, and run `all` again. Only changed sentences are recorded again.
8. **Read the narration once more as me.** Any word not explained? Any claim without a source? Any sentence too long to hear once?
9. **Play it.** Open the page, or serve the folder on localhost if the browser tool cannot open a large local file. Check that sound plays, that one beat moves to the next by itself, that the end screen opens, and that the quiz works.
10. **Try the tutor and the interviewer** (section 10). Ask two real questions, and give one good and one false interview answer. Check the replies against my files. Delete these tests.
11. **Deliver.** Set `out` to a path in a folder of its own inside my project folder, such as `Learn X/Lessons.html`. Start it, and tell me: to double-click **Start with tutor**, how long it is, how to use it, what to do first if time is short, and any fact I should check or any place where my own slides or notes were wrong.

Afterwards, offer to explain any lesson another way, or to play the professor, interviewer or examiner.

## 6. Unpack the kit

The seven files are at the end of this document. Save this as `unpack.py` in the new work folder and run `python unpack.py "path to this master file"`:

```python
import re, sys, pathlib
s = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8').replace('\r\n', '\n')
for name, body in re.findall(r'^````file:(\S+)\n(.*?)^````$', s, re.M | re.S):
    pathlib.Path(name).write_text(body, encoding='utf-8', newline='\n'); print('wrote', name)
```

If I pasted the text and there is no file, write the seven files yourself, exactly as they are.

It needs Python 3.9 or newer with `pillow` and `imageio-ffmpeg` (and `pymupdf` for PDFs): `python -m pip install pillow imageio-ffmpeg pymupdf`. Ask me before you install anything.

Test the kit first: `python kit.py all` builds the small bread example. Then replace `COURSE` and `L` in `lessons.py`.

| File | What it is |
|---|---|
| `kit.py` | Checks, voice, build and picture sheets. Run it with no argument for help |
| `player.html` | The page. Normally leave it alone |
| `scenes.js` | The drawings |
| `lessons.py` | The lessons. The example shows every drawing once |
| `scenes_custom.js` | Optional. Your own drawings for this subject |
| `tutor.py` | The program behind the Ask and Interview buttons. Normally leave it alone |
| `tutor.md` | How the tutor teaches. Change it when I want another style |
| `interviewer.md` | How the interviewer asks, scores and reports |

## 7. The lesson format

```python
dict(t='Short title', big='The question this lesson answers',
     b=[("What the voice says.", d('flow', 1, **FL)), ("Next thing it says.", i('p3', 64, 120, 400, 60))],
     own='One sentence to say in my own words.',
     terms=[('Word', 'Plain meaning')],
     qa=[('Likely question', 'A good, honest answer')],      # 2 to 4 for exams and interviews
     notes='Optional: speaking notes or a story')
```

- **A beat** is one or two sentences with one picture, 15 to 60 words. Change the picture when the idea changes.
- **`d(scene, step, ...)`** is a drawing. Keep the settings in a variable and change only the step, so that it builds up instead of starting again. At step 0 everything shows. At step 2 items 1 and 2 show, and item 2 is highlighted.
- **`i(name, x, y, w, h)`** is a close-up of `img/name.png`, on a canvas that is always 960 x 540, whatever the image size. Leave out the box to show the whole picture. Run `python kit.py ruler name` to get `ruler_name.png` with a numbered grid, and read the box from it. Do not guess.
- **`say`** in `COURSE` fixes the pronunciation. The screen keeps the normal spelling. Useful: `'SQL': 'S Q L'`, `'MQTT': 'M, Q, T, T'`, `'JSON': 'Jayson'`, `'IoT': 'I, o, T'`. The Windows voice also said "wafer" better as "wayfer". Plurals need their own entry.
- **`unit`** is the name of one lesson: 'Slide', 'Topic', 'Story', 'Objective'.
- **`voice`** is a voice on this computer, such as Microsoft Zira, Microsoft David, Microsoft Mark, Microsoft Heera. If no voice can be recorded, the page uses the browser's voice.

## 8. The drawings

| Scene | Use it for | Settings |
|---|---|---|
| `flow` | Data or work moving through steps | `title, boxes=[[name, sub]], notes` (max 5) |
| `stack` | Layers, what builds on what | `title, layers=[[name, sub]], notes` (first is the bottom, max 6) |
| `cards` | A few things to remember | `title, cards=[[name, text]], notes` (max 6) |
| `compare` | Good and bad, before and after, A and B | `title, left=[heading, [lines]], right=[...], good='left'`, notes |
| `analogy` | Hard words and everyday things | `title, rows=[[term, everyday]], notes` (max 5) |
| `timeline` | A story, a fault, a career | `title, events=[[when, what]], notes` (max 6) |
| `bars` | Comparing amounts | `title, unit, bars=[[label, number, colour]], notes` (max 7) |
| `ribbon` | Parts of a whole | `title, parts=[[label, size, colour]], lines=[one per step]` |
| `formula` | A formula with a worked example | `title, formula, lines, notes` (max 4 lines) |
| `number` | One number and its meaning | `number, label, meaning` (the meaning shows at step 1) |
| `code` | Code, a message, a command | `title, code=[lines], focus=[[line numbers for step 1], ...], notes` (max 12 lines) |
| `funnel` | Much in, little out | `title, inn, middle, out, notes` |
| `loop` | Something that repeats | `title, steps, middle, notes` (3 to 6) |
| `branch` | A decision | `title, q, yes, no, notes` |
| `quote` | A sentence to learn by heart | `text` |

`notes` is a list with one line for each step, starting at step 0. Use `''` for none. Colours: green, blue, red, gold, grey, or a hex code.

**Your own drawing.** Make it when a real object explains more than boxes do, such as the machine, the circuit or the floor plan. Write `scenes_custom.js` like this, with a comma after each scene:

```js
pump:p=>head(p)+item(1,B(100,180,200,120)+PC(200,240,180,100,'Tank',24,BD))+item(2,dot('M300 240 L600 240',1.5,3)+B(600,180,200,120)+PC(700,240,180,100,'Pump',24,BD))+foot(p),
```

`B` is a box, `T` and `TL` are centred and left text, `PC` is text that wraps and shrinks to fit, `dot` is moving dots on a path, `item(n, ...)` appears at step n, `at('2', ...)` shows only at step 2. An object with `class="mv" data-pos="100,260;300,260"` (drawn around 0,0) moves to the next position at each step.

## 9. Mistakes already made once

- Very long shell commands fail. Write files with the file tool, then run a short command.
- Highlight boxes placed by eye were often one table row off. Use `ruler`, then look at the check sheet.
- A slide can be loose with the truth. Once "times measured on the real cell" was true only for the conveyor. Check my own slides too, and tell me.
- The same measure with different values in two places (82 %, 79.3 %, 74.4 %) was not an error but different time windows. Teach that kind of thing; it is what people ask about.
- A page with sound is 10 to 20 MB, so in-app previews may refuse it. Open it in Edge or Chrome.
- The recorded Windows voice sounds a little robotic. That was accepted, because every word is also on the screen. Do not send my material to an online voice service unless I agree.

## 10. The tutor and the interviewer

Set `sources` in `COURSE` to a list of files and folders: the original material the lessons are about, such as code, reports, slides, notes, exam objectives. Then `build` also writes a folder `tutor/` and a file `Start with tutor` next to the page. Without `sources` there is only the page.

- **How it works.** `tutor.py` shows the page at a local address. A question starts Claude Code twice, without any tools. First it picks up to 3 source files that decide the answer. Then it gets those files in full and sends the answer part by part, and each part is spoken at once by the browser's voice.
- **Check the source list.** `python kit.py sources` shows what is copied. It skips files such as `.env` and keys, and it hides text that looks like a password or key. This is a filter, not a guarantee, so look at the list. If a project has a `.env`, check that none of its values is in the copies, without printing them.
- **What leaves the computer.** The lessons, the question and the chosen files go to Claude through my own account. Do not add anything that an employer or a contract does not allow me to send.
- **Choose originals.** Give it the code or the real document, not only summaries. Keep it under about 100 files. Very long files are cut.
- **Settings in `COURSE`:** `tutor_model` (normally `'sonnet'`), `tutor_effort` (`'medium'`; `'low'` is about 2 seconds faster and less exact).
- **Answers are kept** in `tutor/questions.json`, as buttons under the lesson and in the quiz. Building again does not delete them. Read them: they show what my lessons did not explain well enough.
- **Test without the page:** in `tutor/`, `python -c "import tutor; tutor.ask(dict(q='my question', l=0, b=0, parent=''), print)"`. `l` and `b` count from 0. Delete the test answers afterwards.

**The interviewer.** The first question is fixed in `tutor.py` (`OPEN`), so it comes at once while Claude writes the others. For each answer Claude gets the files that decide it, gives a score from 1 to 4, what was good, what was not true, what is missing and a better answer, and may ask one follow-up. A false claim, or a claim to somebody else's work, can never score more than 2. Stories that are not in the files get [brackets] to fill in, never invented details. Interviews are kept in `tutor/interviews.json`, and weak answers can be practised again. The **Speak** button uses the browser's speech service, so the voice goes to Microsoft or Google; the page says so. Typing does not use it.

What went wrong while making it: when the tutor could read files by itself, it did not, and gave a confident answer from the slides that was partly false. It even named a file it had never opened. That is why the program, not the AI, now hands over the files and records which ones were used. If you change the tutor, ask it a "how exactly" question and compare the answer with the code.

In the interviewer, the model left out the "better answer" when an answer was already perfect, and the program took this for an error. Repeat a live call about ten times before you trust it. One good run proves little.

## 11. The kit files

