import os
path = os.path.expanduser('~/MatiHub/socialApp/public/index.html')
html = open(path, 'w')
html.write(open(os.path.expanduser('~/storage/downloads/index.html')).read())
html.close()
print('Done!')
