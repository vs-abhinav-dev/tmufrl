import gymnasium as gym
from tmufrl import GameInstanceManager
from gymnasium.wrappers import GrayscaleObservation
manager = GameInstanceManager(tmi_port=8477)
manager.launch_game()

# Specify the path to the map you want the agent to play
env = gym.make("Trackmania-v0", manager=manager,
               map_path="My Challenges/anya'strack")
env = GrayscaleObservation(env)

# Reset environment
obs, info = env.reset()

done = False
total_reward = 0

while not done:
    # Replace with your policy (e.g., random action)
    action = env.action_space.sample()

    # Step the environment
    obs, reward, terminated, truncated, info = env.step(action)

    total_reward += reward
    done = terminated or truncated

    if done:
        print(f"Episode finished! Total reward: {total_reward}")

env.close()
manager.close_game()  # Cleanly shut down the game instance
