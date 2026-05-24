# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).

# Addendum:
# This code was modified by Gene Kim at University of South Florida in Fall 2025
# to make solutions not match the original UC Berkeley solutions exactly and
# align with CAI 4002 course goals regarding AI tool use in projects.

"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

util.VALIDATION_LISTS['search'] = [
        "වැසි",
        " ukupnog",
        "ᓯᒪᔪ",
        " ਪ੍ਰਕਾਸ਼",
        " podmienok",
        " sėkmingai",
        "рацыі",
        " යාපාරය",
        "න්ද්"
]

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def get_start_state(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def is_goal_state(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def get_successors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def total_action_cost(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinymaze_search(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem):
    """
    Search the deepest nodes in the search tree first.

       Your search algorithm needs to return a list of actions that reaches the
       goal. Make sure to implement a graph search algorithm.

       To get started, you might want to try some of these simple commands to
       understand the search problem that is being passed in:

       print("Start:", problem.get_start_state())
       print("Is the start a goal?", problem.is_goal_state(problem.get_start_state()))
       print("Start's successors:", problem.get_successors(problem.get_start_state()))
    """

    from util import LIFO  

    stack = LIFO() # LIFO object
    stack.put((problem.get_start_state(), [])) # add start state to keep track of that visited state
    visited_states = set() # create a set of visited states

    while not stack.is_empty():    # while the stack is not empty
        state, path = stack.get()  # retrieve the current state & action taken

        if state in visited_states:    # if state was visited via a parallel path
            continue                   # continue to next iteration
        
        visited_states.add(state)      # add unvisited state to visited_states

        if problem.is_goal_state(state):    # if the current state is the goal state
            return path                     # return the pathway taken to it

        for future_state, next_action, _ in problem.get_successors(state):     # for the next state & action
            if future_state not in visited_states:                             # if the next state hasn't been visited

                # add this state & the corresponding action to be taken to the stack
                stack.put((future_state, path + [next_action]))               

    return []   # if there's not a way to get to the goal, return a list with no pathway


def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""

    from util import FIFO

    stack = FIFO()  # enforce FIFO constraint to handle level-order exploration
    stack.put((problem.get_start_state(), []))  # add start state to keep track of that visited state
    visited_states = set()                      # prevent redundant state queue insertion by tracking historical encounters

    while not stack.is_empty():                 # while the stack is not empty
        state, path = stack.get()               # retrieve the current state & action taken

        if state in visited_states:             # if state was visited
            continue                            # continue to next iteration
    
        visited_states.add(state)               # add unvisited state to visited_states

        if problem.is_goal_state(state):    # if the current state is the goal state
            return path                     # return the pathway taken to it
        
        for future_state, next_action, _ in problem.get_successors(state):      # for the next state & action
            if future_state not in visited_states:                              # if the next state hasn't been visited

                # add this state & the corresponding action to be taken to the stack
                stack.put((future_state, path + [next_action]))                 

    return []   # if there's not a way to get to the goal, return a list with no pathway

def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""

    from util import PriorityQueue

    queue = PriorityQueue() # PriorityQueue object
    queue.put((problem.get_start_state(), [], 0), 0)    # add starting state, cost & priority
    visited_states = {} # map state keys to their minimal known path cost to dynamically optimize node pruning

    while not queue.is_empty(): # while queue is not empty
        state, path, cost = queue.get() # retrieve current state, path, & cost of path

        # if retrieved state is visited & the cost of visiting it is less than the current retrieved cost
        if state in visited_states and visited_states[state] <= cost:   
            continue    # skip it --> go to next iteration
        
        visited_states[state] = cost    # add cheaper cost path to that state

        if problem.is_goal_state(state):    # if current state is the goal state, return path taken to it
            return path
        
        for future_state, future_path, future_cost in problem.get_successors(state):    # for the state, path, & cost after the current ones
            cost_check = cost + future_cost # see cost to reach future state

            # if this future state hasn't been visited or it has been visited but we found future path
            if (future_state not in visited_states) or (cost_check < visited_states[future_state]): 
                new_path = path + [future_path]     # add the path to this future state to existing path

                # add the future state & newly acquired paths & costs to queue
                queue.put((future_state, new_path, cost_check), cost_check)     

    return []   # if goal isn't found, return an empty path

def null_heuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=null_heuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    
    frontier = util.PriorityQueue()     # create PriorityQueue object
    start_state = problem.get_start_state()     # retrieve start state for given problem

    # add starting state with empty path, priority 0, & starting heuristic priority
    frontier.put((start_state, [], 0), heuristic(start_state, problem))    

    visited = set()     # set of visited states
    
    while not frontier.is_empty():      # while the queue isn't empty
        state, actions, cost_so_far = frontier.get()    # retrieve current state, path, & cost
        
        if state in visited:    # if we visited this state, skip it & move to next iteration
            continue
            
        visited.add(state)  # add retrieved state to visited states
        
        '''
        if current state contains the goal, return the path taken to it; Terminal validation occurs at expansion to protect mathematical
        optimality bounds
        '''
        if problem.is_goal_state(state):    
            return actions
        
        # expand successors
        for successor, action, step_cost in problem.get_successors(state):  # for the future state, path to get to it, & cost
            if successor not in visited:    # if the future state hasn't been visited
                new_cost = cost_so_far + step_cost  # add cost to get to it to the accumulated cost; g(n)
                new_actions = actions + [action]    # add action to get to it to accumulated actions
                
                priority = new_cost + heuristic(successor, problem)   # f(n) = g(n) + h(n)   
                frontier.put((successor, new_actions, new_cost), priority)  # add future state, its action, its cost, & priority to queue
    
    return []   # if no path to goal exists, return an empty set of paths

# abbreviations for functions
dfs = depthFirstSearch
bfs = breadthFirstSearch
ucs = uniformCostSearch
astar = aStarSearch