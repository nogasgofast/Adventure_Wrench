# Adventure Wrench 3.x
A 5e compatible, table top turn tracker.

A more detailed look:
[Adventure Wrench How-To](https://www.nogasgofast.net/adventure-wrench/)

## Download Here


## New Stuff

- A install badge in case you want to download the app from here 
- Version 3.1 release!!!
- Improved UI experience _Again_
- Fixed some typos and renamed things to make them more readable.

## Game Tracker
The Main window for this program is the game tracker. It keeps tabs on important information, notes and marks about the current encounter. It's clean and easy to see what is going on at a glance.  

Full stat blocks are hidden by default but can be seen on mouse roll-over. You can pull them up in separate window by double-clicking them.
[![roll over stat sheets](https://www.nogasgofast.net/wp-content/uploads/2026/05/Screenshot-From-2026-05-25-10-12-20.png)

## The Vault
The vault is a repository of all unique things that can be copied into the current game when needed. Think variants of a monster, trap, NPC, or boss. Or even lists of information like lore, background, or geography.
[![The Vault](https://www.nogasgofast.net/wp-content/uploads/2026/05/Screenshot-From-2026-05-25-10-05-55.png)]



## Install instructions

Linux users with flapak installed can access the application here:

[![Flathub Download](https://shields.io<package-name>)](https://flathub.org/en/apps/net.nogasgofast.adventure_wrench/install)

It's possible to prepare the application as a standalone app for windows and Linux. However at this time I am just doing Flathub releases. If there is any desire for stand-alone builds just let me know. 


## Python build instructions

This application requires at least python 3.10, all versions before that are untested.

On a local command line interface:
git clone the project to a local folder.

Optionally create a virtual environment and make sure it's activated.

cd src/
pip install -r requirements.txt

Then to run the application:
python main.py


## creating binary distributions

First you have to build the application as stated in python install instructions.
Then you can do the following:
pip install cx_Freeze
Make sure to read how cx_Freeze works and is used. Might be important info.

cd src/

Then do one of the following or make a new setup.py for your distribution.

python linux-setup.py build
or
python windows-setup.py build

The distribution will be in a build/ folder.


## Questions
If you have any questions please pop them into the [Issues tracker on github](https://github.com/nogasgofast/Adventure_Wrench/issues)
