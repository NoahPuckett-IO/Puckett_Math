# Theory check: relation menu for 'ring' gadgets is predicted to be matching-on-cycle (bijunctive).
# Count distinct relations from h=6 menu by F type to see which skeletons produced the non-affine ones.
import pickle, collections
menu = pickle.load(open('menu_h6_6.pkl','rb'))
by = collections.Counter()
for s,(edges,tc,lab) in menu.items():
    by[(len(edges), len(s))] += 1
print(sorted(by.items()))
