# wake-on-monitor-return

Wakes a blanked GNOME session when a monitor with a built-in KVM switch comes
back to this machine.

## The problem

A monitor with a built-in KVM hands its USB hub, and so the keyboard and
mouse, to the computer it is showing. GNOME stops sending a signal when it
blanks the screen, and waits for a key press to start again. After the
monitor has been showing another computer, the two wait for each other: the
monitor shows "no signal", and no key press reaches this machine.

Found with an MSI MPG 274URDFW E16M.

## What this does

When the monitor turns back to an input it briefly drops and restores the
connection, which Linux reports as a display hotplug event. This service
listens for that event and, if the screen saver is active, ends it. The
signal returns, and the monitor then attaches its USB hub here again.

It runs in your own session, needs no root access, and does nothing unless
the screen saver is active.

## Use

    systemctl --user enable --now wake-on-monitor-return.service

To see what it has done:

    journalctl --user -u wake-on-monitor-return.service

To turn it off:

    systemctl --user disable --now wake-on-monitor-return.service

## Does your monitor send the event?

Run this, then switch the monitor away from this machine and back:

    udevadm monitor --kernel --subsystem-match=drm --property

If no block with `HOTPLUG=1` appears, this service cannot help.

## Caveat

If your monitor sends hotplug events unprompted while it has no signal, for
instance when scanning its inputs, this service wakes the screen each time,
and the screen will not stay blanked. Check, especially with an OLED panel:
leave the machine alone and see that the screen stays dark once blanked.

It uses GNOME's screen saver interface, so it is for GNOME only.
