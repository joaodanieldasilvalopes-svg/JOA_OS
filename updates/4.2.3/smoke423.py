import gi,runpy,sys,subprocess as sp
from pathlib import Path
gi.require_version('Gtk','3.0')
from gi.repository import Gtk,GLib,Gdk
name=sys.argv[1];sys.argv=[name]+(['personal'] if name.endswith('rio-ui') else [])
seen=[]
def walk(w):
 yield w
 if isinstance(w,Gtk.Container):
  for c in w.get_children():yield from walk(c)
def inspect():
 w=next(w for w in Gtk.Window.list_toplevels() if w.get_visible())
 print(w.get_title(),w.get_size(),flush=True)
 if name.endswith('screen'):
  assert w.get_size().width==1280
  assert any(':' in l.get_text() for l in walk(w) if isinstance(l,Gtk.Label))
  sp.run(['xdotool','mousemove','154','172'],check=True)
  GLib.timeout_add(350,position,154,172)
 elif name.endswith('rio-ui'):
  assert sum('4K' in l.get_text() for l in walk(w) if isinstance(l,Gtk.Label))>=7
  for t in ('Joa','Joa-Dark'):
   theme=Gtk.IconTheme.new();theme.prepend_search_path(str(Path('extracted/usr/share/icons').resolve()));theme.set_custom_theme(t)
   for n in ('user-trash','user-trash-full','folder','rio-store'):
    path=theme.lookup_icon(n,48,0).get_filename()
    assert '/'+t+'/' in path,path
    assert theme.load_icon(n,48,0)
  seen.append(1);w.destroy()
 elif isinstance(w,Gtk.Dialog):seen.append(1);w.response(0)
 else:seen.append(1);w.destroy()
 return False
def white(x,y):
 im=Gdk.pixbuf_get_from_window(Gdk.get_default_root_window(),x,y,28,32)
 pixels=im.get_pixels()
 return sum(min(pixels[i:i+3])>235 for i in range(0,len(pixels)-3,im.get_n_channels()))
def position(x,y):
 n=white(x,y);print('white pointer pixels',x,y,n,flush=True);assert n>50
 if x==154:
  sp.run(['xdotool','mousemove','940','540'],check=True);GLib.timeout_add(350,position,940,540)
 else:
  assert white(154,172)<30
  seen.append(1);sp.run(['xdotool','mousedown','1','mousemove','940','390','mouseup','1'],check=True)
 return False
GLib.timeout_add(1200,inspect)
runpy.run_path(name,run_name='__main__')
assert seen
