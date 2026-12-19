# Mission 2 submission

- Name: Raymond Zhang
- Student ID/email: 23924106
- Section: robotics
- Algorithm: DQN
- Observations: cart_position, cart_velocity, pole_angle, pole_angular_velocity, sin_theta, cos_theta
- Actions: -10, 0, 10
- Reward function: 1 x alive each step + 1 x pole angle + 1 x pole angular velocity + 1 x cart position
- Steps balanced: 107
- Mean cart offset: 2.9% of half-track

## Explanations

### Reward

I chose a reward function that encourages the agent to keep the pole upright, stay alive, and keep the cart near the center. I also penalized excessive pole rotation and cart movement. Since this mission focuses on centered balancing, I wanted the agent to balance the pole without moving too far from the middle of the track.

### Observation

I chose cart position, cart velocity, pole angle, pole angular velocity, sin(theta), and cos(theta). These observations help the agent understand the cart's location and movement and the pole's leaning direction and rotation. Sin(theta) and cos(theta) provide additional information about the pole's angle, helping the DQN recognize different balancing situations.

### Action

I chose three actions: left push (-10), no push (0), and right push (+10). These give the agent flexibility to correct the pole's balance in either direction or stop applying force when necessary. This helps the agent balance the pole while keeping the cart near the center.

### Policy_Map

The preferred push shows which direction the agent chooses in different situations. For example, when the pole leans to the right, the agent may prefer pushing right (+10) to help maintain balance. The state value shows how rewarding or promising that situation is for the agent. Together, they show that the DQN learned to choose actions based on the cart's position and the pole's movement to keep the pendulum balanced.