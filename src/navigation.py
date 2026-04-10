import time

def move_agent(env, path):
    for step in path:
        print("Moving to:", step)
        time.sleep(0.3)