list
creating list for different apps
playlist=["shape of you","nan ready","vaariyao","single"]  #spotify 
favorite_foods=["biriyani","pizza","burger","friedrice"]   #zomato
recent_locations=["home","airport","ground","work"]        #uber

print("spotify playlist:", playlist)
print("zomato:", favorite_foods)
print("uber:", recent_locations)

spotify playlist: ['shape of you', 'nan ready', 'vaariyao', 'single']
zomato: ['biriyani', 'pizza', 'burger', 'friedrice']
uber: ['home', 'airport', 'ground', 'work']


** Process exited - Return Code: 0 **

#list methods
playlist.append("oo antava")
print("after append", playlist)

spotify playlist: ['shape of you', 'nan ready', 'vaariyao', 'single']
after append ['shape of you', 'nan ready', 'vaariyao', 'single', 'oo antava']


** Process exited - Return Code: 0 **


playlist.insert(1,"song_new")
print("after insert", playlist)

spotify playlist: ['shape of you', 'nan ready', 'vaariyao', 'single']
after insert ['shape of you', 'song_new', 'nan ready', 'vaariyao', 'single']


** Process exited - Return Code: 0 **

playlist.remove("nan ready")
print("after removing", playlist)

spotify playlist: ['shape of you', 'nan ready', 'vaariyao', 'single']
after removing ['shape of you', 'vaariyao', 'single']


** Process exited - Return Code: 0 **

playlist.pop()
print("after pop", playlist)

spotify playlist: ['shape of you', 'nan ready', 'vaariyao', 'single']
after pop ['shape of you', 'nan ready', 'vaariyao']


** Process exited - Return Code: 0 **


playlist.reverse()
print("after reverse", playlist)

spotify playlist: ['shape of you', 'nan ready', 'vaariyao', 'single']
after reverse ['single', 'vaariyao', 'nan ready', 'shape of you']


** Process exited - Return Code: 0 **


print("count", playlist.count('single'))
spotify playlist: ['shape of you', 'nan ready', 'vaariyao', 'single']
count 1


** Process exited - Return Code: 0 **


---list slicing-- 
print ("top 2 songs", playlist[0:2])
spotify playlist: ['shape of you', 'nan ready', 'vaariyao', 'single']
top 2 songs ['shape of you', 'nan ready']


** Process exited - Return Code: 0 **
print ("top 2 songs", playlist[2:4])
spotify playlist: ['shape of you', 'nan ready', 'vaariyao', 'single']
top 2 songs ['vaariyao', 'single']


** Process exited - Return Code: 0 **
print("locations",recent_locations[-2:1])
uber: ['home', 'airport', 'ground', 'work']
uber ground


** Process exited - Return Code: 0 **
---
list iterations
for song in playlist:
    print("all songs:", playlist)
all songs: shape of you
all songs: nan ready
all songs: vaariyao
all songs: single


** Process exited - Return Code: 0 **
for song in playlist:
    print(song+ " by yesh")
shape of you by yesh
nan ready by yesh
vaariyao by yesh
single by yesh


** Process exited - Return Code: 0 **
    
    