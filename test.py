from lerobot.robots.so_follower import SO101Follower, SO101FollowerConfig

# Määritetään robotin USB-portti
config = SO101FollowerConfig(
    port="COM4",
    id="my_follower"
)

# Yhdistetään robottiin
robot = SO101Follower(config)
robot.connect()

try:
    # Luetaan robotin nykyinen asento
    observation = robot.get_observation()
    print(observation)

finally:
    robot.disconnect()


#python test.py