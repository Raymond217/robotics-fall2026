# Autosaved RL pendulum responses

- Name: Raymond Zhang
- Student ID/email: 23924106
- Section: robotics

## Reflective check-ins

### action_demo_takeaway

If the action menu does not include 0, the agent cannot choose to stop pushing or let the cart coast. It must always apply force to the left or right, which can cause unnecessary movement and make it harder to keep the pole balanced.

### algorithm_policy_map_texture

The blockier map is because the Q-table stores separate values for each individual state and action, instead of sharing information between similar states. This makes the map look less smooth than the DQN map.

### algorithm_table_size

**Choice:** It has 8 times as many rows

### background_design_parts

I noticed that changing the reward function affected how well the agent balanced the pole. Adding an alive bonus improved balancing from 7% to 16%, but a larger bonus reduced it to 12%. This shows that earning more reward does not always mean the agent is learning the best behavior. The agent needs a balanced reward that encourages survival and keeping the pole upright.

### ethical_observation_vs_reward

I noticed that simply giving the agent information about the animal does not mean it will avoid it. The agent needs a reward penalty or an episode-ending rule for contact. This shows that what an AI can observe is different from what it is taught to value

### evaluation_replay_curve_DQN_170

The replay showed that the agent balanced the pole for 107 steps before falling. The training graph showed an average CartPole score of 211.6 steps and a best score of 300 steps. This means the replay performed below the training average, showing that the agent learned to balance but was not completely consistent.

### evaluation_replay_curve_Q-learning_120

The replay showed that the agent balanced the pole for 84 steps before falling. The training graph showed an average CartPole score of 58.1 steps and a best score of 229 steps. The replay performed better than the training average, but it did not reach the 100-step mission goal.

### evaluation_replay_curve_Q-learning_500

Late in training, the agent's average CartPole score was 83.45, with a best score of 300. In the replay, the agent balanced for 61 steps before falling. The replay performed below the training average.

### observation_demo_takeaway

My second and third runs balanced the longest, lasting 180 out of 300 steps. Extra observations can help Q-learning by giving the agent more information about the pole's movement. However, they can also hurt learning because more observations create more possible states, making it harder for the agent to learn the best actions within the same training time.

### pendulum_state_variables

The pole angle (θ) tells me which direction the pole is leaning, and the pole angular velocity (θ̇) tells me whether it is still rotating and how fast.

### policy_map_reading_DQN_170

In the region where the pole leans to the right, the agent prefers pushing the cart to the right (+10). This shows that the DQN learned to choose a force based on the pole's position to help maintain balance.

### policy_map_reading_Q-learning_120

The preferred push shows which direction the agent chooses based on the situation it observes. The state value shows how useful that situation is for earning future rewards. This demonstrates that the agent learned to adjust its force based on the cart's position and the pole's movement.

### policy_map_reading_Q-learning_500

In the region where pole angle is positive, meaning the pole is leaning to the right, the agent prefers a positive force (+10), pushing the cart to the right.

### reward_abs_angle

A signed pole angle would reward one side and punish the other, but absolute value treats both sides equally by turning the angle into a positive distance from zero, punishing the pole for leaning either left or right.

### reward_demo_objective

The reward function made balancing the pole more valuable, while spinning the pole was not rewarded. The agent learned to keep the pole upright and reduce its rotation because those behaviors gave it better rewards.

## Mission explanations

### mission_1

**Reward:** I chose this reward function because I wanted the agent to stay alive, keep the pole upright, and avoid moving too far from the center. Rewarding survival encourages the agent to balance longer, while the penalties discourage excessive pole rotation and cart movement. This helped the agent survive for 118 steps.

**Observation:** I chose cart position, cart velocity, pole angle, and pole angular velocity because each observation provides important information. Cart position shows where the cart is, cart velocity shows how fast it moves, pole angle shows which direction the pole leans, and pole angular velocity shows how fast it rotates. Together, they help the agent make better decisions.

**Action:** I chose three actions: push left (-10), do nothing (0), and push right (+10). These actions allow the agent to move in either direction or stop applying force when needed. Having three choices gives the agent more flexibility to keep the pole balanced.

**Policy Map:** The preferred push shows which direction the agent learned to move the cart in different situations. For example, when the pole leans right, the agent may prefer pushing right to move the cart underneath it. The state value indicates how useful or promising that situation is for earning future rewards. Together, the policy maps show that the agent learned to choose actions based on the pole's position and movement to maintain balance.

### mission_2

**Reward:** I chose a reward function that encourages the agent to keep the pole upright, stay alive, and keep the cart near the center. I also penalized excessive pole rotation and cart movement. Since this mission focuses on centered balancing, I wanted the agent to balance the pole without moving too far from the middle of the track.

**Observation:** I chose cart position, cart velocity, pole angle, pole angular velocity, sin(theta), and cos(theta). These observations help the agent understand the cart's location and movement and the pole's leaning direction and rotation. Sin(theta) and cos(theta) provide additional information about the pole's angle, helping the DQN recognize different balancing situations.

**Action:** I chose three actions: left push (-10), no push (0), and right push (+10). These give the agent flexibility to correct the pole's balance in either direction or stop applying force when necessary. This helps the agent balance the pole while keeping the cart near the center.

**Policy Map:** The preferred push shows which direction the agent chooses in different situations. For example, when the pole leans to the right, the agent may prefer pushing right (+10) to help maintain balance. The state value shows how rewarding or promising that situation is for the agent. Together, they show that the DQN learned to choose actions based on the cart's position and the pole's movement to keep the pendulum balanced.

### mission_3

**Reward:** I chose this reward function to encourage the agent to keep the pole upright, balance the cart, and avoid hitting the animal. It rewards the agent for staying balanced and penalizes unwanted behavior. This teaches the agent that surviving and avoiding the animal are important.

**Observation:** I chose cart position, cart velocity, pole angle, pole angular velocity, sin(theta), cos(theta), and distance to the animal. These observations help the agent understand where the cart is, how fast it is moving, which direction the pole is leaning, and how close it is to the animal. This gives the agent information it needs to balance safely.

**Action:** I chose three actions: -10 to push left, 0 to apply no force, and +10 to push right. These choices allow the agent to correct the cart's movement in either direction or stay still when no correction is needed.

**Policy Map:** The preferred push shows which direction the agent thinks it should move the cart in a particular situation. The state value estimates how good that situation is based on the rewards the agent expects to receive in the future. Together, they show that the agent learned how to choose forces to keep the pendulum balanced while considering its distance from the animal.

## Final reflection

This activity made me understand how reinforcement learning can be used in robotics to teach an agent how to make certain decisions through practice and reward. I learned how an agent observes the environment, chooses actions, and improves the behavior over time. I also found it interesting that different reward functions and observations can greatly affect how well an agent performs. 

The activity increased my interest in robotics, AI, and computation because I can see how concepts from class work in real-life simulation. Training the pendulum to balance showed me how much experimentation and adjustment are involved in developing an effective AI robotic system. 

One important lesson I learned was that an AI system does not automatically categorize what is right or safe. For example, giving the agent information about the animal does not mean it will not avoid it. The reward function must teach it that animal protection matters. This showed me why ethics and safety should be considered when designing intelligent systems

Overall, I enjoyed seeing the agent improve through training and learning influence how technical decisions affect its behavior. This activity helped me understand that successful robotics requires both strong engineering and safety considerations.
