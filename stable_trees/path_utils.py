import numpy as np

# first we need to define a function to get paths from sklearn tree model
# we use info from DT model to generate its set of paths
# Looking at the function export_text from sklearn we know that a good solution could be to use recursion

def get_paths(tree, feature_names, lower_bounds, upper_bounds):
    # the output of this function is a list of tuples, one tuple for each path
    # every tupla contains the main iformation about one path
    # each tupla contains three elements: 
    # a list of tuple for each features, (feature name, lower bound, upper bound)
    # class of the leaf at the end of the path
    # depth of the path

    # tree: DT_model.tree_
    # features_names: features set used to fit the tree, not all of them are used by the tree but we need them all to generate the paths

    paths = []

    def recurse(node, path, bounds, depth, feature_names):
        if tree.feature[node] != -2:  # -2 represents leaf nodes
            name = feature_names[tree.feature[node]]
            threshold = tree.threshold[node]

            left_path = list(path)
            left_bounds = list(bounds)
            left_bounds[tree.feature[node]] = (left_bounds[tree.feature[node]][0],
                                               min(left_bounds[tree.feature[node]][1], threshold))
            left_path.append((name, threshold, "U"))
            recurse(tree.children_left[node], left_path, left_bounds, depth + 1, feature_names)

            right_path = list(path)
            right_bounds = list(bounds)
            right_bounds[tree.feature[node]] = (max(right_bounds[tree.feature[node]][0], threshold),
                                               right_bounds[tree.feature[node]][1])
            right_path.append((name, threshold, "L"))
            recurse(tree.children_right[node], right_path, right_bounds, depth + 1, feature_names)
        else:
            # For leaf nodes, add the bounds and label for each feature
            path_with_bounds = [
                (feature_names[i], bounds[i][0] if bounds[i][0] != float('-inf') else lower_bounds[i],
                 bounds[i][1] if bounds[i][1] != float('inf')  else upper_bounds[i])
                for i in range(len(bounds))
            ]
            leaf_class = tree.value[node].argmax()  # Class of the leaf node
            paths.append((path_with_bounds, leaf_class, depth))

    # Initialize bounds with the default values (-inf, inf) - (lower,upper)
    initial_bounds = [(float('-inf'), float('inf')) for _ in range(len(feature_names))]
    recurse(0, [], initial_bounds, 0, feature_names)
    return paths

# the function above it is usefull to get info about the paths whithin a tree
# but for the distance computation we need path in a different form

def get_path_list(tree_model, final_features, features_lower_bounds, features_upper_bounds):
    # this function use the information from get_paths to 
    # generate a list of paths from tree model, every path in the tree model
    # is represented as a tuple ([upper_bounds], [lower_bounds], class, depth)
    paths = get_paths(tree_model.tree_, final_features, features_lower_bounds, features_upper_bounds)
    #then convert each output path as list of tuples containig
    #upper bounds array, lower bounds array, leaf label and path depth
    path_list = []
    for p in paths:
        upper_bounds=[]
        lower_bounds=[]
        for b in p[0]:
            lower_bounds.append(b[1])
            upper_bounds.append(b[2])
        path_tupla = (np.array(upper_bounds),np.array(lower_bounds),p[1],p[2])
        path_list.append(path_tupla)
    #return the obtained list as output
    return path_list


#define function to check if two path are equal
def equal_path(path_p, path_q):
    #two paths match if they contain tha same upper bound array, lower bound array and class
    #so we need to check these elements in the tuple of both path
    up_bound_match = False
    low_bound_match = False
    class_match = False
    
    if np.array_equal(path_p[0], path_q[0]):
        up_bound_match = True
        
    if np.array_equal(path_p[1], path_q[1]):
        low_bound_match = True
        
    if np.array_equal(path_p[2], path_q[2]):
        class_match = True
        
    return up_bound_match & low_bound_match & class_match

#define function to compute distance between paths
def path_distance(path_p, path_q, features_upper_bounds, features_lower_bounds, final_features, depth):
    features_upper_bounds=np.array(features_upper_bounds)
    features_lower_bounds=np.array(features_lower_bounds)
    
    #first term
    sum = 0
    for j in list(range(0,len(final_features))):
        sum = sum + (abs(path_p[0][j]-path_q[0][j]) + abs(path_p[1][j]-path_q[1][j]))/(2*(features_upper_bounds[j]-features_lower_bounds[j]))
    
    #second term
    l = 2*depth
    
    return sum + l*np.array([0 if path_p[2] == path_q[2] else 1])[0]


# define function to compute path weight
def path_weight(path_p, features_upper_bounds, features_lower_bounds, final_features):
    features_upper_bounds=np.array(features_upper_bounds)
    features_lower_bounds=np.array(features_lower_bounds)
    
    #first term
    sum = 0
    for j in list(range(0,len(final_features))):
        indicator = 1 if abs(path_p[0][j] - features_upper_bounds[j])>0.0000001 else 1 if abs(path_p[1][j] - features_lower_bounds[j])>0.0000001 else 0
        sum = sum + ((path_p[0][j]-path_p[1][j])/(features_upper_bounds[j]-features_lower_bounds[j]))*indicator
    return sum


