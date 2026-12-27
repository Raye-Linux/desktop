# powerdevil

Ubuntu's powerdevil 4:6.6.7-0ubuntu0.1 with two patches.

With "lock before the screen turns off" on, KDE's daemon locked for the
Turn Off Screen key and for requests from outside, not when the screen
turned off by itself after idle. The patch adds that case. It uses the
minutes of each power state, and "never" and videos stay as they are.

A setting cannot do it: the lock screen's own timer (Autolock) has one time
for mains, battery and low battery.

A newer powerdevil of Ubuntu without this patch brings the fault back.
KDE's development version did not have the fix on 24 December 2026.

The second patch keeps an outside screen at 10 % brightness or more: its own
buttons cannot undo KDE's dimming, and 0 is nearly black.

Test: in a virtual machine, `modprobe test_power` gives real power states;
watch /sys/class/drm/*/dpms and LockedHint of the session.
