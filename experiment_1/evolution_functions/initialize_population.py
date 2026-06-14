import numpy as np

def initialize_population(pop_size):

    # ----- Gene Initialization Parameters -----
    v0_range = (0,10)           # volts
    v_thresh_range = (0,10)     # volts
    tau_ref_range = (0,100)     # milliseconds

    # ----- Create Genome -----
    pop = np.empty((pop_size,3))
    for i in range(pop_size):
        v0 = 1
        v_thresh = 1
        tau_ref = 1
        pop[i,:] = [v0, v_thresh, tau_ref]
    
