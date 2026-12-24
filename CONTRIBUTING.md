
## Discussion

It's generally better to jump on the issue tracker and submit a issue before submitting a PR. I do like to hash out ideas with people rather then jumping straight to implementation. Such conversations often times help to dig down to deeper issues and ideas that are beneficial when exposed to the light of day.


## AI policy

AI assisted code dose not trump or excuse readability or simplicity. This codebase skirts or out right flys in the face of 
normal coding patterns. So more often then not AI will not suggest the right corse of action for this code base.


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


