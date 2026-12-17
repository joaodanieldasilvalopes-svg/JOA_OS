import sys,gi,runpy
from pathlib import Path
gi.require_version('Gtk','3.0')
from gi.repository import Gtk,GLib
name=sys.argv[1]
sys.argv=[name]
shown=[]
def visit():
 windows=[w for w in Gtk.Window.list_toplevels() if w.get_visible()]
 for w in windows:
  shown.append(w.get_title());print(w.get_title(),w.get_size(),flush=True)
  if name.endswith('screen'):
   assert w.get_size().width>=1000
   def find(x):
    if isinstance(x,Gtk.Label):yield x.get_text()
    if isinstance(x,Gtk.Container):
     for c in x.get_children():yield from find(c)
   assert any(':' in s for s in find(w))
  if isinstance(w,Gtk.Dialog):w.response(0)
  elif name.endswith('screen'):w.close()
  else:w.destroy()
 return False
GLib.timeout_add(1100,visit)
runpy.run_path(name,run_name='__main__')
assert shown
