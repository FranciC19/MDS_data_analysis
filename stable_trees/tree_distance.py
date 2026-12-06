import gurobipy as gp
from gurobipy import GRB
from stable_trees.path_utils import get_path_list, path_distance, path_weight
#in order to cumpute distance beween two tree models 
# we need to solve an optimization problem

def tree_distance(DT_model_1, DT_model_2, features_names, features_lower_bounds, features_upper_bounds, depth):
    #now we need to set an optimization problem to compute distance between trees
    # This code formulates and solves an integer programming problem

    #get list of path for both tree
    path_list_1 = get_path_list(DT_model_1, features_names, features_lower_bounds, features_upper_bounds)
    path_list_2 = get_path_list(DT_model_2, features_names, features_lower_bounds, features_upper_bounds)

    # NOTE: when setting the optimization problem path_list_1 
    # must be the list of path of the tree model having the larger number of paths
    # so we need to set the larger path_list as path_list_1
    if len(path_list_1) < len(path_list_2):
        temp_path_list = path_list_1
        path_list_1 = path_list_2
        path_list_2 = temp_path_list

    # Create a new model
    m = gp.Model("tre_distance")
    m.setParam("OutputFlag", False)

    # Set decision variables
    x_pq, x_p = {}, {}
    for p_num, p in enumerate(path_list_1):
        for q_num, q in enumerate(path_list_2):
            x_pq[str(p_num),str(q_num)] = m.addVar(name="x_%s,%s"%(str(p_num),str(q_num)), vtype=GRB.BINARY)
                
    for p_num, p in enumerate(path_list_1):
        x_p[str(p_num)] = m.addVar(name="x_%s"%(str(p_num)), vtype=GRB.BINARY)
        
    
    # Set objective
    objective_1 = sum(path_distance(p, q, features_upper_bounds, features_lower_bounds, features_names, depth)*x_pq[str(p_num),str(q_num)] for p_num, p in enumerate(path_list_1) for q_num, q in enumerate(path_list_2))
    objective_2 = sum(path_weight(p, features_upper_bounds, features_lower_bounds, features_names)*x_p[str(p_num)] for p_num, p in enumerate(path_list_1))
    objective = objective_1 + objective_2
    m.setObjective(objective, sense=GRB.MINIMIZE)

    #Now we need to set constraints
    i = 0
    # Add constraint 0:
    for p_num, p in enumerate(path_list_1):
        m.addConstr(sum(x_pq[str(p_num),str(q_num)] for q_num, q in enumerate(path_list_2)) + x_p[str(p_num)] == 1 , name="c_"+str(i))
        i = i + 1

    # Add constraint 1:
    for q_num, q in enumerate(path_list_2):
        m.addConstr(sum(x_pq[str(p_num),str(q_num)] for p_num, p in enumerate(path_list_1)) == 1 , name="c_"+str(i))
        i = i + 1
    
    
    try:
        # Optimize model
        m.optimize()
        
        #check if optimization process found an optimal solution
        if not(m.Status == GRB.OPTIMAL):
            print("Optimal solution not reached")

    except gp.GurobiError as e:
        print('Error code ' + str(e.errno) + ': ' + str(e))

    except AttributeError:
        print('Encountered an attribute error')

    return m.ObjVal