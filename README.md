# Power Timer
![Downloads](https://img.shields.io/github/downloads/Bennysapps/Power-Timer/total)
A simple, lightweight shutdown and restart timer for Ubuntu GNOME by **Bennysapps**.

Choose a day and time, or start a countdown. Close the window and the timer keeps running. Reopen Power Timer to check the time left or cancel.

## Screenshots

<p align="center">
  <img src="https://github.com/user-attachments/assets/8f75cf6f-3d30-4435-8e2a-658290e6a135" width="32%" alt="Scheduled shutdown">
  <img src="https://github.com/user-attachments/assets/bb9d71f3-a2bb-4322-9afc-9ef4061f1b81" width="32%" alt="Countdown timer">
  <img src="https://github.com/user-attachments/assets/38553dfb-43f7-4545-89f0-7a8439ff9c68" width="32%" alt="Restart confirmation">
</p>


## Install on Ubuntu

Download the **.deb** file from [Releases](https://github.com/Bennysapps/Power-Timer/releases). Open it with App Centre, or run these commands in a terminal if you saved it in Downloads.

```bash
cd ~/Downloads
sudo apt install ./power-timer-gnome_1.0.0_all.deb
```

Search for **Power Timer** in Applications. To try it safely, choose **Test notification**, set a one-minute countdown and start the timer.

## Scheduling

- Set one timer at a time. Choose once, daily, weekdays or weekly for calendar schedules.
- Power Timer sends a warning five minutes beforehand, or immediately for shorter timers. Notification settings can affect whether you see it.
- The top-bar countdown requires AppIndicator support.
- Stay signed in and keep the computer awake. Future timers resume at login. Missed runs are skipped.
- Save your work before shutdown or restart. Unsaved changes may be lost. System permissions or other applications can block the action.

## Build from source

Run `sh build.sh` from this folder on Ubuntu. The app uses Python 3, GTK 4 and libadwaita. Package dependencies are listed in `pkg/DEBIAN/control`.

To run the checks with those dependencies installed, extract the built package in a fresh checkout and run the test script. The tests simulate power actions.

```bash
dpkg-deb -x power-timer-gnome_1.0.0_all.deb unpack
/usr/bin/python3 check.py
```
