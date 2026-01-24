import numpy as np

def matrix_chain_mul(dims):
    
    # number of matrices
    mat_num = len(dims) - 1
    
    cost = np.zeros((mat_num, mat_num))   # cost table
    order = np.zeros((mat_num, mat_num))  # order table (which matrix is on the left of *)
    
    # loop for the length of the chain
    for chain_len in range(2, mat_num + 1):
        # loop for the starting index of the chain
        for i in range(mat_num - chain_len + 1):
            j = i + chain_len - 1  # ending index of the chain
            cost[i][j] = np.inf    # cost of Ai*...*Aj
            
            # loop for the splitting point
            for k in range(i, j):
                # cost when splitting at k = 
                #       cost of Ai*...*Ak + cost of Ak+1*...*Aj + cost of multiplying the two resulting matrices
                # cost of multiplying the two resulting matrices = rows Ai * common dim * cols of Aj+1
                current_cost = cost[i][k] + cost[k + 1][j] + dims[i] * dims[k + 1] * dims[j + 1]

                # update cost and order tables
                if current_cost < cost[i][j]:
                    cost[i][j] = current_cost
                    order[i][j] = k + 1
                    
    return cost, order



# (5x4)(4x6)(6x2)(2x7)
dims = [5, 4, 6, 2, 7]
cost, order = matrix_chain_mul(dims)

print("\nCost Table (m):\n", cost)
print("\nOrder Table (s):\n", order)
print("\nMinimum number of multiplications (cost) for all chain:", int(cost[0][-1]))
print("Optimal split point for full chain:", int(order[0][-1]))