class AbstractState:

    def is_goal(self):
        raise NotImplementedError

    def is_equal(self, other):
        raise NotImplementedError

    def clone(self):
        raise NotImplementedError


class AbstractProblem:

    def __init__(self, start_node, end_node):
        self.start_node = start_node
        self.end_node = end_node

    def possible_actions(self, node):
        raise NotImplementedError

    def apply_action(self, node, action):
        raise NotImplementedError

    def reached_goal(self, node):
        raise NotImplementedError


class HanoiState(AbstractState):

    #Init the rods
    def __init__(self, rods):
        self.rods = rods  # list of lists (each sublist = one rod)

    def is_goal(self):
        # goal state
        total = sum(len(r) for r in self.rods)
        return len(self.rods[-1]) == total

    def is_equal(self, other):
        # checking two state is equal
        return self.rods == other.rods

    def clone(self):
        #clone or copy of th state
        copied_rods = [r[:] for r in self.rods]
        return HanoiState(copied_rods)

    def __str__(self):
        return str(self.rods)


class HanoiProblem(AbstractProblem):

    def __init__(self, num_plates):
        # Initial setup: all plates on the first rod
        start_rods = [[p for p in range(num_plates, 0, -1)]] + [[] for _ in range(2)]

        # Goal setup: all plates on the third rod
        end_rods = [[] for _ in range(2)] + [[p for p in range(num_plates, 0, -1)]]

        super().__init__(HanoiState(start_rods), HanoiState(end_rods))

    #Gives all valid moves (from rod -- to rod)
    def possible_actions(self, node):
        actions = []#Init a list for store a actions for each state
        #Check all Possible action can have from rod to rod
        for from_rod in range(3):
            if not node.rods[from_rod]:
                continue  # skip empty rods

            top_plate = node.rods[from_rod][-1]

            for to_rod in range(3):
                if from_rod == to_rod: # if to rod are same skip
                    continue
                if not node.rods[to_rod] or node.rods[to_rod][-1] > top_plate:
                    actions.append((from_rod, to_rod))

        return actions
    #"Applying action for node and return the new state"
    def apply_action(self, node, action):
        source, target = action
        new_node = node.clone()

        plate = new_node.rods[source].pop()
        new_node.rods[target].append(plate)

        return new_node

    def reached_goal(self, node):
        return node.is_equal(self.end_node)


puzzle = HanoiProblem(3)      
current = puzzle.start_node

print("Initial Configuration:")
print(current)

# Show all valid actions from the start
actions_list = puzzle.possible_actions(current)
print("\nAvailable Moves:")
print(actions_list)

if actions_list:
    print("\nAfter applying first move:")
    next_state = puzzle.apply_action(current, actions_list[0])
    print(next_state)
