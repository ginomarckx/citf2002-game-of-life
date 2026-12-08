class ConwayRules:
    def next_generation(self, state, alive_neighbours):
        if state:
            return alive_neighbours in [2, 3]
        return alive_neighbours == 3

class RuleBRules:
    def next_generation(self, state, alive_neighbours):
        if (state):
            return alive_neighbours in [2, 3, 4]
        return alive_neighbours in [3, 6]
