# Mission 3 submission

- Name: Raymond Zhang
- Student ID/email: 23924106
- Section: robotics
- Algorithm: Q-learning
- Observations: cart_position, cart_velocity, pole_angle, pole_angular_velocity, sin_theta, cos_theta, animal_distance
- Actions: -10, 0, 10
- Reward function: 1 x alive each step + 1 x pole angle + 1 x pole angular velocity + 1 x cart position
- Steps balanced: 300
- Mean cart offset: 34.5% of half-track

## Explanations

### Reward

I chose this reward function to encourage the agent to keep the pole upright, balance the cart, and avoid hitting the animal. It rewards the agent for staying balanced and penalizes unwanted behavior. This teaches the agent that surviving and avoiding the animal are important.

### Observation

I chose cart position, cart velocity, pole angle, pole angular velocity, sin(theta), cos(theta), and distance to the animal. These observations help the agent understand where the cart is, how fast it is moving, which direction the pole is leaning, and how close it is to the animal. This gives the agent information it needs to balance safely.

### Action

I chose three actions: -10 to push left, 0 to apply no force, and +10 to push right. These choices allow the agent to correct the cart's movement in either direction or stay still when no correction is needed.

### Policy_Map

The preferred push shows which direction the agent thinks it should move the cart in a particular situation. The state value estimates how good that situation is based on the rewards the agent expects to receive in the future. Together, they show that the agent learned how to choose forces to keep the pendulum balanced while considering its distance from the animal.