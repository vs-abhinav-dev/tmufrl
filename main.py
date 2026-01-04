from time import sleep
import gymnasium as gym
from tmufrl import GameInstanceManager
manager = GameInstanceManager(tmi_port=8477)
manager.launch_game()
for i in range(0, 5):
    sleep(1)
    print(5-i)
manager.close_game()

# Specify the path to the map you want the agent to play
env = gym.make("Trackmania-v0", manager=manager,
               map_path="My Challenges/VeryCoolTrack")

# recommended to greyscale the images, just use this gym wrapper
# env = GrayScaleObservation(env)
