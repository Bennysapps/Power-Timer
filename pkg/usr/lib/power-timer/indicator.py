import sys, subprocess, gi
gi.require_version('Gtk','3.0')
gi.require_version('AyatanaAppIndicator3','0.1')
from gi.repository import Gtk, GLib, AyatanaAppIndicator3 as Ayatana

indicator = Ayatana.Indicator.new('power-timer', 'alarm-symbolic', Ayatana.IndicatorCategory.APPLICATION_STATUS)
menu = Gtk.Menu()
for title, args in [('Open Power Timer', []), ('Cancel timer', ['--cancel'])]:
    item = Gtk.MenuItem(label=title)
    item.connect('activate', lambda _, a=args: subprocess.Popen(['/usr/bin/power-timer'] + a))
    menu.append(item)
menu.show_all()
indicator.set_menu(menu)
indicator.set_status(Ayatana.IndicatorStatus.ACTIVE)
def read(stream, condition):
    line = stream.readline()
    if not line:
        Gtk.main_quit()
        return False
    indicator.set_label(line.strip(), '00h 00m')
    return True
GLib.io_add_watch(sys.stdin, GLib.PRIORITY_DEFAULT, GLib.IO_IN | GLib.IO_HUP, read)
Gtk.main()
