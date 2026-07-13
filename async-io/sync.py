from kitchenkit import *
from kitchenkit.prep import cook, microwave

def launch_prep():
    put_on_apron()
    meatloaf = microwave(Meatloaf())
    pasta = cook(Pasta())
    serve_food(meatloaf, pasta)

if __name__ == "__main__":
    launch_prep()
