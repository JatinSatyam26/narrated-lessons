import os, pathlib
# The files the tutor may read. W is a copy of github.com/JatinSatyam26/wafercell-iiot: set WAFERCELL_REPO if it is somewhere else.
G = pathlib.Path('../../Group Project').resolve()
W = pathlib.Path(os.environ.get('WAFERCELL_REPO') or (G / 'wafercell-iiot' if G.exists() else '../../wafercell-iiot')).resolve()

COURSE = {'title': 'Ask the Robot Cell, one slide at a time',
 'unit': 'Slide',
 'out': str(G / 'Learn My Project/Lessons.html') if G.exists() else 'out/Lessons.html',
 'voice': 'Microsoft Zira',
 'rate': -1,
 'say': {'MQTT': 'M Q T T', 'SQL': 'S Q L', 'MTTR': 'M T T R', 'QoS': 'Q o S', 'edge_node.py': 'edge node dot p y'},
 'notes_title': 'Your speaking notes for this slide',
 'sources': [str(W / x) for x in ('README.md', 'assistant', 'cloud', 'docs/cell_modbus_map.md', 'docs/make_architecture.py', 'docs/presentation/README.md', 'docs/presentation/final_presentation.pptx', 'edge', 'eval', 'schemas', 'sql', 'wafercell', 'tools', 'sim', 'upstream', 'data/bench3/README.md', 'data/campaign_2026-12-02/README.md', 'data/campaign_2026-12-02/campaign_scores.json')]
            + [str(x) for x in (G.parent / 'Term Paper/JatinSatyam_TermPaper_Full.docx',) if x.exists()]}
