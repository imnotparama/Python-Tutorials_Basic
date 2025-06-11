import random
from random import randint

#['BPF', 'LOG4', 'NV_MAGICCONST', 'RECIP_BPF', 'Random', 'SG_MAGICCONST', 'SystemRandom', 'TWOPI', '_ONE', '_Sequence',
#'__all__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__',
#'_accumulate', '_acos', '_bisect', '_ceil', '_cos', '_e', '_exp', '_fabs', '_floor', '_index', '_inst', '_isfinite',
# '_lgamma', '_log', '_log2', '_os', '_pi', '_random', '_repeat', '_sha512', '_sin', '_sqrt', '_test',
# '_test_generator', '_urandom', '_warn', 'betavariate', 'binomialvariate', 'choice', 'choices',
#'expovariate', 'gammavariate', 'gauss', 'getrandbits', 'getstate', 'lognormvariate', 'normalvariate', 'paretovariate',

low = 1
high = 6
options = ("Rock","Paper","Scissor")
#game = input("Rock.....Paper.....Scissor...... : ").upper()
#print(randint(low,high))
print(random.choice(options))

cards =["A","2","3","4","5","6","7","8","9","10","J","Q","K"]
random.shuffle(cards)
print(cards)
