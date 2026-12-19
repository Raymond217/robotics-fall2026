# Mission 1 submission

- Name: Raymond Zhang
- Student ID/email: 23924106
- Section: robotics
- Algorithm: Q-learning
- Observations: cart_position, cart_velocity, pole_angle, pole_angular_velocity
- Actions: -10, 0, 10
- Reward function: 1 x alive each step + 1 x pole angle + 1 x pole angular velocity + 1 x cart position
- Steps balanced: 118
- Mean cart offset: 13.3% of half-track

## Explanations

### Reward

I chose this reward function because I wanted the agent to stay alive, keep the pole upright, and avoid moving too far from the center. Rewarding survival encourages the agent to balance longer, while the penalties discourage excessive pole rotation and cart movement. This helped the agent survive for 118 steps.

### Observation

I chose cart position, cart velocity, pole angle, and pole angular velocity because each observation provides important information. Cart position shows where the cart is, cart velocity shows how fast it moves, pole angle shows which direction the pole leans, and pole angular velocity shows how fast it rotates. Together, they help the agent make better decisions.

### Action

I chose three actions: push left (-10), do nothing (0), and push right (+10). These actions allow the agent to move in either direction or stop applying force when needed. Having three choices gives the agent more flexibility to keep the pole balanced.

### Policy_Map

The preferred push shows which direction the agent learned to move the cart in different situations. For example, when the pole leans right, the agent may prefer pushing right to move the cart underneath it. The state value indicates how useful or promising that situation is for earning future rewards. Together, the policy maps show that the agent learned to choose actions based on the pole's position and movement to maintain balance.