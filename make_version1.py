# Builds "Neptune Shooter Version 1" (version1/index.html) from index.html:
# the same game, but Story Mode goes straight to Neptune and Oceania can't be reached.
s = open('index.html').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
rep('<title>Neptune Shooter</title>', '<title>Neptune Shooter Version 1</title>')
rep('<h1>NEPTUNE SHOOTER</h1>', '<h1>NEPTUNE SHOOTER</h1>\n    <p style="margin-top:-8px;letter-spacing:4px;opacity:.75">VERSION 1</p>')
rep('Explore huge mazes that never change and uncover their secrets. Choose a world: Neptune or Oceania.',
    "Explore a huge maze that never changes and uncover Neptune's secrets.")
rep('<div class="mode"><button id="goOceania" class="sea">', '<div class="mode" hidden><button id="goOceania" class="sea">')
rep("$('goStory').onclick = () => { $('start').hidden = true; $('worlds').hidden = false; $('goNeptune').focus(); };",
    "$('goStory').onclick = () => { world = 'neptune'; $('start').hidden = true; startMode('story'); };")
rep("$('goOceania').onclick = () => { world = 'oceania';", "$('goOceania').onclick = () => { world = 'neptune';")
open('version1/index.html', 'w').write(s)
print('wrote version1/index.html')
