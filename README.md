# the gilded rose

This is the usual gilded rose kata.  I got the python code from
 [Emily Bache's repo](https://github.com/emilybache/GildedRose-Refactoring-Kata) and 
added tests in pytest

## requirements

- python >= 3.6
- pytest
- black

start your virtual environment and then,
```
$ pip install -r requirements.txt
```

to run tests just: 

```
$ pytest
```
from the top directory

for Test, Commit, Revert:
```bash
$ ./tcr.sh My super cool commit message
```

See [Emily's README.md](https://github.com/emilybache/GildedRose-Refactoring-Kata/tree/main#gilded-rose-refactoring-kata) for more context and examples, but to quote her in short:

> ## How to use this Kata
> 
> The simplest way is to just clone the code and start hacking away improving the design. You'll want to look at the ["Gilded Rose Requirements"](https://github.com/emilybache/GildedRose-Refactoring-Kata/blob/main/GildedRoseRequirements.md) which explains what the code is for. I strongly advise you that you'll also need some tests if you want to make sure you don't break the code while you refactor.
> 
(Some starting unit tests have been added, using the PyTest framework. Thanks, [Eric](https://github.com/eric-s-s)!)
> 
> The idea of the exercise is to do some deliberate practice, and improve your skills at designing test cases and refactoring. The idea is not to re-write the code from scratch, but rather to practice taking small steps, running the tests often, and incrementally improving the design.

(While implementing the [Requirements](https://github.com/emilybache/GildedRose-Refactoring-Kata/blob/main/GildedRoseRequirements.md) above...)

Worth mentioning again: Remember that you are not allowed to modify the `item.py` file or its Class...