L = [{'t': 'Title',
  'big': 'What is this project, in one breath?',
  'b': [('Let us start from zero. Forget the technical words for a minute. Imagine a small robot work area in a lab. It is called a cell. A cell is just a group of machines that do one job together.',
         {'d': 'cell', 'k': 0, 'p': {}}),
        ('The job of this cell is to move and sort wafers. A wafer is a thin round disc. Computer chips are made on wafers. Robot one takes a wafer from the yellow rack and puts it on a small moving '
         'carrier.',
         {'d': 'cell', 'k': 2, 'p': {}}),
        ('The carrier takes it to a camera. The camera decides: good, or not good. Then robot two puts it in the blue rack if it is good, or the black rack if it is rejected.',
         {'d': 'cell', 'k': 4, 'p': {}}),
        ('Sometimes the cell stops because something went wrong. That is called a fault. And here is the problem your project solves: later, nobody can tell what happened.',
         {'d': 'memory', 'k': 1, 'p': {}}),
        ('So you built a memory for the cell. It watches everything and writes it down. Then people can look at it on a screen, or simply ask it a question. That is why the title is, Ask the Robot '
         'Cell.',
         {'d': 'memory', 'k': 3, 'p': {}}),
        ('Now look at the gold line on your slide. Read-only means you only look, you never control. Five-layer means the system has five parts stacked on each other. Pipeline means data flows '
         'through it, like water in a pipe.',
         {'i': 's1', 'r': [64, 250, 690, 38]}),
        ('One more important thing: who built what. Alonso wrote the PLC program and the robot programs. You and Alonso built the rest of the cell together. And you alone built the data system on top.',
         {'i': 's1', 'r': [540, 395, 360, 75]}),
        ('Your slide says, Alonso and the cell team. But the team is only you two. So say it the clear way. It is honest to Alonso, and it is fair to you.',
         {'i': 's1', 'r': [540, 395, 360, 75]})],
  'own': 'The cell had no memory. I gave it one, and you can ask it questions. I only read; I never control.',
  'terms': [('Cell', 'A group of machines doing one job together'),
            ('Wafer', 'A thin round disc that chips are made on'),
            ('Fault', 'The machine stopped because something went wrong'),
            ('IIoT', 'Industrial Internet of Things: connecting factory machines so their data can be used')],
  'qa': [('What did you build, and what did others build?',
          'Alonso wrote the PLC program and the robot bridges. He and I built the rest of the cell together: the hardware setup, the vision bridge, the simulator and the operator screen. On my own I built the edge, cloud and application parts that record and explain what the cell does.')],
  'notes': 'Good afternoon. I am Jatin Satyam. I did this project alone, with Dr. Ameri’s approval.\n'
           'My project is called “Ask the Robot Cell.” When our robot cell stops, nobody can tell later what went wrong. I built a system that records it, so you can look it up, or just ask.\n'
           'Alonso Preciado Martinez wrote the PLC program and the robot bridges, and we built the rest of the cell together. The data system on top is my own work.'},
 {'t': 'Problem and objectives',
  'big': 'Why did this need to exist?',
  'b': [('Every machine cell needs a boss. Here the boss is a PLC. That is a small, tough industrial computer. It tells each robot when to move.', {'d': 'memory', 'k': 0, 'p': {}}),
        ('The PLC keeps its information in registers. Think of a register as a small box that holds one number. For example, one box holds the current step, and one box holds the fault code.',
         {'d': 'regs', 'k': 1, 'p': {}}),
        ('The problem is that a box holds only one number at a time. When a new number comes, the old number is gone. It is like a whiteboard that somebody keeps wiping clean.',
         {'d': 'regs', 'k': 3, 'p': {}}),
        ('So imagine the cell stops at three o’clock. Somebody presses reset, and it runs again. At four o’clock the manager asks, what failed? How long was it down? How often does this happen? '
         'Nobody knows. The whiteboard was wiped.',
         {'d': 'memory', 'k': 1, 'p': {}}),
        ('That is why you need IIoT here. You copy the numbers out of the machine and save them somewhere safe, before they are wiped.', {'d': 'memory', 'k': 2, 'p': {}}),
        ('Now your slide. You have four goals, and they go in order. One, read the PLC without controlling it. An actuation path just means a way to make something move. You add none.',
         {'i': 's2', 'r': [64, 270, 422, 28]}),
        ('Two, turn raw numbers into meaning. Three, send it safely to the cloud and calculate results. Four, show it on a dashboard and let people ask questions. Read, understand, save, show. '
         'Remember those four words.',
         {'i': 's2', 'r': [64, 296, 422, 125]})],
  'own': 'The PLC is like a whiteboard that gets wiped. I copy it into a notebook before it is wiped.',
  'terms': [('PLC', 'Programmable Logic Controller: the small industrial computer that runs the cell'),
            ('Register', 'One small box in the PLC that holds one number'),
            ('Actuation path', 'Any way to make the machine move'),
            ('KPI', 'Key Performance Indicator: one number that tells how well the machine is doing')],
  'qa': [('Why is IIoT needed here?',
          'Because the only record is inside the PLC and it is overwritten on the next cycle. To know what failed, how long and how often, the data must leave the machine and be saved.')],
  'notes': 'This is bench 3 at ASU Polytechnic. Two robots, a conveyor and a camera move and sort wafers. The photo is from a real run yesterday.\n'
           'The problem is simple. The only record of what happened is inside the PLC, and it is overwritten on the next cycle. So after a fault, you cannot say what failed, how long it was down, or '
           'how often it happens.\n'
           'That is why we need IIoT: to take the data off the machine and keep it.\n'
           'I had four goals. Read the PLC without controlling anything. Turn raw numbers into clear events. Save them in the cloud. And show them on a dashboard, where you can also ask questions.'},
 {'t': 'Architecture',
  'big': 'The whole system as a five-floor building',
  'b': [('This is the most important slide. If you understand this one, you understand the whole project. Think of a building with five floors. Data enters at the bottom and only goes up.',
         {'d': 'layers', 'k': 0, 'p': {}}),
        ('Floor one is the physical device. This is the real cell: the PLC, the robots, the conveyor and the camera. This is where the numbers are born.', {'d': 'layers', 'k': 1, 'p': {}}),
        ('Floor two is the network. This is how numbers travel. Think of it as the roads. There are two roads. A local road called Modbus, from the PLC to your laptop. And an internet road called '
         'MQTT, from your laptop to the cloud.',
         {'d': 'layers', 'k': 2, 'p': {}}),
        ('Floor three is the edge. Edge means a computer near the machine. Here it is your laptop, running a Python program. It reads all the numbers, throws away the boring ones, and keeps the '
         'important moments.',
         {'d': 'layers', 'k': 3, 'p': {}}),
        ('Floor four is the cloud. These are computers on the internet. Azure IoT Hub is the front door that receives your messages. Neon is the database that stores them, like a very organized '
         'notebook.',
         {'d': 'layers', 'k': 4, 'p': {}}),
        ('Floor five is the application. This is what people see. A Grafana dashboard with charts. And an AI assistant that answers questions.', {'d': 'layers', 'k': 5, 'p': {}}),
        ('Now the same thing on your real slide. The bottom row is floor one. When you present, put your finger here first, and move up.', {'i': 's3', 'r': [190, 392, 580, 54]}),
        ('This is the edge row, the heart of your own work. Notice the arrows around it. They all point up. Nothing goes back down to the cell.', {'i': 's3', 'r': [190, 270, 580, 54]}),
        ('You may be asked, what is the dashed line on the left? That is the operator screen of the cell. You and Alonso built it together, but it is not part of this project. It talks to the PLC directly, because operators must press start and reset. It is not '
         'part of your data path.',
         {'i': 's3', 'r': [190, 148, 200, 250]}),
        ('People will also ask why you chose each tool. Learn these four short reasons. Modbus, because the PLC already speaks it. MQTT, because it is light and confirms every message. Azure, '
         'because every device gets its own key. Postgres, because all the results are calculated in one place that anyone can check.',
         {'d': 'why', 'k': 4, 'p': {}})],
  'own': 'Five floors: the cell, the roads, my laptop, the cloud, and the screens. Data only goes up.',
  'terms': [('Edge', 'A computer close to the machine'),
            ('Cloud', 'Computers on the internet that somebody else runs'),
            ('Database', 'A very organized, searchable notebook'),
            ('HMI', 'Human Machine Interface: the operator’s screen')],
  'qa': [('Why not send the PLC data straight to the cloud?',
          'The PLC gives about 290 raw numbers a second. The edge turns them into a few meaningful events, keeps them safe if the internet drops, and keeps the PLC away from the internet.')],
  'notes': 'This is the whole system in one picture. Data moves in one direction only: up.\n'
           'Layer 1 is the cell. Layer 2 is the network. I read the PLC with Modbus, because the PLC already supports it. I send data to the cloud with MQTT, because it is light and it confirms '
           'every message.\n'
           'Layer 3 is the edge: a Python program on my laptop. It reads the PLC ten times a second and keeps only the important changes.\n'
           'Layer 4 is the cloud. Azure IoT Hub receives the messages, because it gives each device its own key. Then a Postgres database stores them.\n'
           'Layer 5 is what people use: a Grafana dashboard, and an AI assistant that can only read.\n'
           'The dashed line is the cell’s own operator screen. It is separate from this project. My system never writes to the cell.'},
 {'t': 'Layer 1: Physical device',
  'big': 'Where the numbers are born',
  'b': [('Floor one, the real machines. Let us follow one wafer, so you can picture it when you talk.', {'d': 'cell', 'k': 0, 'p': {}}),
        ('Somebody presses start. The first robot, the Dobot M1 Pro, takes a wafer from the yellow rack.', {'d': 'cell', 'k': 1, 'p': {}}),
        ('It places the wafer in the carrier. A sensor in the carrier checks: is the wafer really here? Remember this sensor. It is the one behind fault three.', {'d': 'cell', 'k': 2, 'p': {}}),
        ('The conveyor moves the carrier to the camera. The camera looks at the colour of the tape on the wafer and says pass or reject.', {'d': 'cell', 'k': 3, 'p': {}}),
        ('The second robot, the myCobot Pro 600, puts it in the blue rack for pass, or the black rack for reject. Then the same thing happens with the second wafer. Two wafers are one full cycle. It '
         'takes 82 seconds.',
         {'d': 'cell', 'k': 4, 'p': {}}),
        ('While this happens, you read 29 values. Twelve are registers, which hold numbers, like step 7. Seventeen are coils. A coil is just an on or off switch, like, is the wafer in the carrier, '
         'yes or no.',
         {'d': 'regs', 'k': 2, 'p': {}}),
        ('You read all 29 values every 100 milliseconds. That is ten times every second. 29 times 10 is 290 values a second. That is where the number 290 on your slides comes from.',
         {'i': 's4', 'r': [64, 266, 452, 62]}),
        ('Last point, the simulator. You cannot bring robots to class. So the demo uses the cell’s own simulator, which you and Alonso made. It follows the same PLC program, and its conveyor times were measured on the real '
         'cell. Only the pretend robot jobs are shorter. So your system sees the same kind of numbers. Be open that it is a simulator.',
         {'i': 's4', 'r': [64, 367, 452, 42]})],
  'own': 'I read 12 numbers and 17 on/off switches, ten times a second. That is about 290 values a second.',
  'terms': [('Holding register', 'A box with a number'), ('Coil', 'A box with only on or off'), ('100 ms', 'One tenth of a second'), ('Cycle', 'One START: two wafers moved and sorted, 82 seconds')],
  'qa': [('If the demo is simulated, how do we know it is realistic?',
          'It follows the same PLC program as bench 3, with conveyor times measured on the real cell. The pretend robot jobs are shorter, so a cycle takes 45 seconds, not 82. And I also ran the same '
          'pipeline on the real cell: 14 starts over two days.')],
  'notes': 'Layer 1 is real hardware. An Allen-Bradley Micro850 PLC runs two robots, a Dobot M1 Pro and a myCobot Pro 600, plus a conveyor and a camera that passes or rejects each wafer.\n'
           'I read 29 values every 100 milliseconds: the current step, the robot status, the sensors, the camera result and the fault code.\n'
           'I ran it on the real cell on two days. We had 14 starts, and two of them were full cycles.\n'
           'For the demo I use the cell’s own simulator, because I cannot bring the robots here. It is realistic because it follows the same PLC program, with conveyor times measured on the real '
           'cell.'},
 {'t': 'Layer 2: Network',
  'big': 'Two roads for the data',
  'b': [('Floor two, the roads. There are two, and they work in different ways.', {'d': 'net', 'k': 0, 'p': {}}),
        ('Road one is Modbus TCP. It works like asking a question. Your laptop asks, what is in your boxes? The PLC answers with the numbers. It asks again every tenth of a second.',
         {'d': 'net', 'k': 1, 'p': {}}),
        ('Modbus has numbered commands, called function codes. Code 1 means read the switches. Code 3 means read the numbers. There are other codes that write, which means they change something. '
         'Your program never uses those.',
         {'d': 'net', 'k': 2, 'p': {}}),
        ('Road two is MQTT. It works like a post office. Your laptop sends a small letter to Azure. Azure sends back a receipt. If there is no receipt, your laptop sends the letter again. That is '
         'what QoS 1 means. Delivered at least once.',
         {'d': 'net', 'k': 4, 'p': {}}),
        ('TLS means the letter is inside a locked envelope. Nobody on the way can read it. It is the same protection your bank website uses.', {'d': 'net', 'k': 5, 'p': {}}),
        ('What is in the letter? One event, written in JSON. JSON is just text with labels. Like this: kind, fault. Step, 2. Fault code, 3. Both a person and a computer can read it.',
         {'d': 'json', 'k': 1, 'p': {}}),
        ('Now your strongest proof, the big zero. You recorded all the Modbus traffic to the PLC for 91 minutes, while the real cell was running. Your program made more than 300 thousand read '
         'requests, and zero writes.',
         {'i': 's5', 'r': [64, 293, 240, 90]}),
        ('If somebody points at the 56 writes, stay calm. Those came from the cell’s own robot programs and operator screen. They are supposed to write, because they run the cell.',
         {'i': 's5', 'r': [300, 293, 596, 90]}),
        ('And be careful with one word. Do not say the system is secure. Modbus has no password at all. Say this instead: my project adds no new way to control the cell.',
         {'d': 'quote', 'k': 0, 'p': {'text': '“My project adds no new way to control the cell.”'}})],
  'own': 'Modbus is asking a question. MQTT is posting a letter and getting a receipt. I only ask; I never write.',
  'terms': [('Modbus TCP', 'An old, simple way to read and write PLC values over a network'),
            ('FC01 / FC03', 'Read the switches / read the numbers'),
            ('MQTT', 'A light way to send small messages'),
            ('QoS 1', 'Send again until a receipt comes back'),
            ('TLS', 'Encryption: the locked envelope'),
            ('JSON', 'Text with labels')],
  'qa': [('Why not use MQTT all the way to the PLC?',
          'The PLC already offers Modbus, so nothing on the cell had to change. MQTT is better for the internet part because it is light and confirms every message.')],
  'notes': 'There are two links here.\n'
           'From the PLC to my laptop, I use Modbus TCP, and only the two read commands. Nothing on the cell had to change.\n'
           'From my laptop to Azure, I use MQTT with encryption. Each event is one small JSON message.\n'
           'How do I know it only reads? I recorded the network traffic for 91 minutes during a real run. My program sent more than 300,000 read requests and zero writes. The 56 writes in that '
           'recording came from the cell’s own programs, and that is normal.'},
 {'t': 'Layer 3: Edge gateway',
  'big': 'The smart helper next to the machine',
  'b': [('Floor three is your program, edge_node.py. Think of it as a careful assistant who sits next to the machine with a notebook. This assistant has five jobs.', {'d': 'edge', 'k': 0, 'p': {}}),
        ('Job one, aggregation. It looks at 290 values every second. But most of the time, nothing changes. So it writes a note only when something important happens: a new step, a camera result, a '
         'fault. We call each note an event.',
         {'d': 'edge', 'k': 1, 'p': {}}),
        ('Job two, local analytics. It understands the story. It knows when a cycle begins and ends, which wafer passed, and how long the machine was down.', {'d': 'kpi', 'k': 1, 'p': {}}),
        ('It also gives the machine a state, using names from an industry standard called SEMI E10. Productive means it is working. Standby means it is ready and waiting. Unscheduled down means it '
         'broke, and nobody planned it.',
         {'d': 'kpi', 'k': 2, 'p': {}}),
        ('Job three, buffering. This is a favourite question. Every event is first saved in a small file on the laptop, called the outbox.', {'d': 'edge', 'k': 2, 'p': {}}),
        ('Now the internet stops. The events just wait in the outbox.', {'d': 'edge', 'k': 3, 'p': {}}),
        ('The internet comes back, and they are sent. An event is marked as sent only after Azure gives a receipt. So nothing is lost.', {'d': 'edge', 'k': 4, 'p': {}}),
        ('Job four, translation. The PLC speaks in plain numbers. The cloud wants labelled text. The edge translates Modbus into JSON. It also attaches a copy of all the raw numbers, so anyone can '
         'check the answer later.',
         {'d': 'json', 'k': 2, 'p': {}}),
        ('Job five, security. The program can only read. It checks every message before sending. It has its own key. And it opens no door for anybody to come in from outside.',
         {'i': 's6', 'r': [346, 313, 268, 112]})],
  'own': 'My edge program filters, understands, saves, translates and protects. Then it sends.',
  'terms': [('Event', 'A note about one important change'),
            ('Outbox', 'A small file on the laptop where events wait until they are confirmed'),
            ('PUBACK', 'The MQTT receipt that says “I got it”'),
            ('SEMI E10', 'An industry standard for naming machine states')],
  'qa': [('What happens if the laptop loses internet during a cycle?',
          'The edge keeps reading the PLC and saves every event in the outbox. When the connection is back, it sends them in order. Each event has a number, so nothing is lost or counted twice.')],
  'notes': 'The edge is a Python program on a laptop. It does five jobs.\n'
           'One, it filters. About 290 values come in every second, but it sends a message only when something important changes.\n'
           'Two, it does simple analysis: cycle time, pass or reject, faults and down time.\n'
           'Three, it buffers. Every event is saved on the laptop first. If the internet stops, the events wait and are sent later. Nothing is lost.\n'
           'Four, it translates Modbus numbers into JSON.\n'
           'Five, it protects. It can only read, it checks every message, and it has its own key.\n'
           'Then it sends the events to the cloud over MQTT.'},
 {'t': 'Layer 4: Cloud',
  'big': 'The front door, the checker and the notebook',
  'b': [('Floor four, the cloud. There are three parts, from left to right. A front door, a checker, and a notebook.', {'d': 'cloud', 'k': 0, 'p': {}}),
        ('The front door is Azure IoT Hub, from Microsoft. Every device must show its own key. Your real cell is called edge 01. The simulator is called sim 01. So real data and practice data never '
         'get mixed.',
         {'d': 'cloud', 'k': 1, 'p': {}}),
        ('The checker is a small Python program, cloud ingest. Ingest just means, take in. It takes each message, checks that it has the right shape, and checks who sent it.',
         {'d': 'cloud', 'k': 2, 'p': {}}),
        ('Remember, the edge may send a letter twice if a receipt was lost. So the checker looks at the number on each event. If number 15 is already saved, it ignores the second one. So nothing is '
         'counted twice.',
         {'d': 'cloud', 'k': 3, 'p': {}}),
        ('The notebook is Neon. Neon is a company that runs PostgreSQL for you on the internet. PostgreSQL is a popular free database. It stores every event as a row in a table.',
         {'d': 'cloud', 'k': 4, 'p': {}}),
        ('The database also does the maths, using SQL, which is the language of databases. The most important result is availability. Of all the time we watched, how much was the machine not broken?',
         {'d': 'kpi', 'k': 3, 'p': {}}),
        ('The second is MTTR, mean time to repair. When it breaks, how long until it is running again, on average?', {'d': 'kpi', 'k': 4, 'p': {}}),
        ('The numbers at the bottom of the slide. An event takes about one and a half seconds from the laptop to the database. No event was missing. And there are three separate logins. The writer '
         'can write. The dashboard and the assistant can only read.',
         {'i': 's7', 'r': [64, 310, 570, 66]})],
  'own': 'Azure is the front door, my program is the checker, and Neon is the notebook that also does the maths.',
  'terms': [('Azure IoT Hub', 'Microsoft’s front door for device messages'),
            ('Ingest', 'Taking data in'),
            ('PostgreSQL / Neon', 'The database / the company that hosts it'),
            ('SQL', 'The language used to ask a database'),
            ('Availability', 'Share of the time that the machine was not down'),
            ('MTTR', 'Mean time to repair: average time to get running again')],
  'qa': [('Why are the KPIs in the database and not in the dashboard?',
          'So there is only one definition. The dashboard and the assistant both use the same SQL, so they always give the same number, and anyone can check the formula.')],
  'notes': 'In the cloud there are three parts.\n'
           'Azure IoT Hub receives the messages. The real cell and the simulator are two separate devices, each with its own key.\n'
           'Then a small Python program checks each message and saves it once. If a message comes twice, it is not counted twice.\n'
           'The database is Neon, which is PostgreSQL. It also calculates the results: availability, repair time, cycle time and pass ratio. All of these are written in SQL, in one place, so anyone '
           'can check them.\n'
           'An event takes about one and a half seconds from the laptop to the database. No event was missing.'},
 {'t': 'Layer 5: Application',
  'big': 'What people actually see',
  'b': [('The top floor. All the work below is for this: helping a person understand the machine fast. There are two ways in.', {'d': 'layers', 'k': 5, 'p': {}}),
        ('The first is the Grafana dashboard. Grafana is a tool that draws charts from a database. Start with the top row. These are the results: availability, good cycles, failed cycles, average '
         'time.',
         {'i': 's8', 'r': [64, 132, 450, 60]}),
        ('Next, the coloured bar. This is the machine’s day as a ribbon. Green is working, blue is waiting, red is broken. You do not need to read anything. You can see the trouble.',
         {'i': 's8', 'r': [64, 190, 450, 42]}),
        ('Below are the bars for each cycle. Two green bars are the two good cycles, 82 seconds each. The three red bars are failed cycles. All three have the same fault, number 3. That is a '
         'pattern, and before this project nobody could see it.',
         {'i': 's8', 'r': [64, 290, 450, 82]}),
        ('The second way is the AI assistant. You type a question in normal English: why did cycle 7 fail?', {'d': 'ai', 'k': 1, 'p': {}}),
        ('The assistant does not guess. It uses one of seven small tools to look in your database. Think of the tools as a menu. It can only order what is on the menu. This connection is called an '
         'MCP server.',
         {'d': 'ai', 'k': 2, 'p': {}}),
        ('It finds the real rows and explains them. The robot said, I placed the wafer. But the carrier sensor never saw it. The PLC waited 5 seconds, then stopped with fault 3. The cell was down '
         'for 29 seconds.',
         {'d': 'ai', 'k': 3, 'p': {}}),
        ('Now you type, start the conveyor. Nothing on the menu can do that. Every tool only reads. So it is not just a polite AI saying no. It has no hands.', {'d': 'ai', 'k': 4, 'p': {}})],
  'own': 'The dashboard lets you see the problem. The assistant lets you ask why. Neither one can move anything.',
  'terms': [('Dashboard', 'A screen of live charts'),
            ('Grafana', 'The tool that draws them'),
            ('MCP server', 'Model Context Protocol: a fixed menu of tools an AI may use'),
            ('Read-only login', 'A database account that can look but not change')],
  'qa': [('What if the AI makes something up?',
          'It looks up the stored rows with its tools, and the event numbers let me check every answer. In my test of 30 questions, all 30 were correct. But it was one model and one run, and the '
          'same model wrote the questions, so I do not claim it is always right.')],
  'notes': 'On the left is the Grafana dashboard with real data from yesterday. Green is a good cycle. Red means the cell was down. A supervisor can see the problem in a few seconds.\n'
           'On the right is the AI assistant. You can ask, “Why did this cycle fail?” It answers from the saved data.\n'
           'If you ask it to start the conveyor, it cannot, because it has only read-only tools.\n'
           'Now let me show you all of this working.'},
 {'t': 'Demo',
  'big': 'Reading the demo video like an expert',
  'b': [('Slide nine is your demo. One click plays the video. It has no sound, so you are the voice. Let us walk through what is on the screen, so that nothing surprises you.',
         {'i': 's9', 'r': None}),
        ('First window, the simulator. The word start was typed here. Under it, you see the pretend cell working. M1 Pro picks a wafer. Nothing real is moving.',
         {'i': 'seg0', 'r': [0, 90, 680, 290]}),
        ('Second window, your edge program. It looks scary, but it is easy. Each line with a number sign is one event. Number 69 is an inspection, and the result is pass, blue. That is the first '
         'wafer.',
         {'i': 'seg1', 'r': [0, 166, 960, 30]}),
        ('Number 76 is also an inspection. This time the result is reject, green. That is the second wafer.', {'i': 'seg1', 'r': [0, 393, 960, 32]}),
        ('The lines that start with edge are a small health report. MQTT up means connected to Azure. Outbox pending zero means nothing is waiting. Everything was confirmed.',
         {'i': 'seg1', 'r': [0, 322, 960, 15]}),
        ('Third window, the cloud checker. Inserted means new rows saved in the database. Look at the last number on each line. That is how many seconds it took from your laptop to the database. '
         'Here it is mostly one to two seconds.',
         {'i': 'seg2', 'r': [0, 90, 960, 190]}),
        ('Then Grafana. One good cycle, 45 seconds, one wafer passed, one rejected. It is 45 and not 82 because the pretend robot jobs are shorter than the real ones. The conveyor times are about '
         'the same.',
         {'i': 'seg3', 'r': [0, 0, 960, 145]}),
        ('Now a second start, but the yellow rack is empty. So the PLC gives fault 2, no wafer. This is done to show you a fault travelling through the whole system.',
         {'i': 'seg4', 'r': [0, 370, 960, 60]}),
        ('And here it is in red on the dashboard. You may notice that cycles faulted still says zero. That is correct. The rack was empty, so no cycle had started. It is counted as down time, not as '
         'a failed cycle.',
         {'i': 'seg5', 'r': [0, 130, 960, 100]}),
        ('Then the assistant explains real cycle 7. Read the table from top to bottom. Cycle starts. Robot says done. Five seconds pass with no wafer seen. Fault 3. Then reset.',
         {'i': 'seg7', 'r': [0, 160, 960, 280]}),
        ('And the ending: start the conveyor. It says, I can’t. Let the class read it for a second. Then wait for the video to finish, and click once to go on.',
         {'i': 'seg9', 'r': [0, 20, 960, 310]})],
  'own': 'One START goes from the simulator, to my laptop, to the cloud, to the dashboard, to the answer.',
  'terms': [('#69, #76', 'Event numbers'),
            ('published / acked', 'Sent / confirmed by Azure'),
            ('outbox pending 0', 'Nothing is waiting to be sent'),
            ('edge->db', 'Seconds from the laptop to the database'),
            ('duplicates 20', 'Old messages that Azure sent again; the checker recognised and ignored them')],
  'qa': [('Is this demo real or prepared?',
          'It is a real recording of the full system running on December 1, with the cell simulator as the source. I only cut the waiting time. The question about cycle 7 uses real bench data.')],
  'notes': 'This is a recording of the full system from last night. I cut the waiting time. Let me play it.\n'
           '0:00  I type “start” in the simulator. It acts like the real PLC, so the cycle begins.\n'
           '0:14  This is my edge program. It reads the PLC with Modbus. Each line with a number sign is one event, like a wafer start or a camera result. The first wafer passes, and the second one '
           'is rejected. Each event is saved on the laptop, then sent to Azure with MQTT. “Pending zero” means Azure has confirmed everything.\n'
           '0:46  This is the cloud side. It saves each event in the database, usually in one to two seconds.\n'
           '0:58  Here is the dashboard. One good cycle, 45 seconds, one wafer passed and one rejected.\n'
           '1:10  Now I start again, but the rack is empty. The PLC gives fault 2.\n'
           '1:18  The same fault shows on the dashboard in red.\n'
           '1:30  Now I ask why real cycle 7 failed. It reads the saved events. The robot said it placed the wafer, but the sensor never saw it. The cell was down for 29 seconds.\n'
           '1:50  It also says what the data cannot tell us.\n'
           '1:58  Last, I say “start the conveyor.” It says no, because it can only read.'},
 {'t': 'Results',
  'big': 'What each number means',
  'b': [('Slide ten is six numbers. Do not just read them. Give each one a meaning.', {'i': 's10', 'r': None}),
        ('14 starts. On two days, the real cell was started 14 times while you were watching. 2 finished completely. 11 ended in a fault. 1 was cut off, because the recording stopped.',
         {'i': 's10', 'r': [64, 135, 275, 104]}),
        ('Do not be shy about the 11 faults. Your project does not run the cell, it watches it. A recorder that caught 11 faults is a recorder that works.',
         {'d': 'quote', 'k': 0, 'p': {'text': '“My system watches the cell. It does not run it.”'}}),
        ('82 seconds is the time for one complete cycle of two wafers. It happened twice, and the two times were almost the same.', {'i': 's10', 'r': [345, 135, 275, 104]}),
        ('1.4 seconds is the time for an event to go from the laptop, through Azure, into the database. For a history and a dashboard, that is fast enough.', {'i': 's10', 'r': [628, 135, 280, 104]}),
        ('Zero lost. Every event has a number: 1, 2, 3, and so on. If one was missing, there would be a hole in the numbers. There are no holes. That is how you know.',
         {'i': 's10', 'r': [64, 262, 275, 104]}),
        ('79.3 percent availability. In that two hour window, the cell was down for about one fifth of the time. Each stop took about one minute to fix.', {'i': 's10', 'r': [345, 262, 275, 104]}),
        ('Careful here. Slide eight shows 82 percent, and your paper says 74.4 percent. They are all right. They cover different time windows. Availability always depends on which hours you look at.',
         {'d': 'kpi', 'k': 5, 'p': {}}),
        ('And the last zero. Your program wrote nothing to the PLC. That is the promise you made on slide two, and here is the proof.', {'i': 's10', 'r': [628, 262, 280, 104]})],
  'own': 'I watched 14 real starts, lost no data, and never touched the machine.',
  'terms': [('missing_seqs = 0', 'No holes in the event numbers'), ('UTC', 'World time; the lab is 7 hours behind it'), ('Packet capture', 'A recording of the network traffic')],
  'qa': [('Why is availability different on slide 8, here, and in the paper?',
          'They use the same formula over different time windows: 25 minutes on slide 8, two hours here, and the 73-minute session in the paper.')],
  'notes': 'These results are from the real cell. 14 starts, and two full cycles of 82 seconds each. Each full cycle had one good wafer and one rejected wafer.\n'
           'Events reached the cloud in about one and a half seconds, and none were lost.\n'
           'In a two-hour window, availability was 79 percent, and the average repair time was about one minute.\n'
           'And my system sent zero writes to the PLC.'},
 {'t': 'Challenges and lessons',
  'big': 'What went wrong, and why that is good',
  'b': [('Professors love this slide, because it shows that you did the real work. There are four short stories.', {'i': 's11', 'r': None}),
        ('Story one, fault 3. Robot one puts the wafer in the carrier, but sometimes the wafer stays on the edge of the pocket. It does not drop in. So the sensor cannot see it, and the cell stops.',
         {'d': 'fault3', 'k': 2, 'p': {}}),
        ('On December 1 this happened in 4 of 10 starts. With the same code and the same positions, it also worked twice. You did not find the cause, and you say so. That is good engineering. Do not '
         'guess.',
         {'i': 's11', 'r': [64, 160, 832, 60]}),
        ('Story two, reset in the middle of a pick. Robot one was getting a wafer when somebody reset the cell. The PLC still believed the robot was holding a wafer. So next time it said, place it, '
         'when there was nothing there. The screen showed only a number, fault 6. Your history showed the whole story.',
         {'i': 's11', 'r': [64, 220, 832, 40]}),
        ('Story three. A second program connected to the robot’s own port, just to check it. The robot dropped its first connection, and the cell stopped. It is like a phone that can only hold one '
         'call. The lesson: read only the PLC, and leave the robots alone.',
         {'d': 'phone', 'k': 2, 'p': {}}),
        ('Story four, the free plan. Azure’s free plan allows 8,000 messages a day. Reading ten times a second would use that up in less than 14 minutes. So you send events, not every reading.',
         {'d': 'edge', 'k': 1, 'p': {}}),
        ('This is also your main lesson about IIoT. Send meaning, not raw numbers. It is cheaper, and people can understand it.', {'i': 's11', 'r': [64, 300, 832, 28]})],
  'own': 'The real machine was harder than the software. My lesson: send events, not raw data, and do not guess a cause.',
  'terms': [('Intermittent', 'It happens sometimes, not always'), ('Port', 'A numbered door on a device for network connections'), ('Heartbeat', 'A small “I am alive” message every 60 seconds')],
  'qa': [('So what causes fault 3?',
          'I do not know yet, and I do not want to guess. The data shows that it always happens at the same step, right after the robot places the wafer. The next step is more cycles and a close '
          'look at the pocket and the sensor.')],
  'notes': 'The hardest part was the real machine, not the software.\n'
           'In 4 of 10 starts yesterday, the wafer did not sit correctly in the carrier, and the cell stopped with fault 3. I did not find the cause. But now we can count it and see when it '
           'happens.\n'
           'I also learned not to connect to a robot that another program is using. It broke the connection and stopped the cell. So my system reads only the PLC.\n'
           'My main lesson: send events, not raw data. It is cheaper and much easier to understand.'},
 {'t': 'Conclusion',
  'big': 'End strong in 30 seconds',
  'b': [('The last content slide. Keep it short. Repeat your main idea: the cell now has a memory, and you can ask it questions.', {'i': 's12', 'r': [60, 84, 720, 104]}),
        ('Remember the whiteboard from lesson two? The machine still wipes its whiteboard. But now everything is in the notebook first.', {'d': 'memory', 'k': 3, 'p': {}}),
        ('Next step one is the network. Modbus has no password. Anyone on the same network could talk to the PLC. So put a firewall in front of it. A firewall is like a guard with a guest list. Your '
         'edge may only read, and the cell’s own programs may do their job. Nobody else gets in.',
         {'d': 'wall', 'k': 2, 'p': {}}),
        ('Next step two is alerts. Today, somebody has to look at the dashboard. Next, the system should send a message by itself when the cell goes down. And with more cycles, you can look for what '
         'fault 3 has in common.',
         {'i': 's12', 'r': [488, 198, 410, 142]}),
        ('Both steps are small and realistic. That is what a good future work slide should be.', {'i': 's12', 'r': None})],
  'own': 'The cell now has a memory you can ask. Next: a guard at the door, and automatic alerts.',
  'terms': [('Firewall', 'A guard with a guest list for network traffic'),
            ('Segment the LAN', 'Split the network so that only a few devices can reach the PLC'),
            ('Alert', 'A message sent automatically when something goes wrong')],
  'qa': [('Can this work on another machine?',
          'The idea, yes. Any PLC that offers Modbus can be read this way. I would have to write a new list of registers and new rules for what counts as an event. I have tested it on one cell '
          'only.')],
  'notes': 'To finish: the cell now has a memory, and you can ask it questions. All five layers work from end to end on the real cell.\n'
           'I have two next steps. First, put the PLC behind a firewall, because Modbus has no password. Second, send an alert when the cell goes down, and study fault 3 with more data.'},
 {'t': 'Questions',
  'big': 'Staying calm in questions',
  'b': [('The last slide. Say thank you, then stop talking and smile. Leave this slide on the screen. It shows the link to your code.', {'i': 's13', 'r': None}),
        ('If you get a question, take one breath. Then find the floor. Almost every question is about one of the five floors. Is it about the machine, the network, the laptop, the cloud, or the '
         'screens?',
         {'d': 'layers', 'k': 6, 'p': {}}),
        ('If you do not know the answer, say: I have not tested that, but I would check it this way. That is a strong answer. A wrong guess is a weak one.',
         {'d': 'quote', 'k': 0, 'p': {'text': '“I have not tested that, but I would check it this way…”'}}),
        ('Let us finish with the whole project in six sentences. The cell’s history was wiped every cycle. My laptop reads the PLC ten times a second, and never writes. It turns the numbers into '
         'events and keeps them safe. It sends them to Azure, and they are saved in a database. A dashboard shows them, and an assistant explains them. I tested it on the real cell, and no event was '
         'lost.',
         {'d': 'layers', 'k': 7, 'p': {}}),
        ('If you can say those six sentences without looking, you are ready. You built this. Good luck!', {'i': 's13', 'r': None})],
  'own': 'Find the floor, then answer. If I do not know, I say how I would check.',
  'terms': [('The five floors', 'Machine, network, laptop, cloud, screens')],
  'qa': [('Try it: explain the whole project in one minute.',
          'The cell’s history was wiped every cycle. My laptop reads the PLC ten times a second and never writes. It turns numbers into events and keeps them safe. It sends them to Azure, and they '
          'are saved in a database. A dashboard shows them and an assistant explains them. I tested it on the real cell and no event was lost.')],
  'notes': 'Thank you. I am happy to take your questions.'}]
