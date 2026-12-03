# EXAMPLE COURSE. It uses every ready-made drawing once. Replace COURSE and L with the real lessons.
def i(name, *box): return {'i': name, 'r': list(box) or None}      # close-up of img/name.png; box = x, y, w, h on a 960 x 540 canvas
def d(scene, step=0, **p): return {'d': scene, 'k': step, 'p': p}   # a drawing at a step; keep p the same between beats so it animates

COURSE = dict(
    title='Example: how to bake bread', unit='Lesson', out='Example lessons.html',
    voice='Microsoft Zira', rate=-1,                                # rate -10 to 10; -1 is calm
    say={'CO2': 'C, O, 2', 'pH': 'P, H'},                           # how the voice should say short forms
    notes_title='My notes',
    sources=[])                                                     # files and folders the tutor may use, for example [r'C:\my project\src', r'C:\my project\report.pdf']

FL = dict(title='From flour to bread', boxes=[['Mix', 'flour, water, yeast, salt'], ['Rise', 'wait one hour'], ['Bake', '220 degrees']],
          notes=['', 'Everything goes into one bowl', 'Gas makes the dough grow', 'Heat fixes the shape'])
CD = dict(title='A timer in code', code=['minutes = 60', 'while minutes > 0:', '    wait_one_minute()', '    minutes = minutes - 1', 'print("Bake now")'], focus=[[1], [2, 3, 4], [5]])
L = [
 dict(t='The big picture', big='What is bread, really?', b=[
   ("Bread looks complicated, but it is only three steps. Let us look at them one at a time.", d('flow', 0, **FL)),
   ("First you mix everything in one bowl.", d('flow', 1, **FL)),
   ("Then you wait. Tiny living things called yeast make gas, CO2, and the dough grows.", d('flow', 2, **FL)),
   ("Last, the oven fixes the shape.", d('flow', 3, **FL)),
   ("Here are the hard words and what they are like.", d('analogy', 0, title='Hard words, everyday things', rows=[['Yeast', 'tiny balloon blowers'], ['Gluten', 'a stretchy net'], ['Proofing', 'a nap for the dough']])),
   ("The layers of knowledge go from the bottom up.", d('stack', 0, title='What you need to know', layers=[['Ingredients', 'what goes in'], ['Time', 'how long to wait'], ['Heat', 'how hot and how long']])),
   ("Good dough and bad dough are easy to tell apart.", d('compare', 0, title='Is it ready?', good='left', left=['Ready', ['Doubled in size', 'Springs back slowly']], right=['Not ready', ['Still small', 'Tears when pulled']])),
   ("So there is one question to ask before the oven.", d('branch', 0, title='Before the oven', q='Did it double in size?', yes='Bake it now', no='Wait 20 more minutes')),
  ], own='Bread is mix, wait, bake. The waiting is what makes it light.',
  terms=[('Yeast', 'Tiny living things that make gas'), ('Proofing', 'Letting the dough rise')],
  qa=[('Why does dough grow?', 'Yeast eats sugar and makes gas. The stretchy gluten net holds the gas in.')],
  notes='Optional. Put speaking notes, a story, or an exam tip here.'),
 dict(t='Numbers and time', big='How long, how hot?', b=[
   ("The day goes like this.", d('timeline', 0, title='One baking day', events=[['9:00', 'Mix'], ['9:15', 'Rest'], ['10:15', 'Shape'], ['11:00', 'Bake'], ['11:40', 'Cool']])),
   ("Most of the time you only wait.", d('ribbon', 0, title='Where the time goes', parts=[['Work', 20, 'blue'], ['Wait', 100, 'green'], ['Bake', 40, 'red']], lines=['You work for only 20 minutes'])),
   ("Bakers count water against flour.", d('formula', 2, title='Hydration', formula='Hydration = water ÷ flour', lines=['Example: 350 g water, 500 g flour', '350 ÷ 500 = 70 percent'])),
   ("Seventy percent is a good start.", d('number', 1, number='70%', label='hydration', meaning='Wet enough to be light, dry enough to handle')),
   ("Different breads use different amounts.", d('bars', 0, title='Hydration by bread', unit='%', bars=[['Bagel', 55], ['Sandwich', 65], ['Ciabatta', 80, 'gold']])),
   ("A timer is a small loop.", d('code', 2, **CD)),
   ("Bakers repeat the same loop every day.", d('loop', 0, title='Getting better', steps=['Bake', 'Taste', 'Write it down', 'Change one thing'], middle='one change at a time')),
   ("Many recipes, few rules.", d('funnel', 0, title='Do not learn recipes', inn='hundreds of recipes', middle='compare', out='three simple rules')),
   ("There are four things to remember.", d('cards', 0, title='Remember', cards=[['Weigh', 'Cups are not exact'], ['Wait', 'Size matters, not the clock'], ['Heat', 'Preheat the oven'], ['Cool', 'Cut it later']])),
   ("And one sentence to keep.", d('quote', 0, text='“Watch the dough, not the clock.”')),
  ], own='Weigh everything, and watch the dough, not the clock.',
  terms=[('Hydration', 'Water divided by flour')],
  qa=[('What is the hydration of 300 g water and 400 g flour?', '300 divided by 400 is 75 percent.')]),
]
